# Editing the manuscript on Overleaf

The manuscript now lives in its own repository:

**https://github.com/Gallo13th/Nucleic2smol-paper** — branch **`main`**

Point the Overleaf git bridge at that repository and branch. Overleaf compiles from the repository root, so the
three masters, the class, the bibliography style, the figures and the include files sit at the top level:

- **Main document:** `sn-article-revised.tex`
- **Compiler:** pdfLaTeX (Overleaf runs BibTeX automatically)
- **Other documents:** `extended_data.tex` (Extended Data) and `supplementary.tex` (Supplementary Information) are
  separate masters; make each the main document to compile it.

## Editing conventions

- Do not rescale the figures: they are included at their final print size.
- Numbering is manual in places (`Eqs. (9)–(10)`, `Extended Data Table 6`, `Supplementary Table 6`) because the three
  documents are separate PDFs; search for the plain-text reference if you renumber.
- Do not rename or reorder the `si_*.tex` files; the masters `\input` a fixed list.
- The model code and the figure-generation scripts live in `Gallo13th/NA2smol`; this repository holds the paper only.

## Local build

```
bash reproduction/manuscript/scripts/build_submission_files.sh
```

in the code repository (`Gallo13th/NA2smol`), or the plain `pdflatex` + `bibtex` sequence described in the paper
repository's README.
