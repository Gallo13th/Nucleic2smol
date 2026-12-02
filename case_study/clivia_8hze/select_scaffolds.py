#!/usr/bin/env python3
"""Scaffold selection for the Clivia aptamer case study (Fig. 4d).

The 10,000-molecule cold-start library from the 8HZE_A109 pocket is scored
(descriptors, SMARTS features, docking) into ``data/cold10k_score.csv``. This
script applies the selection rule used in the paper and reports the numbers
quoted in the Results and in the Fig. 4 caption:

  * closed-shell molecules: |formal charge| <= 1, no radicals;
  * at least 20 pi atoms (the pi-atom count is the ``pi_atoms`` column, computed
    on the generation machine from the perceived bond orders);
  * Bemis-Murcko scaffolds counted over the selected set, ranked by frequency.

Expected output on the deposited table: 1,080 molecules, 846 scaffolds, with
2,4-diphenylquinoline the most frequent scaffold (15 occurrences, designated
Al-1).

Usage:
    python case_study/clivia_8hze/select_scaffolds.py \
        [--scores data/cold10k_score.csv] [--out data/selected_scaffolds.csv]
"""
import argparse
import csv
from collections import Counter
from pathlib import Path

from rdkit import Chem, RDLogger
from rdkit.Chem.Scaffolds import MurckoScaffold

RDLogger.DisableLog("rdApp.*")

DATA = Path(__file__).resolve().parent / "data"
MIN_PI_ATOMS = 20
MAX_ABS_CHARGE = 1
# scaffolds that carry no selection information
JUNK = {"", "C", "c1ccccc1", "C1CCCCC1"}


def num(row, key):
    try:
        return float(row[key])
    except (KeyError, TypeError, ValueError):
        return 0.0


def scaffold(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    return Chem.MolToSmiles(MurckoScaffold.GetScaffoldForMol(mol))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scores", default=str(DATA / "cold10k_score.csv"))
    ap.add_argument("--out", default=str(DATA / "selected_scaffolds.csv"))
    args = ap.parse_args()

    selected = []
    with open(args.scores, newline="") as handle:
        for row in csv.DictReader(handle):
            if num(row, "radicals") != 0:
                continue
            if abs(num(row, "charge")) > MAX_ABS_CHARGE:
                continue
            if num(row, "pi_atoms") < MIN_PI_ATOMS:
                continue
            selected.append(row)

    counts = Counter()
    for row in selected:
        sc = scaffold(row["smiles"])
        if sc is None or sc in JUNK:
            continue
        counts[sc] += 1

    ranked = counts.most_common()
    with open(args.out, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["rank", "scaffold", "occurrences"])
        for rank, (sc, n) in enumerate(ranked, 1):
            writer.writerow([rank, sc, n])

    print(f"selected molecules : {len(selected)}")
    print(f"scaffolds          : {len(counts)}")
    for rank, (sc, n) in enumerate(ranked[:5], 1):
        print(f"  {rank}. {sc}  x{n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
