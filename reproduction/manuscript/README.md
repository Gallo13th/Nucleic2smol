# Manuscript

The manuscript is **not** stored in this repository any more. It lives in its own repository, so that the code,
the benchmark data and the paper can be versioned independently:

> **https://github.com/Gallo13th/Nucleic2smol-paper** (branch `main`)

## Direct index

| Document | File in the paper repository |
|---|---|
| Main manuscript | [`sn-article-revised.tex`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/sn-article-revised.tex) — compiled: [`sn-article-revised.pdf`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/sn-article-revised.pdf) |
| Extended Data | [`extended_data.tex`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/extended_data.tex) — compiled: [`extended_data.pdf`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/extended_data.pdf) |
| Supplementary Information | [`supplementary.tex`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/supplementary.tex) — compiled: [`supplementary.pdf`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/supplementary.pdf) |
| Figures 1–5 | [`figures/`](https://github.com/Gallo13th/Nucleic2smol-paper/tree/main/figures) |
| Cover letter, Editorial Policy Checklist, Reporting Summary, Source Data | [`submission/`](https://github.com/Gallo13th/Nucleic2smol-paper/tree/main/submission) |
| Adoption notes, comparison table, highlighted review copy | [`reviews/`](https://github.com/Gallo13th/Nucleic2smol-paper/tree/main/reviews) |
| Sub-panel artwork for manual figure assembly | [`handoff/`](https://github.com/Gallo13th/Nucleic2smol-paper/tree/main/handoff) |
| Build scripts (three PDFs, page-number repair) | [`scripts/build_submission_files.sh`](https://github.com/Gallo13th/Nucleic2smol-paper/blob/main/scripts/build_submission_files.sh) |

## What stays here

This folder keeps only the **figure-generation scripts** that turn benchmark outputs into the artwork used by the
paper (`make_panels.py`, `assemble_main_figure.py`, `make_kras_figure5.py`, …). They write into `docs/clivia_8hze/`
and `figures/` at the repository root; the resulting PDFs are then copied into the paper repository.

The Overleaf project is bound to `Nucleic2smol-paper` / `main`.

## Generated artwork

The manuscript figures are **not** versioned in this repository; they are produced by the figure scripts from the
benchmark outputs (`make_panels.py`, `assemble_main_figure.py`, `make_kras_figure5.py`, …), written into `figures/`
and then copied into the paper repository. `figures/` therefore ships empty apart from a placeholder.
