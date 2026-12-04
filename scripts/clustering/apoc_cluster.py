import glob
import os
import random
import subprocess
import threading
import csv
import pickle
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

# ==================== 配置 ====================
TMSCORE_EXE = "./TMscore"
CROSSDOCK_BASE = "crossdock_1_3"
DUDE_PDB_DIR = "DUDE_complex/DUDE_proteins"
PROGRESS_FILE = "cluster_progress.pkl"   # 保存中间结果

# ==================== 缓存与锁 ====================
tm_cache = {}
cache_lock = threading.Lock()

def get_tm_score(pdb1, pdb2):
    """线程安全的 TM-score 计算，带缓存"""
    key = tuple(sorted([pdb1, pdb2]))
    with cache_lock:
        if key in tm_cache:
            return tm_cache[key]

    basename1 = os.path.basename(pdb1).split('.')[0]
    basename2 = os.path.basename(pdb2).split('.')[0]
    tmp_file = f"{basename1}_{basename2}_{os.getpid()}_{threading.get_ident()}.txt"
    cmd = f"{TMSCORE_EXE} {pdb1} {pdb2} > {tmp_file}"

    try:
        proc = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
        if proc.returncode != 0 or "Sequence is too short" in proc.stderr:
            if os.path.exists(tmp_file):
                os.remove(tmp_file)
            result = {'success': False, 'msg': proc.stderr or proc.stdout}
            with cache_lock:
                tm_cache[key] = result
            return result

        tm_score = None
        with open(tmp_file, 'r') as f:
            for line in f:
                if line.startswith("TM-score    = "):
                    tm_score = float(line[14:20].strip())
                    break
        if os.path.exists(tmp_file):
            os.remove(tmp_file)

        result = {'success': True, 'tm_score': tm_score if tm_score is not None else 0.0}
        with cache_lock:
            tm_cache[key] = result
        return result
    except Exception as e:
        if os.path.exists(tmp_file):
            os.remove(tmp_file)
        result = {'success': False, 'msg': str(e)}
        with cache_lock:
            tm_cache[key] = result
        return result

def group_pockets_by_dir(base_dir, pattern="*_rec.pdb"):
    """将口袋按子目录分组，返回 {dir_name: [pocket_paths]}"""
    dir_dict = defaultdict(list)
    full_pattern = os.path.join(base_dir, "*", pattern)
    for pdb in glob.glob(full_pattern):
        dir_name = os.path.basename(os.path.dirname(pdb))
        dir_dict[dir_name].append(pdb)
    return dir_dict

def select_representative(pocket_list):
    """从口袋列表中随机选一个作为代表"""
    return random.choice(pocket_list)

def check_dir_similar_to_dude(dir_repr, dude_pockets, threshold=0.5):
    """检查目录代表口袋是否与任何 DUDE 口袋相似，返回 (similar, hit_list)"""
    similar = False
    hits = []
    for dude in dude_pockets:
        res = get_tm_score(dir_repr, dude)
        if res.get('success') and res.get('tm_score', 0) > threshold:
            similar = True
            hits.append(dude)
    return similar, hits

def cluster_dirs(remaining_dirs, dir_repr_dict, dir_pockets, threshold=0.5, max_workers=8):
    """
    对剩余目录进行 Leader 聚类（基于目录代表口袋的 TM-score）
    """
    shuffled_dirs = list(remaining_dirs)
    random.shuffle(shuffled_dirs)
    clusters = []
    pbar = tqdm(shuffled_dirs, desc="Clustering dirs")
    for dir_name in pbar:
        repr_path = dir_repr_dict[dir_name]
        assigned = False
        sorted_clusters = sorted(clusters, key=lambda c: len(c['dirs']), reverse=True)
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_cluster = {
                executor.submit(get_tm_score, repr_path, c['core_repr']): c
                for c in sorted_clusters
            }
            for future in as_completed(future_to_cluster):
                cluster = future_to_cluster[future]
                try:
                    res = future.result()
                    tm = res.get('tm_score', 0.0) if res.get('success') else 0.0
                    if tm > threshold:
                        cluster['dirs'].append(dir_name)
                        cluster['pockets'].extend(dir_pockets[dir_name])
                        assigned = True
                        for f in future_to_cluster:
                            if f != future:
                                f.cancel()
                        break
                except Exception:
                    continue
        if not assigned:
            clusters.append({
                'core_dir': dir_name,
                'core_repr': repr_path,
                'dirs': [dir_name],
                'pockets': dir_pockets[dir_name][:]
            })
        pbar.set_description(f"Clustering dirs (clusters={len(clusters)})")
    return clusters

def build_output_table(all_pockets, dir_to_cluster, dir_to_similar_info):
    table = []
    for pdb in all_pockets:
        dir_name = os.path.basename(os.path.dirname(pdb))
        if dir_name not in dir_to_cluster:
            continue
        cluster = dir_to_cluster[dir_name]
        core_repr = cluster['core_repr']
        similar, dude_hits = dir_to_similar_info[dir_name]
        row = {
            'pocket': pdb,
            'cluster_core': core_repr,
            'similar_to_dude': similar,
            'matching_dude': dude_hits[0] if dude_hits else None
        }
        table.append(row)
    return table

