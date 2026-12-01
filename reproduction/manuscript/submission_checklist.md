# Submission checklist — Nature Machine Intelligence

Audited against the lab's *Tips for Paper Writing* (mkdocs.ncrnalab.org/publications/writing) and the NMI
format rules. Status: ✅ ready · ⚠️ needs a decision · ❌ missing.

## 1. Files the lab expects

| Item | Status | File / note |
|---|---|---|
| Cover letter (1 page) | ✅ | `submission/NMI_cover_letter.docx` / `.pdf` |
| Suggested reviewers (6) | ✅ | `submission/NMI_suggested_reviewers.docx` — **e-mail addresses and final availability check still to be filled in** (candidates: Hargrove, Disney, Jaffrey, Mergny, Tang, Du; no co-authorship or collaboration with any author) |
| Manuscript main text | ✅ | `sn-article-revised.pdf` (LaTeX, 31 pp; NMI accepts LaTeX) |
| Figures | ✅ | `figures/figure1_nbt.pdf … figure5_kras.pdf` (180 mm width, ≥5 pt labels), one file per figure available |
| Supplementary Information | ✅ | `supplementary.pdf` (10 pp) |
| Extended Data | ✅ | `extended_data.pdf` (10 items, the cap) |
| Supplementary data file(s) | ✅ | `submission/Source_Data.xlsx` (10 sheets) |
| Reporting Summary | ✅ | `submission/reporting_summary_draft.docx/.pdf` |
| Editorial Policy Checklist | ✅ | `submission/NMI_editorial_policy_checklist.docx/.pdf` |

## 2. Manuscript sections (lab template)

| Section | Status |
|---|---|
| Title, authors, affiliations | ✅ |
| Abstract + keywords | ✅ (abstract 150 words, keywords present) |
| Introduction | ✅ |
| Results | ✅ |
| Discussion | ✅ (NMI merges Conclusion into Discussion; no separate Conclusion heading) |
| (Online) Methods | ✅ |
| Author contributions, competing interests, data/code availability, acknowledgements | ✅ |

## 3. Writing-rule audit (automated pass over the three documents)

| Rule | Result |
|---|---|
| *P* italic and capital, *P*-value wording | ✅ no bare "P ="/"P-value" outside math |
| "vs." with the full stop | ✅ none written as "vs" |
| "e.g.," / "i.e.," with a comma | ✅ none without |
| "etc." / "and so on" | ✅ none |
| "obviously" | ✅ none |
| "significantly" in Results | ✅ removed — replaced by the actual Wilcoxon *q* values (mapping-control note) |
| "observed" / "performed" / "built" as main verbs | ⚠️ remaining uses are Methods-passive ("imaging was performed", "edges are built"); one Results use rewritten ("was competitive with") |
| "could" / "can" in Results claims | ⚠️ kept where the sentence is a statement of capability, not of this experiment (see the proofreading table) |
| Abbreviations defined at first use in each document | ⚠️ verified in the main text; Supplementary re-defines them in its own first note |
| Statistics on every comparison | ⚠️ **improved today**: the benchmark sentence now carries "paired Wilcoxon tests, *P* ≤ 5.5 × 10⁻³" and "*P* = 1.00 / 0.35" for RMSD/SEI. Remaining: the Results text still quantifies the screening cascade without *P* values, because that comparison is a count, not a test (documented in Extended Data Table 3) |
| Figure legends complete (n, error bars, test, colours) | ✅ all five legends state n, error definition and test where a test applies |
| Colour accessibility, axis-label font size | ✅ checked at print size; the radar/molecule grids use the teal–grey palette |

## 4. Still needs input from the authors

| Item | Why |
|---|---|
| ORCID iDs for all authors | required in the submission system, not in the manuscript |
| E-mail addresses + final confirmation for the six suggested reviewers | names only in the draft |
| Data and code deposition | the statements promise a Zenodo/repository deposit of model checkpoints and generated-output archives; the DOI must be inserted before acceptance |
| Author order / equal contribution confirmation | current order as displayed |
| Funding paragraph | confirmed by the corresponding author's office (2024YFC3405900 etc.) |
| Figure 1 label size | ~4.2 pt in the designer's artwork, below the 5 pt guideline; needs a re-export from the original vector file |

## 5. Style details that come from the journal, not the lab template

- The lab template asks for Times New Roman 11 pt, double spacing, no first-line indent. NMI submissions in LaTeX
  use the `sn-jnl` class, which sets the journal's own typography (10 pt, single spacing, indented paragraphs, line
  numbers). Switching the class off would break the page/line layout the editors expect, so the class is kept; the
  Word-template conventions apply only when a Word file is submitted.
