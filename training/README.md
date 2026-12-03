# training/

Every training entry point. Launchers live in `launchers/`.

| Script | Configuration |
|---|---|
| `pretrain_ed.py` | ligand-only electron-density pretraining (teacher checkpoint) |
| `finetune_full.py` | mixed-domain fine-tuning; produces the released checkpoint |
| `baseline_scratch.py` | no pretraining, no teacher, no contrastive term |
| `ablation_pretrain_only.py` | pretrained weights only |
| `ablation_pretrain_constrain.py` | pretrained weights + teacher–student alignment |
| `exped_train.py` | experimental-structures-only training variant |
| `prepare_filter_expdb.py` | removes PDB entries whose pockets resemble DUD-E test pockets |
| `prepare_crossdock_indices.py` | rebuilds CrossDocked index files |
| `prepare_rna_indices.py` | rebuilds the RNA fine-tuning split with the benchmark targets excluded |

## Configurations

The ablation pair is controlled by `--ckpt_path_teacher`:

- **Pretrain Only** — omit it. No teacher is loaded and the alignment/contrastive terms are zeroed.
- **Pretrain+Constrain** — set it to the pretrained teacher checkpoint.

Both scripts guard the load and zero the four alignment/contrastive terms, so an unset teacher yields a
valid run rather than a crash.

## Launchers

`launchers/*.sh` set the documented hyperparameters and resolve the repository root from their own
location, so they work regardless of the current directory. Set `CUDA_VISIBLE_DEVICES` to override GPU
selection.

## Known limitation

`baseline_scratch.py` calls `baseline_loss_one_step`, which is **not defined** in the released
`model/bfn4edmol.py`. Baseline retraining is therefore not reproducible as shipped; the baseline's
reported metrics are reproducible from its frozen outputs. This is a documented blocker, not a silent gap.

## RNA split

The RNA fine-tuning split is written by `prepare_rna_indices.py`. It drops every record whose structure
is an evaluation target: the 27 evaluable SMRTNet benchmark targets (including 8D5L, which lies outside
the training rows of the pocket-grouping table), the ROBIN targets and the DUD-E targets. The script
fails if an excluded structure survives, so the split cannot silently regress. Rebuilding the split on
the restored data drops 20 records (3 training, 17 validation) and leaves 353 training and 365
validation records.

The four fine-tuning scripts require `clean_dataset_onlyrna/OnlyRNA_benchmark_filtered.pkl` and stop
with an explicit message when it is missing; the unfiltered `OnlyRNA.pkl` must not be trained on.
