#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
TM-score 口袋分组模块（严格版）
功能：加载 npz 结果 → 构建矩阵 → 基于阈值 (0.45) 严格分组 → 输出分组索引
要求：组内任意两两样本的 TM-score 都必须 ≥ 阈值
"""

import numpy as np
import pandas as pd
import os
from typing import List, Tuple, Dict, Optional
import warnings


# ==================== 数据加载与处理 (保留原逻辑) ====================

def load_tmscore_results(npz_path: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    加载保存的 TMscore 计算结果 (三元组形式)
    """
    if not os.path.exists(npz_path):
        raise FileNotFoundError(f"Results file not found: {npz_path}")
    
    data = np.load(npz_path, allow_pickle=True)
    return (
        data['tmscore'],
        data['gdt_ts'], 
        data['rmsd']
    )


def build_symmetric_matrix(
    results: np.ndarray,
    pocket_names: Optional[List[str]] = None,
    default_val: float = np.nan,
    fill_diagonal: float = 1.0
) -> Tuple[np.ndarray, List[str]]:
    """
    将三元组结果构建为对称矩阵
    """
    if pocket_names is None:
        names = sorted(set(results[:, 0].tolist()) | set(results[:, 1].tolist()))
    else:
        names = pocket_names
    
    n = len(names)
    name_to_idx = {name: i for i, name in enumerate(names)}
    
    matrix = np.full((n, n), default_val, dtype=float)
    np.fill_diagonal(matrix, fill_diagonal)
    
    for name_i, name_j, score in results:
        if pd.isna(score):
            continue
        if name_i in name_to_idx and name_j in name_to_idx:
            i, j = name_to_idx[name_i], name_to_idx[name_j]
            matrix[i, j] = matrix[j, i] = float(score)
    
    return matrix, names


# ==================== 严格分组逻辑（修改核心） ====================

def can_join_group(
    candidate_idx: int,
    group_members: List[int],
    matrix: np.ndarray,
    threshold: float
) -> bool:
    """
    检查候选样本是否可以加入现有组
    要求：与组内所有成员的 TM-score 都 >= threshold
    """
    for member_idx in group_members:
        score = matrix[candidate_idx, member_idx]
        if np.isnan(score) or score < threshold:
            return False
    return True


def group_pockets_strict(
    matrix: np.ndarray,
    names: List[str],
    threshold: float = 0.45,
    method: str = 'greedy'
) -> Tuple[Dict[str, int], Dict]:
    """
    基于 TM-score 阈值对口袋进行严格分组
    
    组内约束：任意两两样本的 TM-score 都必须 >= threshold
    
    Parameters
    ----------
    matrix : np.ndarray
        对称 TM-score 矩阵
    names : list
        口袋名称列表
    threshold : float
        分组阈值，默认 0.45
    method : str
        'greedy' : 贪心算法（按顺序分配）
        'greedy_sorted' : 贪心算法（先按平均相似度排序，推荐）
        
    Returns
    -------
    grouping : dict
        {pocket_name: group_index}
    stats : dict
        分组统计信息
    """
    n = len(names)
    
    # 预处理：将 NaN 替换为 0（表示不相似）
    matrix_clean = np.nan_to_num(matrix, nan=0.0)
    
    # 可选：按平均相似度排序，让更"中心"的样本先分组
    if method == 'greedy_sorted':
        avg_scores = np.mean(matrix_clean, axis=1)
        order = np.argsort(-avg_scores)  # 降序
    else:
        order = np.arange(n)
    
    # 初始化
    groups = []  # List[List[int]]，每个子列表是一组的成员索引
    name_to_idx = {name: i for i, name in enumerate(names)}
    idx_to_name = {i: name for i, name in enumerate(names)}
    
    # 贪心分配
    for pos, idx in enumerate(order):
        assigned = False
        
        # 尝试加入现有组
        for group_idx, group_members in enumerate(groups):
            if can_join_group(idx, group_members, matrix_clean, threshold):
                groups[group_idx].append(idx)
                assigned = True
                break
        
        # 无法加入任何现有组，创建新组
        if not assigned:
            groups.append([idx])
    
    # 构建结果映射
    grouping = {}
    for group_idx, members in enumerate(groups):
        for member_idx in members:
            grouping[idx_to_name[member_idx]] = group_idx
    
    # 统计信息
    group_sizes = [len(g) for g in groups]
    stats = {
        'total_pockets': n,
        'total_groups': len(groups),
        'threshold': threshold,
        'method': method,
        'group_sizes': group_sizes,
        'max_group_size': int(np.max(group_sizes)) if group_sizes else 0,
        'min_group_size': int(np.min(group_sizes)) if group_sizes else 0,
        'avg_group_size': float(np.mean(group_sizes)) if group_sizes else 0.0,
        'largest_group_ratio': float(np.max(group_sizes) / n) if group_sizes and n > 0 else 0.0
    }
    
    return grouping, stats


