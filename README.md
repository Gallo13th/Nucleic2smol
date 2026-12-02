# Nucleic2smol

Bayesian Flow Network (BFN) pocket-conditioned ligand generation for RNA,
DNA and protein binding sites, with editor-molecule (seed inpainting) support and
a dual-scoring evaluation pipeline (rDock + RNAsmol ensemble). This is the code
release behind

> **Bridging protein and nucleic-acid pockets for structure-based small-molecule design**

The model generates three-dimensional molecular graphs conditioned on a pocket structure
(`model.sample`, cold start) or completes a partially specified seed scaffold
(`model.sample_by_seed`, inpainting). Generated trajectories are reconstructed
into valid molecules with a neutralization-aware pipeline (`util/mol_utils.py`),
minimised in-pocket with smina, and scored with rDock and a six-version RNAsmol
ensemble.

## Repository layout

```
Nucleic2smol/
├── genbypkt.py              # generation entry point (cold start & seed inpainting)
├── config.yaml              # model/network configuration (single canonical config)
├── model/bfn4edmol.py       # BFN score model and samplers (knn edge construction)
├── dataloader/              # pocket/ligand featurisation, LMDB datasets, atom-count tables
├── util/                    # molecule reconstruction, refinement and scoring utilities
├── training/                # pre-training and fine-tuning entry points
│   └── launchers/           # shell launchers for the training runs
├── train_scripts/           # inpaint_finetune.py (seed-inpainting post-training)
├── analysis/                # figure and table scripts for the benchmark results
├── case_study/kras_g4/      # KRAS promoter G-quadruplex (BER102) case study
├── case_study/clivia_8hze/  # Clivia aptamer (8HZE) case study: generation and scaffold selection
├── scripts/                 # figure assembly and batch generation
├── docs/prompt_fluorogenic_design.md   # self-contained recipe for using the model to design fluorogenic ligands
├── reproduction/            # reproduction package: config, manifests, validators, results
├── audit/                   # leakage/recovery audit tables with their producers
├── pocket_split.csv         # protein pocket split (CrossDocked)
└── pocket_grouping_strict_no_smrt.csv   # nucleic-acid pocket cluster assignment
```

Datasets (LMDB, checkpoints) and generated outputs are not versioned.

## Setup

```bash
bash setup_env.sh            # or: conda env create -f environment.yml
conda activate rna2smol
# optional, for rDock scoring:
export RBT_ROOT=$CONDA_PREFIX/share/rdock-2013.1-1
export RBT_HOME=$HOME        # both are required (see case_study/kras_g4/rdock_protocol/)
```

## Usage

Cold start from a pocket:

```bash
python genbypkt.py \
    --ckpt ckpt/onlypkt_ftwithrna_oncrossdocked_onlygeneralfeat_train_best_val_loss_step_111429.pth \
    --pocket case_study/kras_g4/7X8M_ber102c_pocket.pdb \
    --ligand case_study/kras_g4/dummy_ber102.sdf \
    --output_prefix my_run --total_target 1000
```

Seed inpainting through the library API:

```python
import genbypkt
genbypkt.model, genbypkt.accelerator = model, accelerator   # inject once
genbypkt.generate((seed_sdf, pocket_pdb), output_prefix='run',
                  seed_used=True, total_target=200)
```

## Training

Entry points live in `training/` (pre-training on CrossDocked/ExpDB, fine-tuning
on nucleic-acid ligands, ablations, baseline) with shell launchers in
`training/launchers/`. `training/README.md` describes what each configuration
changes. Seed-inpainting post-training is `train_scripts/inpaint_finetune.py`.
Dataset split definitions are `pocket_split.csv` and
`pocket_grouping_strict_no_smrt.csv`.

## Reproduction

`reproduction/README.md` and `REPRODUCIBILITY.md` describe the full workflow:
input manifests, validators (`reproduction/scripts/validate_inputs.py`,
`check_figure_paths.py`, `smoke_test.sh`), and the figure and table scripts in
`analysis/` and `case_study/kras_g4/`.

## Manuscript

The manuscript and its submission files live in
[Gallo13th/Nucleic2smol-paper](https://github.com/Gallo13th/Nucleic2smol-paper)
(branch `main`); this repository holds the code, the benchmark data, the
reproduction package and the figure-generation scripts. Index of every
document: [`MANUSCRIPT.md`](MANUSCRIPT.md) and
[`reproduction/manuscript/README.md`](reproduction/manuscript/README.md).
