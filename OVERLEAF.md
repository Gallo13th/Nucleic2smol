# Editing the manuscript on Overleaf

This repository is linked to the Overleaf project for the manuscript, so the LaTeX sources live at the
**repository root** and Overleaf compiles them in place.

- **Main document:** `sn-article-revised.tex`
- **Compiler:** pdfLaTeX (Overleaf runs BibTeX automatically)
- **Other documents:** `extended_data.tex` (Extended Data, 10 pp) and `supplementary.tex`
  (Supplementary Information, 9 pp) are separate masters; compile each by making it the main document.
- **Do not rescale the figures.** They are included at their final print size and the panel text is set
  for that width.
- **Numbering is manual in places** (`Eqs. (9)–(10)`, `Extended Data Table 6`, `Supplementary Table 6`)
  because the three documents are separate PDFs; search for the plain-text reference if you renumber.
- **Do not rename or reorder the `si_*.tex` files.** The Extended Data and Supplementary masters each
  `\input` a fixed list, and the note/table numbers live in the captions of those files.
- **Page-number quirk.** On a few pages the `sn-jnl` class prints the page number inside the last line of
  a float caption. It is cosmetic; the submitted PDFs are repaired afterwards with
  `reproduction/manuscript/scripts/fix_page_numbers.py`.

To rebuild the three submission PDFs locally:

```
bash reproduction/manuscript/scripts/build_submission_files.sh
```

The submission documents that are *not* part of the LaTeX project (cover letter, Editorial Policy
Checklist, Source Data) live in `reproduction/manuscript/submission/`.