def save_grouping_results(
    grouping: Dict[str, int],
    output_path: str
):
    """
    将分组结果保存为 CSV
    """
    df = pd.DataFrame(list(grouping.items()), columns=['pocket_name', 'group_index'])
    df = df.sort_values(by=['group_index', 'pocket_name']).reset_index(drop=True)
    
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    df.to_csv(output_path, index=False)
    print(f"✓ Grouping results saved to {output_path}")


def validate_grouping(
    grouping: Dict[str, int],
    matrix: np.ndarray,
    names: List[str],
    threshold: float
) -> Tuple[bool, int]:
    """
    验证分组结果是否满足严格约束
    返回：(是否有效，违规的对数)
    """
    name_to_idx = {name: i for i, name in enumerate(names)}
    matrix_clean = np.nan_to_num(matrix, nan=0.0)
    
    # 按组验证
    groups = {}
    for name, gid in grouping.items():
        if gid not in groups:
            groups[gid] = []
        groups[gid].append(name)
    
    violations = 0
    for gid, members in groups.items():
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                idx_i = name_to_idx[members[i]]
                idx_j = name_to_idx[members[j]]
                if matrix_clean[idx_i, idx_j] < threshold:
                    violations += 1
    
    return violations == 0, violations


# ==================== 主流程 ====================

def main():
    # 配置路径与参数
    npz_path = "tmscore_results/tmscore_matrix.npz"
    output_csv_path = "tmscore_results/pocket_grouping_strict.csv"
    threshold = 0.45
    
    # 1. 加载结果
    print(f"📥 Loading results from {npz_path}...")
    try:
        tmscore_arr, gdt_ts_arr, rmsd_arr = load_tmscore_results(npz_path)
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return

    # 2. 构建矩阵
    print("🔧 Building symmetric matrix...")
    tm_matrix, pocket_names = build_symmetric_matrix(
        tmscore_arr, 
        default_val=np.nan, 
        fill_diagonal=1.0
    )
    print(f"   Matrix shape: {tm_matrix.shape}, Total pockets: {len(pocket_names)}")
    
    # 3. 执行严格分组（两种方法对比）
    print(f"\n🔗 Grouping pockets (strict mode, TM-score >= {threshold})...")
    print("   Constraint: ALL pairs within a group must have TM-score >= threshold\n")
    
    # 方法 1: 贪心（原始顺序）
    grouping1, stats1 = group_pockets_strict(tm_matrix, pocket_names, threshold, method='greedy')
    
    # 方法 2: 贪心 + 排序（推荐，通常组数更少）
    grouping2, stats2 = group_pockets_strict(tm_matrix, pocket_names, threshold, method='greedy_sorted')
    
    # 选择组数更少的方法（更紧凑的聚类）
    if stats2['total_groups'] <= stats1['total_groups']:
        grouping = grouping2
        stats = stats2
        method_used = 'greedy_sorted'
    else:
        grouping = grouping1
        stats = stats1
        method_used = 'greedy'
    
    # 4. 验证分组有效性
    is_valid, violations = validate_grouping(grouping, tm_matrix, pocket_names, threshold)
    if is_valid:
        print(f"✓ Grouping validation PASSED (0 violations)")
    else:
        print(f"⚠ Grouping validation FAILED ({violations} violations)")
    
    # 5. 打印统计信息
    print(f"\n📊 Grouping Statistics (method: {method_used}):")
    print(f"   Total Pockets     : {stats['total_pockets']}")
    print(f"   Total Groups      : {stats['total_groups']}")
    print(f"   Max Group Size    : {stats['max_group_size']} ({stats['largest_group_ratio']*100:.1f}%)")
    print(f"   Min Group Size    : {stats['min_group_size']}")
    print(f"   Avg Group Size    : {stats['avg_group_size']:.2f}")
    
    # 显示前 10 个最大组的详情
    group_sizes = stats['group_sizes']
    sorted_groups = sorted(enumerate(group_sizes), key=lambda x: x[1], reverse=True)
    print(f"\n   Top 10 Largest Groups:")
    for gid, size in sorted_groups[:10]:
        print(f"      Group {gid:3d}: {size:4d} pockets")
    
    # 6. 保存结果
    save_grouping_results(grouping, output_csv_path)
    
    # 7. 打印部分示例
    print(f"\n📋 Sample Output (First 15):")
    df_sample = pd.DataFrame(list(grouping.items()), columns=['pocket_name', 'group_index']).head(15)
    print(df_sample.to_string(index=False))
    
    return grouping, stats


if __name__ == "__main__":
    main()