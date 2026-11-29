# Branch layout

| Branch | Contents | Who writes to it |
|---|---|---|
| `main` (default) | the whole repository — code, analysis, reproduction package, **and** the manuscript LaTeX sources at the root | the authors, via `git push` |
| `paper-release` | same tree as `main`, kept for the release/commit hash cited in the Data and Code availability statement | the authors |
| `manuscript` | manuscript only: the 21 `.tex` files, `sn-jnl.cls`, `sn-bibliography.bib`, `bst/`, `figures/`, `OVERLEAF.md` | **the Overleaf project** |

## Why the manuscript lives at the repository root

Overleaf's git bridge compiles a linked project from the repository root, so the three masters
(`sn-article-revised.tex`, `extended_data.tex`, `supplementary.tex`), the class, the bibliography style
and the figures are at the root rather than under `reproduction/manuscript/`. The non-LaTeX submission
files (cover letter, Editorial Policy Checklist, Source Data, figure data) remain under
`reproduction/manuscript/`.

## Overleaf settings

- **Branch to sync with:** `manuscript` (so that Overleaf round-trips cannot touch the code on `main`).
- **Main document:** `sn-article-revised.tex`; **compiler:** pdfLaTeX.
- Editing conventions are in [`OVERLEAF.md`](OVERLEAF.md).

If Overleaf is left tracking `main` instead, it will still compile (the sources are at the root), but its
push-back would commit the manuscript-only tree over the code repository; recover with
`git push --force github main paper-release` if that happens.
