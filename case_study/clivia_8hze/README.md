# Clivia aptamer — de-novo generation and scaffold selection (Fig. 4)

The Clivia aptamer (PDB 8HZE, 1.59 Å, fluorophore NI4) is the RNA case study. The paper reports a
10,000-molecule cold-start library from the 8HZE_A109 pocket, a closed-shell filter, Bemis–Murcko scaffold
counting, and the selection of the most frequent scaffold, 2,4-diphenylquinoline (designated Cliv-Al / Al-1),
for experimental testing.

## What is here

```
clivia_8hze/
├── prepare_pockets.py              # 8HZE pocket + dummy ligand from the crystal structure
├── run_generation.py               # cold-start generation (genbypkt, seed_used=False)
├── select_scaffolds.py             # the paper's selection rule and scaffold ranking
├── pdb/8HZE.pdb                    # crystal structure the pocket is cut from
├── pockets/                        # clivia_8HZE_pocket*.pdb, clivia_8HZE_dummy.{pdb,sdf}
├── seed_2_4_diaryl_quinoline.sdf   # 2,4-diphenylquinoline reference structure
├── data/                           # inputs for the selection and for the Fig. 4 scripts
│   ├── cold10k_score.csv           # 9,924 generated molecules with descriptors/features
│   ├── unified_enum.csv            # enumerated analogues used for the substituent panels
│   ├── pruned_observed_ranked.csv  # pruned library used by the screening figure
│   └── pocket_*.csv                # pocket clustering / RMSD matrix / reference distances
└── figures/imaging_panels.png      # microscopy montage used in the Fig. 4 panel
```

## Reproducing the numbers

Pocket and dummy ligand (writes into `pockets/`, needs `case_study/kras_g4/rdock_protocol/extract_pocket.py`):

```bash
python case_study/clivia_8hze/prepare_pockets.py --target clivia
```

Cold-start generation (one process per GPU; the checkpoint is not versioned):

```bash
CUDA_VISIBLE_DEVICES=0 python case_study/clivia_8hze/run_generation.py \
    --target clivia --seed 1 --output_prefix clivia_10k_s1 --total_target 5000
```

Selection (reads the deposited scored table, so it runs without a GPU):

```bash
python case_study/clivia_8hze/select_scaffolds.py
```

prints and writes `data/selected_scaffolds.csv`:

```
selected molecules : 1080
scaffolds          : 846
  1. c1ccc(-c2cc(-c3ccccc3)c3ccccc3n2)cc1  x15     <- 2,4-diphenylquinoline, Al-1
```

which is the set quoted in the Results and in the Fig. 4 caption (1,080 molecules, 846 scaffolds, 15
occurrences of the most frequent scaffold).

The selection rule is: no radicals; |formal charge| ≤ 1; at least 20 π atoms (`pi_atoms` in the scored
table); Bemis–Murcko scaffolds counted over the retained set and ranked by frequency.

## Figure scripts

The Fig. 4 panels are drawn by the scripts in `reproduction/manuscript/scripts/`
(`fig_scaffold_ranking.py`, `fig_screening.py`, `fig_pocket_selection.py`,
`fig_substituent_frequency.py`, `make_panels.py`), which read `data/` and write into `figures/`.
