# Using Nucleic2smol to design fluorogenic-aptamer ligands

You are working with **Nucleic2smol** (https://github.com/Gallo13th/Nucleic2smol), the code release for the paper
*"Bridging protein and nucleic-acid pockets for structure-based small-molecule design"*. It generates 3D
small molecules conditioned on a nucleic-acid (or protein) pocket with a Bayesian flow network, and it was used
to design fluorogenic ligands for the Clivia RNA aptamer (Fig. 4) and a KRAS promoter G-quadruplex ligand (Fig. 5).

## What I want you to do

Use this repository to **generate candidate fluorescent / fluorogenic small molecules** for a fluorogenic
aptamer pocket that I give you (pocket PDB + bound fluorophore, e.g. Clivia 8HZE with NI4, Squash 7KVU with 2ZY,
Spinach/Broccoli with DFHBI). Produce a ranked, deduplicated candidate list with 3D structures and, where the
tools are available, docking scores, then tell me which compounds to order first and why.

## Repository facts you must respect

- Clone and work from the repository root; every path below is relative to it.
  ```bash
  git clone git@github.com:Gallo13th/Nucleic2smol.git
  cd Nucleic2smol
  ```
- Read these first, in this order: `README.md`, `REPRODUCIBILITY.md`, `case_study/clivia_8hze/README.md`,
  `reproduction/README.md`, `reproduction/manifests/inputs.json`.
- Layout that matters for generation:
  - `genbypkt.py` — generation entry point (cold start and seed inpainting).
  - `model/bfn4edmol.py`, `dataloader/`, `util/` — model, featurisation, molecule reconstruction.
  - `config.yaml` — the only model config; `n_heads` must match the checkpoint.
  - `case_study/clivia_8hze/` — the worked RNA example: `prepare_pockets.py`, `run_generation.py`,
    `select_scaffolds.py`, `pockets/`, `data/`, `figures/`.
  - `case_study/kras_g4/` — the DNA example; `rdock_protocol/extract_pocket.py` is the pocket cutter used by
    both.
  - `reproduction/manuscript/scripts/` — the figure scripts; they read `case_study/clivia_8hze/data/`.
- **Not versioned, must be obtained separately:**
  - the checkpoint `ckpt/onlypkt_ftwithrna_oncrossdocked_onlygeneralfeat_train_best_val_loss_step_111429.pth`
    (ask me for the path or the release link; generation cannot run without it);
  - the LMDB datasets under `data/` (only needed for training, not for generation);
  - `util/smina.static` is used for in-pocket minimisation.
- Environment: `bash setup_env.sh` or `conda env create -f environment.yml`, then `conda activate rna2smol`.
  You also need `obabel` (OpenBabel) on `PATH` and, for rDock scoring, `RBT_ROOT` and `RBT_HOME`.
- Run everything from the repository root. Generation is GPU work: set `CUDA_VISIBLE_DEVICES`; bf16 is used in
  the generation code.

## Step 1 — build the pocket and the dummy ligand

`genbypkt.py --pocket` takes the **full receptor PDB**, cuts a 14 Å pocket around the ligand coordinates and
writes `<stem>_pocket.pdb` next to it. `--ligand` is the reference ligand SDF that defines the pocket centre.
For a cold start you use a **single-carbon dummy placed at the fluorophore centroid**.

For a new aptamer, copy the Clivia recipe:

```bash
# edit case_study/clivia_8hze/prepare_pockets.py: set the PDB id, the bound fluorophore
# (residue name, chain, residue number) and the cutoff (14 Å is the paper's convention), then
python case_study/clivia_8hze/prepare_pockets.py --target clivia
```

It writes `pockets/<name>_<PDB>_pocket.pdb` and `pockets/<name>_<PDB>_dummy.sdf` (plus the matching `.pdb`,
which `genbypkt` also reads). Sanity checks: the pocket should keep the nucleotides within 14 Å of the
fluorophore; the dummy must sit at the fluorophore centre; count the retained residues before you generate.

## Step 2 — generate

Cold start (unconstrained), the path used for the paper's 10,000-molecule Clivia library:

```bash
CUDA_VISIBLE_DEVICES=0 python genbypkt.py \
    --ckpt ckpt/onlypkt_ftwithrna_oncrossdocked_onlygeneralfeat_train_best_val_loss_step_111429.pth \
    --pocket case_study/clivia_8hze/pdb/8HZE.pdb \
    --ligand case_study/clivia_8hze/pockets/clivia_8HZE_dummy.sdf \
    --output_prefix clivia_10k_s1 --total_target 5000 --batch_size 100
```

- Sampling uses 100 steps. The loop keeps drawing and minimising batches until it has `--total_target`
  molecules whose smina-minimised affinity (`minimizedAffinity`, kcal/mol) is < 0, or until `iter_cap` is hit.
  `--total_target 5000` per process; two processes with different `--output_prefix` reproduce the paper's 10,000.
- Output: `output/<output_prefix>/<ligand stem>/<ligand stem>.sdf`, one record per retained molecule. If that
  file already exists the script exits early — delete it or change the prefix when you re-run.
- For a GPU-parallel driver that injects the model once and loops, use
  `case_study/clivia_8hze/run_generation.py --target clivia --seed 1 --output_prefix clivia_10k_s1 --total_target 5000`.

Seed inpainting (use this when you want to **keep a fluorophore core** and grow substituents around it):

```bash
python genbypkt.py --ckpt ... --pocket <rec>.pdb \
    --ligand my_fluorophore_core.sdf --seed_used --output_prefix core_grow --total_target 1000
```

`--seed_used` anchors the atoms of the ligand SDF and completes the rest of the molecule. `run_generation.py`
additionally has `--pin_scaffold` (pin the seed core in every iteration) and `--seed_scaffold` (constrain
generation to the shared 2,4-diaryl-quinoline core).

## Step 3 — select and rank

The paper's selection rule, implemented in `case_study/clivia_8hze/select_scaffolds.py`: no radicals,
|formal charge| ≤ 1, ≥ 20 π atoms, then Bemis–Murcko scaffolds counted and ranked. It reproduces the published
numbers exactly when run on the deposited table (1,080 molecules, 846 scaffolds, 15 occurrences of
2,4-diphenylquinoline, the tested scaffold):

```bash
python case_study/clivia_8hze/select_scaffolds.py
```

For a **new** library, write the equivalent table from your `output/.../*.sdf` (RDKit descriptors + SMARTS
features: π-atom count, aromatic rings, H-bond donors/acceptors, charge, radicals, SA score, plus docking
scores), then apply the same filters. Prefer scaffolds that are (i) frequent, (ii) drug-like, (iii) easy to
synthesise, (iv) not close analogues of the crystallographic dye, and (v) plausibly fluorescent (extended
conjugation, donor–acceptor character).

Downstream scoring in the repo:
- in-pocket minimisation: `util/mol_refine.py` (`Minimize`), calls `util/smina.static`;
- rDock protocol and pocket definitions: `case_study/kras_g4/rdock_protocol/`;
- RNAsmol ensemble scoring: `case_study/clivia_8hze/score_candidates_rnasmol.py` and
  `case_study/kras_g4/` equivalents (weights are external).

## Step 4 — verify and report

Before reporting, check:

1. the pocket file contains the expected nucleotides and no protein/water/ion contamination;
2. the SDF record count matches `--total_target` (or explain the shortfall);
3. duplicate SMILES are removed and scaffolds counted after canonicalisation;
4. the ranking rule is stated explicitly (which thresholds, which score, how ties break);
5. each shortlisted compound has: SMILES, 3D SDF, scaffold, frequency in the library, MW/logP/TPSA/HBD/HBA,
   SA score, docking score, and a one-line rationale (why it is worth ordering);
6. you state clearly what was computed and what was not (no experimental affinity, no measured fluorescence).

Deliver: `output/<run>/candidates_ranked.csv`, the shortlisted SDFs, and a short markdown report with the
commands you ran and the numbers you obtained.

## Known pitfalls

- `--pocket` wants the **full receptor**, not the pocket: a `<stem>_pocket.pdb` is derived automatically next
  to it, so pass a path whose stem is stable.
- The checkpoint is not in the repository; without it `genbypkt.py` fails at load time.
- `obabel` must be installed; the code calls it to add hydrogens to the pocket.
- Re-running with the same `--output_prefix` and existing output SDF silently skips generation.
- `config.yaml` must be the one shipped with the repo; a different `n_heads` mismatches the checkpoint.
- The `pi_atoms` column in the deposited `case_study/clivia_8hze/data/cold10k_score.csv` was computed with the
  generation-time bond perception; recomputing it with RDKit from SMILES gives slightly different counts, so
  use your own consistent definition and say which one you used.
- Do not retrain the model unless the task is explicitly to reproduce training; it needs the LMDB datasets and
  multiple GPUs.

## If you get stuck

Report exactly which step failed, the command, the error, and what you checked (pocket file, checkpoint path,
obabel/smina availability, GPU visibility). Do not invent file contents or scores.
