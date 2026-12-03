"""Build the RNA fine-tuning indices with the benchmark targets excluded.

The benchmark targets must never appear in the training or validation partitions: a record whose
structure is also an evaluation target (or a DUD-E / ROBIN target) has to be dropped before the
split is written.  The exclusion rules live in `is_sample_valid` in the training scripts; this
module applies the same rules when the RNA index file is created, which is the step that keeps
them effective.

Usage (from the repository root, with the LMDB and the index file in place):

    python training/prepare_rna_indices.py \
        --lmdb data/rnaligand \
        --indices clean_dataset_onlyrna/OnlyRNA.pkl \
        --out clean_dataset_onlyrna/OnlyRNA_benchmark_filtered.pkl

If `--indices` is missing, a 356/382 split is drawn with the same seed as the original script
(seed 42) and the split sizes are printed.
"""

import argparse
import csv
import glob
import os
import pickle
import random
import sys

import lmdb

# ---------------------------------------------------------------------------
# Exclusion lists
# ---------------------------------------------------------------------------

# The 27 evaluable SMRTNet benchmark targets.  They are excluded from fine-tuning explicitly,
# including the ones that fall outside the first 489 rows of the pocket-grouping table (for
# example 8D5L).
RNA_BENCHMARK_PDBIDS = [
    # the 27 evaluable SMRTNet benchmark targets (same list as the evaluation table)
    "8d5o", "3f2q", "8d5l", "1yit", "8d2b", "6wzs", "2o3x", "6e1v",
    "2lwk", "6wzr", "5c45", "3irw", "6e1s", "2ogo", "8d2a", "8d28",
    "2g9c", "6e1u", "2ku0", "1yrj", "2ogn", "3bnq", "5xi1", "3f4g",
    "2ktz", "2kxm", "6dn2",
]

# Protein-side evaluation sets, kept for parity with TEST_PDBIDS in the training scripts.
ROBIN_PDBIDS = ["3fu2", "8g4w", "8g7e", "8g8z", "2qwy", "9c9k", "5btp", "6od9", "6wzs"]


def dude_pdbids(root):
    """DUD-E target identifiers, read from the DUDE complex directory when it is present."""
    pattern = os.path.join(root, "DUDE_complex", "cocrystal_ligands", "dude_nh_*.sdf")
    return [os.path.basename(c)[-8:-4].lower() for c in glob.glob(pattern)]


def grouping_table_pdbids(root):
    """Structures of the pocket-grouping table (its first 489 rows are the training structures).

    Kept for reference only: those rows are the structures the fine-tuning set is drawn from, so
    they are NOT an exclusion list.  The benchmark targets are excluded through the explicit
    `RNA_BENCHMARK_PDBIDS` list above.
    """
    path = os.path.join(root, "pocket_grouping_strict_no_smrt.csv")
    if not os.path.exists(path):
        return []
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    return sorted({r["pdb_id"].lower() for r in rows})


def test_pdbids(root):
    """Benchmark targets excluded from fine-tuning, upper-cased to match the LMDB `file` field."""
    ids = set(RNA_BENCHMARK_PDBIDS) | set(ROBIN_PDBIDS) | set(dude_pdbids(root))
    return {i.upper() for i in ids}


# ---------------------------------------------------------------------------
# Index preparation
# ---------------------------------------------------------------------------

def read_lmdb_files(lmdb_path):
    """Map LMDB key -> structure identifier for every record."""
    env = lmdb.open(lmdb_path, readonly=True, lock=False)
    files = {}
    with env.begin() as txn:
        cursor = txn.cursor()
        for key, value in cursor:
            try:
                record = pickle.loads(value)
            except Exception:
                continue
            files[key.decode()] = str(record.get("file", "")).upper()
    env.close()
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    parser.add_argument("--lmdb", default=None, help="RNA LMDB directory (default: <root>/data/rnaligand)")
    parser.add_argument("--indices", default=None,
                        help="existing index pickle (default: <root>/clean_dataset_onlyrna/OnlyRNA.pkl)")
    parser.add_argument("--out", default=None,
                        help="filtered pickle to write (default: <root>/clean_dataset_onlyrna/OnlyRNA_benchmark_filtered.pkl)")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--train-size", type=int, default=356)
    parser.add_argument("--val-size", type=int, default=382)
    args = parser.parse_args(argv)

    root = os.path.abspath(args.root)
    lmdb_path = args.lmdb or os.path.join(root, "data", "rnaligand")
    indices_path = args.indices or os.path.join(root, "clean_dataset_onlyrna", "OnlyRNA.pkl")
    out_path = args.out or os.path.join(root, "clean_dataset_onlyrna", "OnlyRNA_benchmark_filtered.pkl")

    excluded = test_pdbids(root)
    print(f"exclusion list: {len(excluded)} structures "
          f"({len(RNA_BENCHMARK_PDBIDS)} benchmark systems, {len(ROBIN_PDBIDS)} ROBIN, "
          f"{len(dude_pdbids(root))} DUD-E)")

    files = read_lmdb_files(lmdb_path)
    if not files:
        print(f"error: no records read from {lmdb_path}", file=sys.stderr)
        return 1
    print(f"LMDB records: {len(files)}")

    if os.path.exists(indices_path):
        with open(indices_path, "rb") as fh:
            indices = pickle.load(fh)
        print(f"read indices from {indices_path}: train {len(indices['train'])}, val {len(indices['val'])}")
    else:
        keys = list(range(len(files)))
        random.seed(args.seed)
        random.shuffle(keys)
        indices = {"train": keys[:args.train_size], "val": keys[args.train_size:args.train_size + args.val_size]}
        print(f"drew a new split: train {len(indices['train'])}, val {len(indices['val'])}")

    def keep(index):
        return files.get(str(index), "") not in excluded

    train = [i for i in indices["train"] if keep(i)]
    val = [i for i in indices["val"] if keep(i)]
    dropped_train = len(indices["train"]) - len(train)
    dropped_val = len(indices["val"]) - len(val)
    print(f"dropped benchmark records: train {dropped_train}, val {dropped_val}")

    leftover = [files.get(str(i), "") for i in train + val if files.get(str(i), "") in excluded]
    if leftover:
        print(f"error: exclusion incomplete, still present: {sorted(set(leftover))}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as fh:
        pickle.dump({"train": train, "val": val}, fh)
    print(f"wrote {out_path}: train {len(train)}, val {len(val)}")
    print("no excluded structure remains in either partition")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