def save_progress(dir_pockets, dir_repr, dir_similar, clusters=None):
    """保存中间结果到文件"""
    progress = {
        'dir_pockets': dir_pockets,
        'dir_repr': dir_repr,
        'dir_similar': dir_similar,
        'clusters': clusters
    }
    with open(PROGRESS_FILE, 'wb') as f:
        pickle.dump(progress, f)
    print(f"Progress saved to {PROGRESS_FILE}")

def load_progress():
    """加载中间结果，如果文件存在则返回字典，否则返回 None"""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'rb') as f:
            progress = pickle.load(f)
        print(f"Loaded progress from {PROGRESS_FILE}")
        return progress
    return None

def main():
    # 尝试加载已有进度
    progress = load_progress()
    if progress is not None:
        dir_pockets = progress['dir_pockets']
        dir_repr = progress['dir_repr']
        dir_similar = progress['dir_similar']
        clusters = progress.get('clusters')
        print(f"Loaded {len(dir_pockets)} directories, {len(dir_repr)} representatives, {len(dir_similar)} similarity records")
        if clusters is not None:
            print(f"Loaded existing clusters: {len(clusters)} clusters")
    else:
        # 从头开始
        dir_pockets = group_pockets_by_dir(CROSSDOCK_BASE, pattern="*_rec.pdb")
        print(f"Found {len(dir_pockets)} directories, total pockets: {sum(len(v) for v in dir_pockets.values())}")

        dude_pattern = os.path.join(DUDE_PDB_DIR, "*.pdb")
        dude_pockets = glob.glob(dude_pattern)
        print(f"Found {len(dude_pockets)} DUDE pockets")

        if not dir_pockets:
            print("No crossdock pockets found. Check directory paths.")
            return

        # 选择代表口袋
        dir_repr = {}
        for dir_name, pockets in dir_pockets.items():
            dir_repr[dir_name] = select_representative(pockets)

        # 判断每个目录是否与 DUDE 相似
        print("Checking directories similarity with DUDE...")
        dir_similar = {}
        for dir_name, repr_path in tqdm(dir_repr.items(), desc="Comparing with DUDE"):
            similar, hits = check_dir_similar_to_dude(repr_path, dude_pockets, threshold=0.5)
            dir_similar[dir_name] = (similar, hits)

        # 保存第一步结果（尚未聚类）
        save_progress(dir_pockets, dir_repr, dir_similar, clusters=None)
        clusters = None

    # 分离测试集和训练集目录
    test_dirs = {d for d, (sim, _) in dir_similar.items() if sim}
    train_dirs = {d for d, (sim, _) in dir_similar.items() if not sim}
    print(f"Test directories (similar to DUDE): {len(test_dirs)}")
    print(f"Train directories (to be clustered): {len(train_dirs)}")

    # 如果还没有聚类结果，则进行聚类
    if clusters is None and train_dirs:
        print("Clustering remaining directories...")
        clusters = cluster_dirs(train_dirs, dir_repr, dir_pockets, threshold=0.5, max_workers=8)
        print(f"Number of directory clusters: {len(clusters)}")
        # 保存包含聚类结果的进度
        save_progress(dir_pockets, dir_repr, dir_similar, clusters)
    elif clusters is None and not train_dirs:
        clusters = []
        save_progress(dir_pockets, dir_repr, dir_similar, clusters)

    # 构建目录到聚类信息的映射
    dir_to_cluster = {}
    for cluster in clusters:
        core_dir = cluster['core_dir']
        for d in cluster['dirs']:
            dir_to_cluster[d] = cluster

    for d in test_dirs:
        dir_to_cluster[d] = {
            'core_dir': d,
            'core_repr': dir_repr[d],
            'dirs': [d],
            'pockets': dir_pockets[d]
        }

    # 构建输出表
    all_pockets = [p for pockets in dir_pockets.values() for p in pockets]
    table = build_output_table(all_pockets, dir_to_cluster, dir_similar)

    # 输出结果
    print("\n=== Output Table ===")
    print(f"{'Pocket':<80} {'Cluster Core':<80} {'Similar to DUDE':<15} {'Matching DUDE'}")
    print("-" * 200)
    for row in table:
        pocket_short = os.path.basename(row['pocket'])
        core_short = os.path.basename(row['cluster_core'])
        similar = "Yes" if row['similar_to_dude'] else "No"
        dude_short = os.path.basename(row['matching_dude']) if row['matching_dude'] else ""
        print(f"{pocket_short:<80} {core_short:<80} {similar:<15} {dude_short}")

    with open("pocket_clustering_result.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["pocket", "cluster_core", "similar_to_dude", "matching_dude"])
        writer.writeheader()
        for row in table:
            writer.writerow({
                "pocket": row['pocket'],
                "cluster_core": row['cluster_core'],
                "similar_to_dude": "Yes" if row['similar_to_dude'] else "No",
                "matching_dude": row['matching_dude'] if row['matching_dude'] else ""
            })
    print("\nResult saved to pocket_clustering_result.csv")

if __name__ == "__main__":
    main()