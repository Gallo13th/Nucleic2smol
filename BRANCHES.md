# Repositories

| Repository | Contents |
|---|---|
| **`Gallo13th/Nucleic2smol-paper`** (branch `main`) | **the manuscript** — LaTeX sources, figures, submission documents. This is what the Overleaf project is bound to. |
| `Gallo13th/NA2smol` (default branch `main`, plus `paper-release`) | model code, benchmark data, reproduction package, figure-generation scripts. A working copy of the manuscript is also kept at the repository root so that the reproduction scripts and the figure pipelines run unchanged. |
| `manuscript` branch of `Gallo13th/NA2smol` | legacy mirror used before the dedicated paper repository existed; no longer the place to edit. |

## Publishing flow

1. Edit in Overleaf (bound to `Nucleic2smol-paper`, branch `main`) or locally in the workspace.
2. Rebuild the three PDFs locally with `bash reproduction/manuscript/scripts/build_submission_files.sh`.
3. Commit the sources to `Nucleic2smol-paper` and the build products to `NA2smol` (`reproduction/manuscript/`).

The GitHub repository name `NA2smol` is what the Data and Code availability statements cite; do not rename it.
