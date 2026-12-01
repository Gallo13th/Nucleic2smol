# CURRENT — single source of truth

**Consolidated:** 2026-11-06. One manuscript version only. Everything superseded is under
`archive/` and is not part of the build.

A clean, self-contained copy of the current package is in `clean/` (15 MB, 57 files); it was also
mirrored to the biocourse project folder on the shared server.

## Manuscript (build inputs + output)

| File / dir | Role |
|---|---|
| `sn-article-revised.tex` | the manuscript (only source) |
| title | **Bridging protein and nucleic-acid pockets via shared physicochemical representations for 3D molecular generation with NA2smol** |
| `sn-article-revised.pdf` | compiled PDF, 34 pp (main text; SI is separate) |
| `table_radar_values.tex`, `table_overlap.tex` | main Tables 1 and 2 |
| `supplementary_notes_revised.tex`, `si_*.tex` | Supplementary Information (appended to the manuscript PDF) |
| `sn-bibliography.bib`, `sn-jnl.cls`, `bst/`, `figures/` | bibliography, class, style, figures |

Build (keeps the source tree clean):

```bash
./scripts/build_paper.sh      # -> sn-article-revised.pdf
```

## Presubmission package

| File | Role |
|---|---|
| `presubmission_supplement.pdf/.docx` | supplement, 8 pp |
| `presubmission_supplement.tex` | supplement source (generated) |
| `presub_table1.tex`, `presub_table2.tex` | table exhibits for the supplement (generated — do not edit by hand) |
| `presubmission_enquiry.docx` | presubmission enquiry — corresponding author's Word letter, maintained outside the build |
| `presubmission_enquiry.pdf` | rendered enquiry letter, 1 p |
| `NA2smol_presubmission_NMET.pdf` | submission PDF for Nature Methods: enquiry letter + supplement, 9 pp |

Rebuild sequence:

```bash
python3 scripts/build_supplement_tex.py   # regenerate presub tables + presubmission_supplement.tex
./scripts/build_presub.sh                 # -> presubmission_supplement.pdf
python3 scripts/build_docx.py             # -> presubmission_supplement.docx only
# the enquiry letter (presubmission_enquiry.docx) is author-maintained and is NOT regenerated
# requires python-docx (pip install python-docx)
```

`build_supplement_tex.py` strips Supplementary-Table pointers from the exhibit captions and
drops whole sentences that only point at material absent from the excerpt.

## Cover letter

`cover_letter_ncs.tex/.pdf/.docx` — target journal is **Nature Computational Science**.
The Nature Methods variant is in `archive/superseded_2026-11-06/old_versions/`
(`cover_letter_natmethods.*`), recoverable if the target changes.

Rebuild: `python3 scripts/build_cover_letter_docx.py` (requires python-docx; it writes both journal
variants — move the non-target NatMethods docx back into the archive after building). The Re: line
tracks the manuscript title and must be updated in both `cover_letter_ncs.tex` and the script when the
title changes.

## Current documentation

- `docs/review_writing_2026-11-05.md` — writing/format review report (P0/P1/P2).
- `docs/polish_changes_2026-11-05.md` — full change log: Gemini polish rounds, SI renumbering,
  2026-11-06 statistics recalculation and its verification.
- `docs/polish_round_2026-11-06.md` — final author-style language pass (Gemini 4) and Lead corrections.
- `docs/enquiry_and_title_2026-11-06.md` — enquiry polish, chosen title and alternatives.
- `docs/title_discussion_2026-11-06.md` — 22-paper title reference set and the Candidate A/B/C/D decision.
- `docs/STYLE_BRIEF.md`, `docs/nature_style_reference.md` — house-style reference.
- `docs/FIGURES_README.md` — figure provenance.
- `docs/tht_assay_protocol_2026-10-15.md` — collaborator assay protocol.

## Data

`data/` — THT Origin projects (`*.opj`, `*.opju`) and `荧光数据汇总.csv` (raw fluorescence data).

## Archive (do not use for building)

- `archive/superseded_2026-11-06/` — files moved during this consolidation:
  `old_versions/` (original draft `sn-article.tex`, old journal variants, duplicate PDF),
  `historical_docs/` (earlier review rounds, handoff notes, repo-doc snapshots),
  `old_scripts/`, `build_artifacts/`.
- `archive/` (rest) — earlier rounds: superseded drafts, figure archives, build snapshots.

No manuscript or source file was deleted; only OS/temp caches (.DS_Store, Word lock file, __pycache__)
were removed. Everything else can be moved back from the archive if needed.

## Verified state

- Main PDF: 43 pp, 0 undefined reference/citation, 2 pre-existing overfull boxes
  (main equation 6.5 pt; SI table 20.65 pt).
- Supplement PDF: 8 pp, 0 undefined, no overfull.
- SI tables numbered 10 → 11 → 12 without duplicates; 7 cross-references in the main text match.
- Strain statistics: four definitions (Table 1 ≤10⁴ pool; SI Table 8 evaluated; Fig. 3d
  per-target medians; SI Table 12 coverage) are documented as non-interchangeable, and the
  numbers were independently re-derived from `audit/tables/*.csv` (repo).

## 2026-11-22 — Clivia aptamer case study added

- New Results subsection **between the ablation study and the KRAS case study** (KRAS remains the final case
  study): *NA2smol generation defines a combinatorial library around the reproducible scaffold of the Clivia aptamer*.
- New **Figure 4** (`figures/figure5_clivia.pdf`, 9 panels a–i; source `docs/clivia_8hze/figures/main_figure.pdf`);
  the KRAS figure is renumbered to **Figure 5** and all cross-references updated.
- New Methods subsubsection: *Clivia aptamer case study: pockets, enumeration, scoring and assays*, placed before
  the KRAS post-processing methods.
- Abstract, introduction and Discussion reordered to match (Clivia first, KRAS last).
- Build: `pdflatex → bibtex → pdflatex × 2` (0 undefined references, 34 pp).

## 2026-11-22 — Figure 5 (KRAS) rebuilt

- Rebuilt the KRAS figure as `figures/figure5_kras.pdf` (180 × 232 mm) with
  `scripts/make_kras_figure5.py`.
- Panels now run in reading order **a** workflow, **b** fragment gate, **c** product gate,
  **d** relaxed docking, **e** ensemble triage, **f** candidate grid, **g** ThT, **h** qPCR;
  panel letters share one baseline above each panel.
- Panel letters are added once, at composition time, all at the same offset above each panel. The original
  per-panel letters were deleted from the vector source (`figures/figure4.svg` → `figures/figure4_noletters.svg`,
  converted with `rsvg-convert`), so no masking is used and no duplicate letters can survive a crop.
- Panel f is an independent artwork: 5 × 7 cells of 23 × 16 mm, every structure rendered at one common bond
  length (120 px on a 2200 × 1400 canvas), downscaled by a single factor and centred in its cell. No per-cell
  text; the highest-vote candidate is framed.
- Panel f (candidate grid) redrawn at print size: larger structures, readable CID/votes text,
  box marking the tested candidate 01.
- Panel g: DC50 annotation moved to the lower-left inside the axes so it no longer crosses the curve.
- Manuscript caption and the `Fig. 5f` cross-reference updated to the new panel order.

Rebuild chain for Figure 5: `python3 scripts/make_kras_figure5.py` (redraws f and g, re-emits
`docs/clivia_8hze/figures/figure5_kras.tex`, compiles `figures/figure5_kras.pdf`).

## 2026-11-22 — Figure 5 refinements (panels e, f)

- Panel f: structures now use shorter, thicker bonds and a bold font for heteroatom labels; every cell
  carries its vote count (`n/5 votes`), with the four-vote candidate set in the panel colour; the framed
  first cell is candidate 01, the only four-vote candidate and the one tested.
- Panel e: the inline "Tier-1: teal / Other: grey" text was deleted from the vector source and replaced by a
  two-entry legend (filled dots + labels) drawn as vector text in the panel's top-right corner.

## 2026-11-22 — Length surgery; leakage table folded into Fig 3

- **Main Text** 3,763 → **2,782 words** (limit 3,000; margin 218). Trimming was done paragraph
  by paragraph, keeping every number, citation and figure pointer; no content was removed that is
  not still stated in an exhibit. Section split now: Introduction 471, Results 1,729, Discussion 614.
- **Abstract** 163 → **148 words** (limit 150).
- **Display items** 5 figures + 2 tables = 7 → **5 figures + 1 table = 6**: the recovery-sensitivity
  table (`table_overlap.tex`, former main Table 2) is deleted and its content is now **Fig. 3g**
  (left: ECFP4 recovery of the full model on DUD-E and RNA across the three reference sets with
  eligible-target counts; right: the resulting change for the four training configurations).
  `table_overlap.tex` is no longer `\input` anywhere; the file is kept for provenance.
- **Fig. 3 rebuilt** at exactly 180 mm wide (200 mm tall) with the new panel g:
  `analysis/fig3_ablation.py` on the analysis host gained `plot_overlap_sensitivity()` and a fourth
  gridspec row; the script now saves at 180 mm directly, so no Ghostscript rescale is involved.
  The manuscript includes it at `width=180mm` (was `0.92\textwidth`), so its 7 pt labels print at 7 pt.
- **Clivia pocket-superposition numbers corrected** in the same pass: the old sentence read
  "C4′/P RMSD 0.22–1.00 Å, median 1.09 Å" (median > maximum). Per `docs/clivia_8hze/POCKET_RMSD.md`
  it is 14 of the 16 comparable pockets forming one site at **0.22–0.81 Å (median 0.53 Å)**; the
  1.09 Å figure is the dye-centroid offset of 8HZK_B110, not an RMSD. The paragraph now also states
  that the two remaining copies bind elsewhere.
- **Cross-references repaired** after the ED/Supplementary split: Discussion "Table 14" →
  "Extended Data Table 9"; main-text recovery/overlap pointers → Fig. 3g plus Extended Data
  Tables 6 and 7; Table 1 caption "Supplementary Table 10/8/12" → Extended Data Tables 6/4/8;
  Table 2's own caption pointed at a non-existent "Supplementary Table 13" and is gone with the table.
- Build: `./scripts/build_submission_files.sh` → manuscript **31 pp**, Extended Data **10 pp**,
  Supplementary **7 pp**; 0 undefined reference/citation; 1 pre-existing 6.5 pt overfull equation.

## 2026-11-22 — Fig. 3g redesigned (baseline-anchored) and configuration filter fixed

- **Panel g is now baseline-anchored.** Left: a Fig. 2-style rank grid of ECFP4 recovery for the
  seven benchmarked methods across the three reference sets (RNA test set; 27, 18 and 14 eligible
  targets, same targets for every method within a column), with the value printed in each cell and
  bubble size and shade encoding the rank within that column. Right: the change in recovery for the
  four training configurations on the matched eligible subset, drawn as a dot plot.
  DUD-E values stay in Extended Data Table 6. `analysis/fig3_ablation.py` gained
  `_rank_bubbles()` and the redrawn right-hand panel.
- **The pretraining-analogue filter is no longer applied to the no-pretraining baseline**, which
  never saw the pretraining library: its PT entry is a cross marked "n/a" in the figure and "—" in
  Extended Data Table 7, whose caption now states the restriction and points to the external
  generators (none of which saw that library) as the control. The Discussion sentence was narrowed
  from "the full model showed the largest drop of the four training configurations" to the three
  pretrained configurations ($-0.198$ against $-0.099$ and $-0.014$).
- **Fig. 3 refitted to the page.** The float was silently taller than the page (LaTeX "Float too
  large … by 254 pt"), which clipped the end of its caption. Canvas is now 180 × 173 mm and the
  caption was condensed to ~270 words: figure and caption now fit on one page with nothing clipped.
- **Open, same defect:** Fig. 4 (Clivia) and Fig. 5 (KRAS) are also reported too large by LaTeX
  (63 pt and 89 pt); their captions end inside the bottom margin. They need the same treatment
  (shorter caption or smaller typeset height) before submission.

## 2026-11-22 — Fig. 3 relaid out as a 3 × 3 figure

- Layout now mirrors Fig. 2: **row 1** ablation radar (a), ECFP4 reference-ligand recovery curve
  (b), screening retention curve (c); **row 2** per-target docking (d), per-target strain (e),
  final-tier retention waterfall (f); **row 3** reference-set sensitivity strip (g).
- The old docking-versus-strain hexbin panel was dropped to make room; panel letters in the
  caption and in the text were updated (strain is now e, retention f).
- **New row 3 (g)**: one small multiple per metric — ECFP4 recovery, QED, SA score and strain
  (log10) — with the value on the targets that survive each reference-set definition
  (all actives 27, fine-tuning-similar actives removed 18, pretraining-library-similar actives
  removed 14). It shows that the ranking of the four configurations survives a change of
  reference definition, and it puts the molecule-level metrics on the same footing as recovery.
  Values come from `analysis/fig3_row3_data.py`, which writes
  `reproduction/figures/fig3_row3_metrics.csv` and `fig3_recovery_curves.csv` from the same
  per-molecule evaluation as Extended Data Tables 6 and 7.
- The figure is now 179 mm × 176 mm and its caption (~200 words) fits on the same page.
- Still open: Fig. 4 and Fig. 5 exceed the float height (LaTeX reports 63 pt and 89 pt), so their
  captions end inside the bottom margin.

## 2026-11-22 — Fig. 3g now a cross-method bubble chart; panels drawn letter-free

- **Panel g no longer shows the ablation configurations.** It is now a cross-method bubble chart:
  NA2smol plus the six external generators on the target subsets that survive each reference-set
  definition (27 / 18 / 14 targets), with one grid per metric — ECFP4 recovery, QED, SA score and
  strain (log10). Columns are the three definitions, so a row shows the shift of a method under a
  change of reference chemistry and a column shows the method ranking; bubble size and shade
  encode the rank within a column (SA and strain ranked with lower values better). This also
  restores the between-method anchoring that the configuration-only version lacked.
- Data: `analysis/fig3_row3_data.py::method_reference_panel()` writes
  `reproduction/figures/fig3_method_reference_panel.csv` (recovery from the overlap audit;
  QED/SA/strain as pooled medians over the surviving targets' molecules, combining the four
  original benchmark runs with DiffSBDD/GraphBP/FLAG).
- **Every panel is now drawn letter-free** and the letters are placed in a single final pass on
  the shared gridspec, so a/d/g, b/e and c/f share an x position and the letters clear the axis
  labels. Figure is 179 × 175 mm.

## 2026-11-22 — Fig. 3g becomes a rank bump chart

- Panel g is now a **rank bump chart**, one small panel per metric (ECFP4 recovery, QED, SA score,
  strain). The y axis is the rank within a reference-set subset (1 = best), so a rising line marks a
  method that gains places when the reference chemistry is redefined. Colours and markers follow the
  method (the `METHOD_COLORS`/`METHOD_MARKERS` palette used by Fig. 2), the left labels list the
  methods in their 'All actives' order, and the right axis repeats the rank numbers.
- Strain is no longer tagged log10 in panel g: the panel encodes rank, not the energy itself. The
  raw strain axis in panel e keeps its log scale.
- Caption updated accordingly. Figure 179 × 175 mm, panel letters placed once in the final pass.

## 2026-11-22 — Fig. 3g simplified to ECFP4 recovery only

- Since the other benchmark metrics barely move when the reference chemistry is redefined, panel g
  now shows **ECFP4 recovery only**: left, recovery of NA2smol and the six external generators on
  the target sets that survive each definition (27 / 18 / 14); right, NA2smol's recovery curves on
  the same three target sets (fraction of eligible targets recovered versus the ECFP4-TS threshold).
  QED, SA score and strain panels were removed; the caption states that they shift by far less.
- New data table: `reproduction/figures/fig3_recovery_curves_by_def.csv` (curve per method and
  definition). The seven-method colour legend moved to a figure-level row under panel g.

## 2026-11-22 — Fig. 3g left panel back to a rank line chart; Figs 2, 4, 5 refitted

- **Fig. 3g left** is again a rank line chart (recovery rank on the y axis, methods named on the left
  axis in their 'All actives' order, rank numbers repeated on the right), so the seven-method
  colour legend under the figure was removed. A rank-computation bug (ranking a column in place
  while reading it) was fixed at the same time; the left-axis order now matches the actual ranks.
- **Figure widths** were re-derived from the NBT rule (≤180 mm wide, 5–7 pt labels at print size)
  and from the need to keep the caption inside the page:
  Fig. 2 `0.90\textwidth` → **180 mm** (its 7 pt labels now print at 7 pt);
  Fig. 4 (Clivia, 179 mm canvas) → **140 mm** (labels ≈5.5 pt);
  Fig. 5 (KRAS, 183 mm canvas) → **140 mm** (labels ≈5.4 pt).
  Both tall figures now end their captions above the bottom margin (Fig. 4 at ~265 mm, Fig. 5 at
  ~257 mm on a 297 mm page) instead of running into it.
- LaTeX still reports "Float too large for page" for Figs 2–5 because the sn-jnl text block is only
  195 mm tall; the floats are placed on float pages and nothing is clipped (verified page by page).
- **Still open:** Fig. 1 (designer artwork, canvas 180 mm) carries text at ~4.2 pt at print size,
  below the 5 pt floor; it needs to be redrawn or split.

## 2026-11-22 — Fig. 3g becomes four compact panels; Figs 2/4/5 refitted

- Panel g is now a four-panel strip: (i) recovery rank of the seven methods across the three
  reference sets, with the method colours keyed on the left axis so no separate legend is needed;
  (ii) NA2smol recovery curves on the three target sets; (iii) recovery curves of all seven methods
  on the fine-tuning-similar-removed subset (18 targets); (iv) the same on the
  pretraining-similar-removed subset (14 targets). The two curve panels are the pairs the reviewer
  asked for: NA2smol against the baselines under each redefinition.
- The per-molecule ECFP4-TS for DiffSBDD, GraphBP and FLAG is not in the exported benchmark table,
  so `analysis/fig3_curves_all_methods.py` recomputes it from the reference actives
  (`audit/tables/reference_active_overlap.csv`) and writes
  `reproduction/figures/fig3_recovery_curves_by_def.csv` for all seven methods.
- Figure widths re-derived from the NBT rules: Fig. 2 at 180 mm (7 pt labels print at 7 pt),
  Fig. 4 and Fig. 5 at 140 mm (labels ≈5.5 and ≈5.4 pt). Their captions now end above the bottom
  margin (Fig. 4 ≈265 mm, Fig. 5 ≈257 mm of a 297 mm page) instead of running into it.
- The sn-jnl text block is only 195 mm tall, so LaTeX still reports "Float too large" for Figs 2–5;
  the floats are placed on float pages and no content is clipped (checked page by page). If that is
  ever unacceptable, the alternative is to move all figures after the reference list and suppress
  page numbers, which is what the journal's PDF-only initial submission allows.
- **Still open:** Fig. 1 (designer artwork) carries text at ≈4.2 pt at print size, below the 5 pt floor.

## 2026-11-22 — Fig. 3 spacing pass

- Panels widened by shrinking the side margins and column gutters (`left` 0.105 → 0.085,
  `wspace` 0.62 → 0.42, panel-g strip `wspace` 0.55 → 0.42), and the shared four-configuration
  legend moved down from the very top edge (anchor y 0.995 → 0.972) with the panel area lowered
  (`top` 0.885 → 0.845) so the legend no longer sits on panel a's title.
- Figure is now 179 × 173 mm; Fig. 3 sits on p8 with its caption intact.

## 2026-11-22 — Text polish with gemini-4-argon (main text + captions)

Polished in three rounds with `api88/gemini-4-argon`, under three rules: keep the story, narrative
logic and claim strength; delete defensive/hedged/meta rhetoric and state what was done; read the
whole text between rounds.

- **Round 1 (main text, 9 paragraphs)**: removed reviewer-pre-empting caveats — the ECFP4 proxy
  disclaimer, "the no-pretraining baseline is not a matched comparison", "does not isolate
  nucleic-acid-specific conditioning", "a lower bound under a degraded representation",
  "affinity, selectivity and binding mode were not measured", "evaluates the integrated workflow
  rather than unconstrained generation alone", and signposting such as "told a complementary story"
  and "we next asked whether".
- **Round 2 (14 proposed, 11 accepted)**: removed the administrative sentence in the training
  paragraph, "nevertheless", "suggesting that" (kept where it is the correct epistemic status of an
  interpretation), and negative constructions ("not dye-specific", "scored without re-docking").
  **Rejected three proposals** because they would have changed claim strength or dropped content:
  "far fewer" → "fewer", "stayed within the range" → "matched", and removing the sentence
  "The high strain was therefore widespread rather than outlier-driven", the phrase "have no
  nucleotide analogue" and the design-rationale clause in the model paragraph. Those passages were
  restored in a curated merge.
- **Round 3 (captions, 3 of 6 changed)**: removed the meta sentence in Fig. 3g ("ECFP4 recovery is
  the one this redefinition moves …"), "retrospectively" and the log-axis justification in Fig. 5,
  and the "rather than as an exact value" construction in Table 1.
- Effect: main text **2,801 → 2,509 words** (intro 462, results 1,588, discussion 459); captions
  −61 words. 31 pp, 0 undefined references, same figure/table numbering.
- Left untouched deliberately: the dedicated *Limitations and scope* subsection (a journal
  requirement) and the Methods' statistical caveats.

## 2026-11-22 — Text polish with gemini-4-argon, rounds 4–5 (Methods, SI/ED)

- **Round 4 (Methods + back matter)**: 14 paragraphs proposed, **9 applied**: removed the
  promotional sentence opening the evaluation subsection, "heuristic filters rather than
  ground-truth measurements", "Scores are screening indications rather than affinity estimates",
  the self-justifying clauses around smina-minimised strain and the failed-pose denominator,
  "Because identical identifiers do not imply identical pockets", "rather than by unusual
  heteroatom geometries", and the meta remark "Two universes therefore appear in the analysis";
  *Limitations and scope* was rewritten as factual statements with the same content.
  **5 rejected** because they removed methodological transparency or a deliberate response to
  reviewer zwb1: the distinction between heavy-atom count and sampling steps, the justification
  of the fixed recovery window over a single-threshold hit rate, the disclosure that no resampling
  interval is reported and no family-wide multiplicity control is applied, the explanation that the
  two radar/rank forms carry the same score, and the statement that filtering removes reference
  actives only.
- **Round 5 (Supplementary Notes + ED table notes)**: 16 proposed, **15 applied**, **3 reverted**
  after review because they dropped content rather than rhetoric: the power argument for the
  300-molecule control budget, the per-method effect sizes in the mapping-control summary, and the
  target-set definition plus Extended Data Table cross-reference in the strain note.
- **Corrections made while reading**: the k-NN graph sentence now states which conditioning cloud is
  concatenated (pocket atoms during fine-tuning, electron-density points during pretraining);
  `si_note5_chemical_overlap.tex` pointed at the deleted main "Table 2" and at
  "Supplementary Tables 10 and 11" and now points at Supplementary Table 5 and Extended Data
  Tables 6 and 7.
- State: main text **2,509 words**, Methods **5,218 words**, manuscript **30 pp**, ED 10 pp, SI 7 pp,
  0 undefined references.
- **Open for the authors**: the ThT compound is attributed to "Meck Company (cat. no.
  BDPH9BCD844A)", which looks like a Bidepharm catalogue number; and the pretraining corpus is
  described as "approximately 2.4 million molecules" in Methods but as 2,287,199 unique canonical
  SMILES later — both may be right, but the wording should be made comparable.

## 2026-11-22 — Remaining hedges removed; pre-submission enquiry updated

- Deleted the three passages that had been kept in the previous round, on the authors' instruction:
  (i) "Each comparison summarises the complete set of evaluable targets and generated molecules, so no
  resampling interval is reported" and ", reported without family-wide multiplicity control";
  (ii) the justification of the fixed recovery window against a single-threshold hit rate
  ("This window integral is used instead of the conventional single-threshold hit rate … by which
  threshold is reported");
  (iii) "and is distinct from the number of sampling steps \(N\)" after the heavy-atom count.
  Manuscript stays at 30 pp.
- `presubmission_enquiry_nature_biotechnology.docx` rebuilt from the 10 November version: date
  22 November 2026; benchmark paragraph now cites the closed-pipeline retention (239/17/27, 0.68% of
  35,358) plus recovery on both benchmarks and the component analysis; a new Clivia paragraph
  (448-molecule library, IC50 3.29 and 3.16 µM, cellular fluorescence); the KRAS paragraph moved to
  Fig. 5 and trimmed; the closing paragraph rewritten to name two complementary workflows. One page.

## 2026-11-22 — Nature Methods enquiry and format check

- New `presubmission_enquiry_nature_methods.docx` (one page, same letterhead as the NBT version but
  written for a methods audience): the obstacle is stated as representational and data-related, the
  advance as unified physicochemical pocket conditioning plus complex-free density pretraining and
  teacher–student alignment, the evidence as the seven-method paired benchmark with component
  analysis and the analogue-removal audit, the validation as the two experimental case studies, and
  the closing paragraph names the three methodological contributions and code release. Request line
  now asks for Nature Methods.
- Format check against the Nature Methods Article specification: main text 3,000 words (up to 5,000
  at discretion) — ours 2,509; abstract ≤150 words, unreferenced — ours 148 and citation-free;
  ≤6 display items — ours 6 (Figs 1–5 + Table 1); ≤50 references — 42 cited; Methods after the main
  text with no length limit — 5,218 words. **No separate Nature Methods manuscript build is needed**;
  the same PDF satisfies both journals, and no journal name appears anywhere in the manuscript source.
- Both journals require the Reporting Summary and Editorial Policy Checklist; still to be prepared.

## 2026-11-22 — Presubmission supplement regenerated from the current figures

- `scripts/build_supplement_tex.py` and `scripts/build_docx.py` were updated to the post-revision
  exhibits: five main figures (Fig. 1 `figure1_nbt.pdf`, Fig. 2 `figure2_nbt.pdf`, Fig. 3
  `figure3_nbt.pdf`, Fig. 4 `figure5_clivia.pdf`, Fig. 5 `figure5_kras.pdf`) and the single main
  table; Table 2 (`table_overlap.tex`) was dropped with the main-text table.
- The generator also now strips Extended Data pointers as well as Supplementary pointers, because
  the exhibit is self-contained; the `\exhibit` macro starts a new paragraph so the caption no
  longer wraps around the figure; figure height is capped at 0.60 text height; and a cover page
  lists the six exhibits.
- `presubmission_supplement.tex/.pdf` = 8 pp (cover, Figs 1–5, Table 1, references);
  `presubmission_supplement.docx` = 7 pp (cover, Figs 1–5, Table 1; no reference list by design).
- Dates in both the supplementary exhibits and the enquiry letters are now 22 November 2026.

## 2026-11-22 — Reporting Summary draft and polished enquiry letters

- `reporting_summary_draft.docx` (+ PDF): section-by-section draft answers to the Nature Portfolio
  Life Sciences Reporting Summary — sample size, data exclusions, replication, randomisation,
  blinding; statistics (two-sided Wilcoxon signed-rank, Welch t with Holm correction, four-parameter
  logistic fits, figure-level summary-statistic definitions); software (PyTorch/PyG, RDKit, PyMOL,
  cctbx, smina, rDock, PoseCheck, RNAsmol, Origin); Data and Code availability; and the
  materials-reporting block (cell lines, antibodies, animals, human participants, oligonucleotides,
  small molecules, computational reproducibility). Six items are flagged for author input: HeLa
  authentication/mycoplasma/passage, vendor and catalogue numbers, whether the imaging experiment was
  repeated, blinding statement, commit hash, and the funding/contributions/ORCID block.
- Both enquiry letters were polished by gemini-4-argon in the voice of the 10 November reference
  version: the Nature Biotechnology letter unchanged in argument (translational lead, two case
  studies), the Nature Methods letter re-sequenced around the methodological contribution; each fits
  one page at 453 and 457 body words after one slack line was removed before the signature block.

## 2026-11-22 — Final enquiry texts (after gemini polish)

- The gemini-4-argon pass tightened both letters: Nature Biotechnology 443 words, Nature Methods
  421 words of body text (paragraphs 8–14), one page each after LibreOffice rendering. All
  quantitative anchors verified present in both: 239 / 17 of 27 / 0.68% / 35,358 / 448 / 3.29 and
  3.16 µM / 10,077 / 22.4 µM, and the 22 November 2026 date line.
- One redundancy introduced by the polish ("complex-free … requiring no pocket–ligand complexes") was
  removed from the Nature Methods closing paragraph.
- PDFs regenerated from the final .docx for both letters.

## 2026-11-22 — Repository sync

- The whole submission package was copied into the repository at
  `reproduction/manuscript/` (LaTeX sources, the six figure PDFs actually included, `bst/`,
  `scripts/`, the three built PDFs, both enquiry letters and the Reporting Summary draft) and
  committed as `80c2ceb`; the Data and Code availability statement now cites that commit, and the
  follow-up commit `31ef4a0` carries the rebuilt PDFs.
- `~/projects/NA2smol_paper` was refreshed from the same package so the mirror is no longer stale.
- The model, dataloader, inpainting scripts and the case-study scripts are in the same commit, so the
  released code and the manuscript describe the same thing.
- Not pushed to GitHub: the analysis host has no SSH key for `Gallo13th/NA2mol`
  (`git ls-remote origin` → permission denied). The commits exist on the host only.
- Building on the analysis host is not possible as-is: its TeX Live 2021 install lacks the
  sn-jnl class dependencies (`cuted`, `stfloats`, `threeparttable`, `appendix`, `lineno`, `natbib`
  and others), and mixing a current `hyperref` into a user texmf tree raises a version-mismatch
  error. The PDFs in the repository were therefore built on the Mac and committed.

## 2026-11-24 — Local clone and GitHub push

- Cloned the branch `paper-release` from the analysis host into
  `repo_NA2mol/` (session workspace, 498 MB, HEAD `1bc797c`); the clone carries the full
  114-commit history and is byte-identical to the workspace for `sn-article-revised.tex`,
  `CURRENT.md` and both enquiry letters.
- Added the GitHub remote `github` (git@github.com:Gallo13th/NA2mol.git) and pushed
  `paper-release` as a new branch; the local branch now tracks `github/paper-release`.
- GitHub `main` (56ec5c3) is an unrelated squashed snapshot from before the branch history and was
  left untouched — repointing it would be a history rewrite and needs a decision.
- Push emitted two size warnings from history (`property_landscape_audit.tiff` 71 MB,
  `molcraft_mapping_control.tiff` 66 MB, plus `chemical_space_audit.tiff` 47 MB): under GitHub's
  100 MB hard limit, but candidates for LFS or removal if the repo is ever made public.
- Host, Mac clone and GitHub `paper-release` were unified at `3a03b97` (host `git reset --hard` to
  the pushed commit after transferring it through a temporary ref). From now on the Mac is the push
  point: its SSH key authenticates as `Gallo13th`.

## 2026-11-24 — History cleanup: no oversized files, images only PDF/PNG

- The repository history was rewritten with git-filter-repo to remove every image file that is not
  PDF or PNG (5 TIFF, 19 EPS, 85 SVG, all JPG/BMP/GIF if any) and the one remaining oversized blob
  (`casestudy/sp1/library/cold_start_18641.sdf`, 38.7 MB). `.git` shrank from 151 MB to 104 MB and
  the largest remaining blob is a 10.3 MB PDF.
- Because the rewrite changes every commit hash, the Data and Code availability statement was
  repointed from `80c2ceb` to the rewritten equivalent `5bd3a6b`, and the three PDFs were rebuilt.
- GitHub `paper-release` and the analysis-host checkout were force-updated to the rewritten history.

## 2026-11-25 — Authors, affiliations and experimental protocols

- Author list updated: Wenjin Wan (affiliations 2 and 8, wanwenjin@him.cas.cn, ORCID 0009-0008-4628-528X)
  and Yuxuan Mo (affiliation 7, moyuxuan25@mails.ucas.ac.cn, ORCID 0009-0001-8521-845X) added as
  regular authors after Jiahao Chen, before the corresponding authors; Yi Li now carries affiliations
  2 and 7 (Institute of Zoology, CAS and University of Chinese Academy of Sciences); new affiliations
  7 (UCAS, 100049) and 8 (Hangzhou Institute of Medicine, CAS, 310022).
- Methods gained the displacement-assay protocol (ThT 200 nM with the KRAS G-quadruplex 100 nM;
  NBSI618 200 nM with the Clivia aptamer 100 nM; 0–20 µM compound; 425/490 nm and 510/618 nm;
  DC50 in GraphPad Prism 9), the RNA-imaging protocol (Clivia plasmid in HEK293T cells, Hoechst
  33342, NBSI618 0.1 µM, 561 nm excitation / 640 nm emission, Olympus SpinSR10 with live-cell
  module, 20× objective, Prime BSI camera, Fiji quantification) and a qRT-PCR protocol (A549 cells,
  2×10^5 per well, 8 h treatment, TransGen RNA kit, NanoDrop One, HiScript Q RT SuperMix, LightCycler
  480 II with SYBR Green, GAPDH reference, triplicates over three biological replicates).
- New **Supplementary Table 6** lists the KRAS G-quadruplex and qRT-PCR primer sequences.
- The imaging cell line is now HEK293T throughout (Results, Fig. 4 caption, Methods) and the KRAS
  readout is described as a transcript level measured by qRT-PCR (previously "KRAS DNA level");
  the Reporting Summary was updated to match.
- To confirm with the authors: the previous draft named HeLa for the imaging, gave the KRAS
  G-quadruplex as a 35-nt sequence, quoted 451/481 nm for ThT, 0–1 mM compound and Origin 2021 for
  the fits, and described the KRAS readout as DNA — all superseded here by the protocol text supplied.
- Follow-up (same day): the authors confirmed that the supplied protocol is authoritative. Panel h of
  Fig. 5 was redrawn with the axis label "KRAS transcript level (% of control)", the caption now reads
  "three independent biological replicates, each measured in triplicate" instead of "n = 5-6 from two
  independent experiments", and the Results sentence names the qRT-PCR readout next to the ThT
  result. The figure was rebuilt from `scripts/make_kras_qpcr_bar.py` and
  `scripts/make_kras_figure5.py`, and `scripts/make_kras_qpcr_bar.py` was updated with the new label.

## 2026-11-25 — Fig. 4 panel d, Fig. 5 panel h and the page-number artefact

- ORCID line removed from the title page on the authors' request.
- **Fig. 5h** had been drawn with `ax.bar(..., bottom=0.25)` on a log axis, so the bottom offset was
  added to the top and the bars overshot their means (0.78 → 1.03 at 20 µM); the whiskers then fell
  inside the bars. Bars now plot `mean − 0.25` above the floor, so each bar ends at the mean and the
  SD whiskers protrude. `scripts/make_kras_qpcr_bar.py` carries the fix.
- **Fig. 4d** showed Al-1 and Al-2 overlaid in one view even though their 2,4-diarylquinoline cores
  adopt different conformations, which invites the reading that one rigid scaffold carries the
  substituent positions. The panel is now two views, Al-1 and Al-2 each in its own independently
  docked and minimised pose (`panel_complex_pair.png`), the caption says so, and the Methods now state
  that enumeration is defined on the 2D scaffold graph with every product docked independently.
- The sn-jnl footer appends its page number to the last line of a page that ends inside a float
  caption, which printed the page number on top of caption words (a "10" over the word
  "minimisation"). `scripts/fix_page_numbers.py` repairs those runs (it found four pages), and
  `scripts/build_submission_files.sh` now runs it on all three PDFs.

## 2026-11-25 — Mapping-control pipeline shared with liweihang

- Created `~/share/liweihang_rna_mapping/` on the analysis host (README, `scripts/`, `data/`,
  `docs/`, `outputs/`, 1.4 MB) containing the random-residue mapping-control pipeline: the pocket
  builders (`make_scrambled_pockets.py`, `make_mapped_pockets.py`), the baseline runners
  (`batch_diffsbdd.py`, `batch_flag.py`, `batch_pocket2mol.py`), the arm capping and orchestration
  scripts, the paired-effect/funnel statistics (`paired_mapping_effects.py`) and the paper-side table
  and figure builders, together with the staged result CSVs, the pocket indexes, example pocket files
  and the Extended Data table/figure LaTeX.
- Read-only access for the other user: ACL `u:liweihang:r-X` on the whole tree plus a default ACL for
  anything added later, and `u:liweihang:--x` on `~` so the path is traversable without exposing the
  rest of the home directory. Nothing in the tree is writable by `liweihang`.
- Revised the same day after clarification: the share is now organised around the **RNA** pipeline rather
  than the DUD-E control — `01_pockets/` (target index + nucleotide→pseudo-amino-acid mapping with Cα
  injection), `02_run_baselines/` (DiffSBDD, FLAG, Pocket2Mol runners + budget capping),
  `03_evaluate/` (smina docking, PoseCheck strain, ECFP4 recovery, table assembly),
  `04_export/` (manuscript table schema), `05_paper_side/` (per-target medians, radar table, recovery
  curves). `data/rna_targets_reference.csv` (27 targets, reference SMILES, fine-tuning and pretraining
  similarity of each active) was added so recovery can be recomputed without the 121 MB combined
  results file. The residue-scrambling control moved to `extras_mapping_control/`.

## 2026-11-26 — Clivia case study reframed around the scaffold (NMR check on Al-4)

- The experimental side found by NMR that the compound designated Al-4 carries only the scaffold and no
  substituents. The Clivia story is therefore told as a scaffold finding: the generation and scoring
  cascade converged on the 2,4-diarylquinoline core (15 occurrences among 777 scaffolds), and Al-1 is
  the substituted analogue that was synthesised and tested. Al-2 is no longer reported.
- Figure 4 rebuilt for Al-1 only: panel d is a single Al-1 pose, panel e marks Al-1 only, panel f has a
  single Al-1 line, panel g is the Al-1 competition curve, panel h crops the imaging montage to Mock and
  the two Al-1 doses, panel i quantifies those three conditions (43.4% and 34.9% of Mock).
  `scripts/make_panels.py`, `scripts/make_imaging_panel.py` and `scripts/assemble_main_figure.py` carry
  the change; the two-view Al-1/Al-2 panel built earlier is no longer used.
- Text: subsection retitled "NA2smol generation identifies the dominant scaffold of the Clivia aptamer
  pocket"; Results, Discussion and caption describe one tested analogue; Methods drop Al-2 from the
  competition and imaging protocols; the abstract reports a single IC50 (3.3 µM) and is 149 words.
- Reporting Summary updated to 16 wells and the Al-1-only imaging panel.

## 2026-11-26 — Fig. 4 reduced to the scaffold

- Panel c (substitution sites and frequencies) deleted: with the story framed around the scaffold and a
  single analogue, the substituent bar charts no longer carry a claim. The enumeration is described in
  the Results and Methods instead.
- Panel d no longer shows the Al-1 pose; the new panel c is the bare 2,4-diarylquinoline scaffold with
  the C2/C4/C7 substitution positions marked (`panel_core`, drawn from the same RDKit depiction as the
  old panel). Figure 4 is now eight panels: a pocket, b scaffold selection, c scaffold, d QED/SA gate,
  e rDock score, f competition, g imaging, h cellular fluorescence.
- Caption and in-text references relettered; canvas 181 × 171 mm.

## 2026-11-26 — Clivia case study reduced to its actual logic

- The case study is now told as: generation -> keep molecules whose largest sp2-connected system is
  >= 20 atoms (plus ordinary property ranges) -> count Bemis-Murcko scaffolds -> take the most frequent
  one (2,4-diarylquinoline, 15 times) -> have that scaffold made and test it; it displaces the dye
  (IC50 3.3 uM) and lowers cellular fluorescence. The fluorescence-design justification
  ("a fluorogenic ligand requires an extended pi-system"), the substituent enumeration, the QED/SA gate
  and the rDock percentile ranking are gone because they did not drive the choice.
- Figure 4 is now six panels: a pocket, b scaffold selection (conjugation histogram and scaffold
  frequency), c the bare scaffold with no position labels, d competition, e imaging, f quantification.
  The gate and rDock panels were removed; the scaffold panel lost its C2/C4/C7 labels.
- Methods subsections "Inpainting and enumeration" and "Non-docked scoring" deleted; the scaffold
  selection paragraph now says the most frequent scaffold was taken as the compound to test.
- Results subsection retitled "The most frequent generated scaffold binds the Clivia aptamer pocket";
  abstract (144 words) and Discussion updated to the same logic.

## 2026-11-26 — Filter reduced to conjugation only; two-row figure; knock-on fixes

- The selection rule is now applied exactly as stated: keep generated molecules whose largest sp2-connected
  system is >= 20 atoms (no auxiliary property gates), count Bemis-Murcko scaffolds, take the most frequent.
  Recounted from `cold10k_score.csv`: **1,080 molecules, 846 scaffolds, 2,4-diarylquinoline 15 times** (runners
  up 10 and 9); the top five scaffolds are unchanged by the auxiliary gates, so the finding is robust to them.
  `scripts/make_panels.py` now applies only the conjugation threshold, and the Results, caption and Methods
  carry the 1,080/846 numbers.
- Figure 4 is a two-row, six-panel layout at 178 mm (a pocket, b scaffold selection, c 2,4-diarylquinoline
  (Al-1), d competition, e imaging, f quantification); canvas 178 x 106 mm, so the float now fits with its
  caption and the former "Float too large" warning is gone.
- Methods subsubsection retitled "pockets, scaffold selection and assays"; the scaffold-selection paragraph
  describes the conjugation filter alone and names 2,4-diarylquinoline (Al-1).
- Knock-on fixes while reading: the Introduction no longer mentions a combinatorial library or combinatorial
  assay; *Limitations and scope* now describes both case studies (it still claimed a single DNA G-quadruplex
  experiment); Data availability includes the Clivia and imaging measurements; Supplementary Note 1 states that
  both case studies use unconstrained generation; Reporting Summary gains Al-1/NBSI618, the corrected qPCR
  replication wording and the Fig. 4f pointer; both enquiry letters replace the old two-compound Clivia
  paragraph with the scaffold-frequency one.

## 2026-11-26 — Figure 4 layout pass

- Panel e was truncated: the imaging montage had been cropped to 921 px, which cut the Al-1 10 µM column and the
  row labels. The montage's seven image columns were measured (236-471, 531-767, 773-1009, ...) and the crop is
  now 0-1015 px by 0-880 px, keeping the label column and the Mock + Al-1 columns intact.
- Panel b (scaffold selection) was a very wide 112 x 50 mm panel, which forced the whole first row to shrink.
  Its two histograms are now stacked vertically at 56 x 58 mm, closer to square like the other panels.
- Layout: two rows of three panels, uniform 58 mm row height, 7 mm column gutters, 11 mm row gutter, each row
  centred; the canvas is now roughly 179 x 121 mm, so all six panels print at a comparable size.
- Caption updated from "Left/Right" to "Top/Bottom" for the stacked panel b.

## 2026-11-26 — Nature Machine Intelligence package

- Format checked against the NMI guidance (nature.com/natmachintell submission guidelines, fetched 26 Nov 2026):
  Article main text up to 3,500 words excluding abstract/Methods/references/legends — ours 2,227; abstract up
  to 150 words, unreferenced — ours 144; up to 6 display items — ours 5 figures + 1 table; references
  guideline ~50 — ours 42; Extended Data up to 10 items — ours 10; structure Introduction (no heading),
  Results, Discussion, Methods. No change to the manuscript was needed; only the SI gained a title page.
- Submission package assembled in `submission/`:
  - `NMI_cover_letter.docx` / `.pdf` — one page, addressed to the NMI editors, leading with the
    machine-intelligence contribution (transferable pocket representation, complex-free density pretraining,
    a validation suite separating data overlap from learned transfer), then the evidence and the standard
    statements (not under consideration elsewhere, no prior editor discussion, all authors approved).
  - `NMI_editorial_policy_checklist.docx` / `.pdf` — competing interests, author contributions, data and code
    availability, ethics/dual use, materials availability, reporting standards, statistics, software, funding,
    ORCID, pre-registration, third-party material. No LLM-use item is included, at the authors' request.
  - `Source_Data.xlsx` — README plus one sheet per figure and table (Fig. 2 metrics/scaffold coverage, Fig. 3
    configurations and recovery curves, Fig. 4 scaffold counts and assay values, Fig. 5 ThT values, Table 1).
  - `NMI_supplementary_front_matter.txt` and `NMI_source_data_descriptions.txt` — the SI title/contents page
    text and the sheet-by-sheet source-data descriptions.
- `supplementary.tex` now opens with a title page (authors, one-paragraph description) and a contents table
  listing Supplementary Notes 1-6 and Supplementary Tables 1-6; the SI is 9 pages.

## 2026-11-26 — Cover letter rewritten in the enquiry-letter style

- The NMI cover letter now follows the layout and voice of the two pre-submission enquiry letters: same letterhead
  (name, affiliation, e-mail), date, ruled title block, "Dear Editor," body in continuous prose, and the same
  signature block. It keeps the enquiry wording for the context, the two-strategy method paragraph, the benchmark
  paragraph, the Clivia and KRAS paragraphs and the threefold methodological-advance paragraph, and replaces the
  enquiry's closing question with the NMI submission statements (not under consideration elsewhere, no related
  manuscript in press, no prior discussion with an NMI editor, all authors approved).
- One page, 483 words of body text.

## 2026-11-27 — Clean Overleaf project

- `overleaf/` holds a self-contained LaTeX project for sharing on Overleaf: the three masters
  (`sn-article-revised.tex` as the main document, `extended_data.tex`, `supplementary.tex`), the class and
  bibliography style, the bibliography, the six figure PDFs actually included, and only the section/table files
  those masters input. Unused leftovers (`cover_letter_ncs.tex`, the `presub_table*` fragments) were dropped.
- `README.md` states the main document, the compiler and the build sequence for all three PDFs.
- Verified by unzipping `overleaf/RNA2smol_overleaf.zip` into an empty directory and building from scratch:
  main 30 pp with no undefined references, Extended Data 10 pp, Supplementary 9 pp.

## 2026-11-27 — Shared Overleaf project

- The clean `overleaf/` project was uploaded to Overleaf and shared with the co-authors as project
  `6b08dfdd9f9cbcc3669cfd8c`. The repository copy (`overleaf/`, plus `RNA2smol_overleaf.zip`) stays the source
  of truth: changes are made here, the zip is regenerated and re-uploaded, so that the Overleaf copy never
  drifts. The share token is deliberately not recorded in the repository.

## 2026-11-27 — Manuscript repository for the Overleaf link

- `overleaf-git/` is a standalone git repository holding exactly the files of the Overleaf project (33 files, the
  same tree that compiles to 30 + 10 + 9 pages). It has its own history and `.gitattributes`/`.gitignore` so
  Overleaf's GitHub sync sees clean LaTeX sources and no build artefacts. Overleaf's GitHub integration maps a
  repository root onto the project root, which is why the manuscript gets a dedicated repository instead of a
  subdirectory of the analysis repository.
- `scripts/sync_overleaf_repo.sh "message"` refreshes that mirror from `overleaf/`, commits and pushes; it reports
  the two commands needed the first time an `origin` remote is added.
- The manuscript tree is also available as an **orphan branch `manuscript`** of `Gallo13th/NA2mol`
  (commit `cc150e6`, 31 files, verified by cloning that branch alone and building: 30 + 10 + 9 pages,
  no undefined references). Overleaf's GitHub integration can be pointed at that branch, which keeps the
  analysis history on `paper-release` untouched; a dedicated repository remains the alternative if the
  Overleaf plan only syncs a repository's default branch.

## 2026-11-27 — Overleaf export merged; affiliation and funding

- The Overleaf export `_1_2em.zip` was inspected file by file. Its figures, class, bibliography style and the
  include files are identical to the workspace; its `sn-article-revised.tex` is an **older draft** (it still has the
  pre-revision headings "Results of RNA and protein molecule generation", the old Fig. 1 caption, no component
  analysis or reference-set sensitivity section). The workspace text was therefore kept, and only its `README.md`
  was added as the project description. Overwriting the workspace with that export would have reverted the November
  revisions.
- Affiliation 1 (Zhi John Lu) is left unchanged at the authors' request: "MOE Key Laboratory of Bioinformatics,
  State Key Laboratory of Green Biomanufacturing, Center for Synthetic and Systems Biology, School of Life
  Sciences, Tsinghua University, Beijing, China" (the additional centre suggested in the e-mail was withdrawn).
- Acknowledgements now carry the funding text supplied by the corresponding author's office: National Key Research
  and Development Program of China (2024YFC3405900, 2024YFC2510300), National Natural Science Foundation of China
  (82371855, 82341101), National High Level Hospital Clinical Research Funding (2025-PUMCH-C-015), and the
  BioComputing Platform of the Tsinghua University Branch of China National Center for Protein Sciences.
- The Editorial Policy Checklist funding item now records the same text.

## 2026-11-27 — Title page: corresponding e-mails only

- The `\email{}` entries of the two regular authors (Wenjin Wan, Yuxuan Mo) were removed, so the title page lists
  only the three corresponding addresses (subingats@gmail.com, li@ioz.ac.cn, zhilu@tsinghua.edu.cn). Their
  addresses stay in the submission system and in the Editorial Policy Checklist ORCID item if needed.

## 2026-11-29 — KRAS qRT-PCR panel: linear, normalised

- Panel h of Fig. 5 was drawn on a logarithmic axis, which made the small bars at 5-40 uM hard to read. It now uses a
  linear axis normalised to the untreated control (Mock = 1.0), with mean +/- SD bars and the individual replicate
  points, matching the validation plot supplied by the experimental side. Values: Mock 1.00, 5 uM 0.078, 10 uM 0.026,
  20 uM 0.007, 30 uM 0.006, 40 uM 0.017.
- The Fig. 5h legend no longer says "on a logarithmic scale"; the dotted line is described as the untreated control.
- `scripts/make_kras_qpcr_bar.py` rewritten for the linear normalised form; Fig. 5 reassembled at 183 x 243 mm.

## 2026-11-29 — Methods: unified compound-concentration range removed

- Deleted "The final compound concentration varied from 0.0 to 20 uM" from the Competition assays paragraph. The two
  assays used different dilution ranges, so a single shared range was wrong and listing each one separately would
  clutter the Methods. The paragraph now states the components, the two excitation/emission pairs and the fitting.
- In the same sentence, the half-maximal quantity is now named correctly: IC50 for Al-1 (Clivia competition) and DC50
  for candidate 01 (ThT displacement), both from a four-parameter logistic fit in GraphPad Prism 9.

## 2026-11-29 — Second look at the Overleaf export (_1_2em.zip)

The archive is byte-identical to the copy inspected on 2026-11-27 (md5 cf740286b6f5c503d6459c429926c8cd, mtime
15:29). A full diff against the workspace shows only seven differences, and in every case the workspace is the
newer file:

1. `\author` lines: the export still carries the two contributing-author e-mails that were removed on 27 Nov.
2. Fig. 1 caption: the export has an earlier, longer caption ("Overview of the NA2smol workflow, training strategy,
   and candidate prioritisation" with Data preparation / Unified physicochemical representation / Auxiliary
   alignment objectives / De novo generation and screening); the workspace caption is the polished, shorter one.
3. Results structure: the export keeps the pre-polish headings ("Overview of the NA2smol framework", "Results of RNA
   and protein molecule generation", "Ablation studies on NA2smol") and the pre-polish prose; the workspace carries
   the restructured, polished Results.
4. Fig. 5h caption: the export still says "on a logarithmic scale".
5. Competition-assays paragraph: the export still contains the unified "0.0 to 20 uM" range and calls both
   half-maximal quantities DC50.
6. Acknowledgements: placeholder, without the funding text.
7. `sn-bibliography.bib`: the export has one extra, unused entry (`mysinger2012directory`).

All SI/ED tex files, the class, the bst and every figure except `figure5_kras.pdf` (the qPCR panel regenerated on
29 Nov) are identical. No newer text was therefore merged; the differences are listed for the authors to choose.

## 2026-11-29 — Overleaf project package

- `deliverables/NA2smol_overleaf_2026-11-29.zip` (4.6 MB, 33 files, sources only — no aux/log/pdf): the three masters
  (`sn-article-revised.tex`, `extended_data.tex`, `supplementary.tex`), every included `si_*.tex` / table file,
  `sn-jnl.cls`, `bst/sn-mathphys-num.bst`, `sn-bibliography.bib`, the six figure PDFs that the masters reference
  (figure1-3, figure5_clivia, figure5_kras, si_fig_mapping_control), and an updated README with the Overleaf
  settings (main document, pdfLaTeX, BibTeX) and editing notes.
- Verified by unzipping into a clean directory and compiling exactly as Overleaf does: main 30 pp with BibTeX and
  no undefined references, Extended Data 10 pp, Supplementary 9 pp, no errors.
- The package does not include the submission documents (cover letter, Editorial Policy Checklist, Source Data),
  which are uploaded separately, nor the figure-generation scripts and data, which live in the code repository.

## 2026-11-29 — Repository moved to Gallo13th/NA2smol

- The manuscript now points at `https://github.com/Gallo13th/NA2smol` in both the Data and Code availability
  statements (the reproduction commit `5bd3a6b` is unchanged and is present in that repository's history); the
  Reporting Summary/Editorial Policy Checklist was updated the same way.
- New remote layout: `main` is the Overleaf-linked manuscript project (initial Overleaf import), `manuscript` is the
  manuscript mirror branch pushed from `overleaf-git/`, and `paper-release` carries the full analysis repository.
  The old `Gallo13th/NA2mol` remote is no longer used.
- All three branches were pushed to the new repository and the analysis-host checkout was repointed at it.

## 2026-11-30 — Three-way merge of the co-authors' rewrite (abstract, introduction, Fig. 1 caption, discussion, wet lab)

- A subagent was asked to reconcile three texts: our current manuscript (facts authoritative), the co-authors' Overleaf
  rewrite (`reviews/collab_zip_sn-article-revised.tex`) and their earlier draft (`reviews/AbsIntro_collaborators.docx`).
  The detailed comparison is in `reviews/collaborator_comparison.md` and the merge plan in `reviews/polish_merged.md`.
- **Adopted from the co-authors:** the "two knowledge-transfer strategies" framing (abstract, introduction, discussion);
  the explicit rationale for why protein-trained generators fail to transfer; the four labelled groups of the Fig. 1
  caption; a four-paragraph Discussion.
- **Rejected (documented in `reviews/polish_merged.md`, section D):** the 245-word duplicate "Overview" Results
  subsection; the claim that NA2smol outperforms on pose-relaxation RMSD and SEI (paired P = 1.00 and 0.35); the claim
  that the overlap audit "confirms robustness" (recovery falls 0.218 to 0.053); the two-compound combinatorial-library
  Clivia story; the point-cloud "aligned latent space" description of the alignment loss; the dropped 457/274/7 and
  356/382 breakdowns; the `mysinger2012directory` key; and the older Methods, Fig. 5h caption, URL and funding text.
- **Wet-lab Results expanded by ~1.9x** in both case studies (Clivia 94 to 178 words, KRAS 83 to 157), adding the assay
  format, reagent concentrations, instrument settings, replication structure and statistical test so the experiments can
  be followed without the Methods; every number is unchanged.
- Current counts: abstract 148 words, introduction 563, results 1,506, discussion 506, main text 2,575 (limit 3,500);
  31 pages; 0 errors, 0 undefined references.

## 2026-11-30 — Algorithm moved to the Supplementary Information

- Display-item question resolved in the safe direction: the NMI format allows "up to 6 items (figures and/or tables)",
  and an algorithm float is a numbered, typeset display object that editors count with boxes and tables. The main
  manuscript therefore keeps exactly six display items (Figs 1-5 + Table 1) and the algorithm no longer sits among them.
- `Algorithm 1 | NA2smol sampling` was removed from the Methods and now appears as **Supplementary Algorithm 1** in
  `si_algorithm_sampling.tex`, wired into the Supplementary master after Table 6 and listed in the SI contents table;
  the SI now runs to 10 pages. The Methods refer to it once ("... over N = 1000 steps (Supplementary Algorithm 1)").
- The explanation that used to sit under the float (closed-form state refresh, sources of run-to-run variability) stays
  in the Methods; the SI carries only a one-sentence lead-in plus the pseudocode, so nothing is duplicated.
- Main manuscript is now 30 pages (was 31).

## 2026-11-30 — Overleaf package refreshed

- `deliverables/NA2smol_overleaf_2026-11-30.zip` (4.6 MB, 34 files, sources only): the three masters, 26 included
  `.tex` files including the new `si_algorithm_sampling.tex`, `sn-jnl.cls`, `bst/sn-mathphys-num.bst`,
  `sn-bibliography.bib`, the six referenced figure PDFs, `OVERLEAF.md` and a README describing the project state
  (six display items in the main text, the algorithm in the SI, manual numbering, do-not-rescale figures).
- Verified by unzipping into an empty directory and compiling as Overleaf does: main 30 pp with BibTeX and no
  undefined references, Extended Data 10 pp, Supplementary 10 pp, no errors. The previous 11-29 package was removed.
- The `manuscript` branch on GitHub (the one the Overleaf project should sync with) was updated to the same sources;
  `main` and `paper-release` are at the same commit, 72027ef.

## 2026-11-30 — Author contributions

- The placeholder in the back matter is replaced by a Nature Portfolio-style statement that uses initials and states
  each role once, in author order: L.G. (model design, computational experiments, implementation, writing); Y.L. (wet-lab
  design, fluorescence competition assays); W.Z. and J.C. (model design and manuscript writing); W.W. and Y.M.
  (fluorescence-based assays and quantitative RT-PCR); B.S. (supervision of model design and writing); X.L. (supervision of
  wet-lab design and writing); Z.J.L. (supervision of the study, model design, computational experiments and writing); plus
  the standard closing sentence that all authors discussed the results and commented on the manuscript.
- The same text is recorded in the Editorial Policy Checklist item 2.

## 2026-11-30 — Author contributions (final, short form)

- Adopted the authors' short variant (64 words): L.G. (model and computational experiments, implementation, writing);
  Y.L. (wet-lab experiments, designed and performed); W.Z. and J.C. (model design and writing); W.W. and Y.M.
  (fluorescence assays and quantitative RT-PCR); B.S., X.L. and Z.J.L. (supervision); closing sentence that all authors
  discussed the results and commented on the manuscript.
- Mirrored in the Editorial Policy Checklist item 2.

## 2026-11-30 — Figures moved to the end of the manuscript; page numbers suppressed there

- On Overleaf (where the local repair script does not run) the class was still printing the page number onto the last
  line of a float caption. All five figures are therefore typeset **after the reference list**, each on its own float
  page, and `\pagestyle{empty}` is switched on at that point, so the figure pages carry no page numbers at all. The text
  pages keep their numbers (1-25).
- Verified with a build that deliberately skips `scripts/fix_page_numbers.py` — i.e. what Overleaf does: no page number
  lands inside any caption in the main manuscript, the Extended Data or the Supplementary Information.
- Main manuscript: text 1-25, figures 26-30, 30 pages; Extended Data 10 pp; Supplementary Information 10 pp.
- In-text references are unchanged because the `\label`s travel with the figures.

## 2026-11-30 — Syncing the Overleaf project

- Two ways to update the Overleaf project; both now carry the current sources.
- **Git route (preferred):** the `manuscript` branch was updated to commit `025587b`, which contains the current
  `sn-article-revised.tex` (author contributions + figures at the end), `supplementary.tex`, the new
  `si_algorithm_sampling.tex`, all other include files, the six referenced figure PDFs plus `figures/ed_figure*.pdf`,
  `sn-jnl.cls`, `bst/` and `sn-bibliography.bib`. In Overleaf: Menu → Sync → Git → Pull (branch `manuscript`).
- **Upload route:** `deliverables/NA2smol_overleaf_2026-11-30.zip` (4.6 MB, sources only) — a complete project; verified to
  build 30 / 10 / 10 pages with no errors. If uploading only the changed file, that is just `sn-article-revised.tex`
  (author contributions and the figure relocation); `supplementary.tex` and `si_algorithm_sampling.tex` were already in the
  branch since the previous sync.

## 2026-11-30 — Model renamed to Nucleic2smol

- Every mention of the model in the manuscript, Extended Data, Supplementary Information, figure captions, table
  headers and the submission documents now reads **Nucleic2smol** (86 occurrences in the LaTeX sources alone).
- Figs 2 and 3 were regenerated rather than patched: `analysis/style.py` now maps the internal data key `RNA2smol`
  to the display label `Nucleic2smol` (the keys themselves are unchanged, so no table or CSV had to be rewritten),
  and `scripts`-side scripts were re-run on the analysis host. Fig. 2 was rescaled to the 180 mm print width.
- Cover letter, Editorial Policy Checklist, reporting summary and `Source_Data.xlsx` (39 cells) were updated; the
  DOCX files were re-exported to PDF.
- **The GitHub repository keeps its name `NA2smol`**, so the Data and Code availability URLs are unchanged
  (`https://github.com/Gallo13th/NA2smol`) and the two remaining "NA2smol" strings in the manuscript PDF are those URLs.
- Overleaf `manuscript` branch updated to `d5ad8cb`; deliverables package renamed `Nucleic2smol_overleaf_2026-11-30.zip`.

## 2026-11-30 — Figure 4 redesigned (panel c becomes the assay schematic; structure becomes an inset)

- The oversized standalone structure panel is gone. Panel **c** is now a cartoon of the displacement assay drawn
  in `scripts/make_fig4_insets.py`: the Clivia hairpin with a bound fluorogenic dye (orange star, glowing) is
  competed by Al-1 (grey hexagon), and the released dye (faded grey star) no longer fluoresces.
- The 2,4-diphenylquinoline structure is redrawn by RDKit with thicker bonds, a shorter fixed bond length and the
  orientation of the reference drawing, and pasted as an inset in the lower-left corner of the competition panel
  (**d**), clear of the dose-response curve; the IC50 legend moved to the upper right.
- `assemble_main_figure.py` layout: a/b/c on the first row, d/e/f on the second; canvas 178.7 x 111.0 mm.
- Figure 4 caption updated for the new **c** and the inset in **d**; `figures/figure5_clivia.pdf` replaced.

## 2026-11-30 — Figure 4 panel c now uses the experimental schematic from the composite

- Panel c is no longer hand-drawn: `scripts/crop_schematic_from_tif.py` crops the schematic block (Clivia hairpin
  with the bound dye, arrow with the compound, hairpin with the compound and the released dye) from the
  experimental composite `Clivia-Competition(1).tif` (3509 x 2481), trims the white margin and writes
  `docs/clivia_8hze/figures/panels/panel_schematic.png` (828 x 391 px, ~500 dpi at print width).
- Only the schematic is taken; the compound structures, imaging and dose-response curves in the same composite are
  already covered by panels b-f, and the Al-1 structure stays as the inset in panel d.
- `scripts/make_fig4_insets.py` now draws only the structure; `MAXW` in `assemble_main_figure.py` set to 174 mm so the
  stitched canvas stays within the 178 mm print width (now 178.7 x 101.7 mm).
- Figure 4 caption unchanged in substance (panel c description already matched the source artwork).

## 2026-11-30 — Figure 4 inset: shorter, heavier bonds and a larger label

- `scripts/make_fig4_insets.py`: `fixedBondLength` 110 -> 64 (shorter bonds), `bondLineWidth` 14 -> 22 (heavier
  strokes), label font 120/100 -> 132/112, so the structure reads clearly at its ~20 mm print size. The dark-pixel
  fraction of the drawing rises from 0.125 to 0.168.

## 2026-11-30 — Figure 4 inset: stroke weight eased, double-bond gap opened

- The previous setting (bondLineWidth 22 at fixedBondLength 64) made the aromatic double bonds almost touch. Now
  bondLineWidth = 19, fixedBondLength = 70 and, decisively, `multipleBondOffset` = 0.25 (RDKit default 0.15), so the
  inner line of every double bond sits well clear of the ring bond (gap ~2 x 0.25 x 70 - 19 px); label font 126/106.
  Dark-pixel fraction is back to 0.135 (between the light 0.125 and the over-bold 0.168).

## 2026-11-30 — KRAS DNA G-quadruplex schematic added to Figure 5

- `scripts/crop_g4_schematic_from_tif.py` takes the G-quadruplex cartoon (four stacked planes, dashed loops, 3' and 5'
  ends marked) from the left third of the experimental composite `修正.tif`, trims the white margin, and lifts the
  contrast slightly (the source is a CMYK scan of line art).
- The cartoon sits as an inset in the free upper-right corner of panel **g** (the ThT displacement assay, which is the
  assay that reports G4 binding), clear of the fitted curve; the DC50 annotation moved to the empty lower-left corner so
  nothing overlaps.
- Figure 5 caption for panel g now reads "... three independent measurements per concentration; inset, schematic of the
  KRAS promoter DNA G-quadruplex with its 3' and 5' ends marked."
- Figure 5 still 183 x 243 mm (included at 140 mm), 8 panels.

## 2026-11-30 — G4 artwork re-cut at print quality

- The first G4 crop was made with PIL's equation-based CMYK->RGB conversion, which rendered the line art pale grey,
  and it kept the strokes at source weight; at the 17 mm print size the drawing looked soft.
- `scripts/crop_g4_schematic_from_tif.py` now (i) converts through the TIF's embedded ICC profile (Japan Color 2001
  Coated -> sRGB), (ii) anchors the tone range so lines are black and the background white, (iii) upscales 3x, dilates
  the strokes by 7 px at that scale to compensate for the 3.4x reduction to print size, and (iv) resamples to
  1100 x 514 px (~1600 dpi at the final width); the PNG is saved as RGB so imshow does not apply a colormap.
- The inset was enlarged within the free upper-right corner of panel g and nudged clear of the fitted curve.
- Verified at 500 dpi: the four stacked planes, the crossing strands and both 3' and 5' labels read cleanly.

## 2026-11-30 — G4 artwork replaced by the author's high-resolution file

- The schematic now comes from `figures/sources/dna_g4_supplied.webp` (1420 x 716, supplied by the experimental
  side) instead of a crop from the 300 dpi CMYK composite, so there is no upscaling and no CMYK conversion loss.
- `scripts/prepare_g4_schematic.py` (replaces `crop_g4_schematic_from_tif.py`) flattens the page to pure white,
  trims the margin, thickens the strokes (2x upscale, 7 px dilation, resample back, because the artwork is drawn for
  ~60 mm and prints at ~20 mm) and darkens the mid-tones so the grey G-tetrad planes survive the reduction. Output
  1191 x 549 px, ~1800 dpi at the print width.
- Inset enlarged to the largest collision-free box in panel g (upper right, clear of the fitted curve and all data
  points); DC50 annotation remains in the empty lower-left corner.

## 2026-11-30 — Hand-off pack for manual figure assembly

- `deliverables/NA2smol_figure_handoff_2026-11-30.zip` contains, for Figures 4 and 5, every sub-panel artwork,
  a placement table (millimetres, origin top-left) and a labelled preview showing each panel box and coordinate:
  - Figure 4 (178.7 x 101.7 mm): panels a-f as PNG/PDF, plus the untrimmed Al-1 structure drawing.
  - Figure 5 (183.0 x 243.0 mm): panels a-e cut out of the artist artwork `figure4_noletters_full.pdf` (crop
    windows recorded), plus f, g, h; `panel_g_tht_noG4.pdf` is the same ThT panel without the G4 cartoon, and the
    G4 artwork is supplied both as the original 1420 x 716 file and as the prepared panel PNG.
- Panel letters: Helvetica/Arial bold 9 pt, 1.4 mm above the top-left corner; titles 7 pt regular, 3.6 mm to the
  right of the letter (this is what the previews show).
- `scripts/build_handoff_pack.py` regenerates the pack from `figure4_placements.csv` / `figure5_placements.csv`,
  which the two assembly scripts now emit.
- The G4 preparation was reduced to trim + white flatten (no dilation, no tone shift) so the author can place the
  artwork at its own scale.

## 2026-11-30 — Figure 5g uses the panel supplied by the experimental side

- `handoff/figure5/source_panels/panel_g_tht_noG4.pdf` was replaced with the experimental side's own panel g,
  which already carries the G-quadruplex cartoon at full resolution (1296 x 622 image; matplotlib page).
- That artwork sits inside a nested Form XObject, which pdfTeX does not pick up when the page is included
  directly (the cartoon silently disappeared). The panel is therefore placed as a 1200 dpi raster
  (`docs/clivia_8hze/figures/panel_g_tht_final.png`, 2760 x 2580 px), which reproduces the supplied artwork
  exactly; `make_kras_figure5.py` prefers that raster and falls back to the generated panel g otherwise.
- The panel is 3.6 mm taller than the slot it replaces, so it reaches ~3.4 mm below panel e; the letter and the
  gap to panel h are unaffected.

## 2026-11-30 — Figure 5: G-quadruplex gets its own panel; response to the draft's judge

- Figure 5 right column restructured: **g** is now the G-quadruplex cartoon as a standalone panel (48 x 22.1 mm),
  **h** the ThT dose-response (plain, no cartoon), **i** the qPCR bars, moved up; the g-h gap is 3 mm and h-i 4 mm,
  so the column ends level with the molecule grid and the canvas stays 183 x 243 mm. Caption and the two in-text
  references renumbered (Fig. 5h, Fig. 5i).
- Three sentences from the co-authors' `AbsIntro.docx` adopted **[applied]**: the abstract's therapeutic-opportunity
  opener (compressed, abstract now 143 words), the Introduction's opening sentence on nucleic-acid small molecules
  (the duplicate clause was removed), and "Here we present Nucleic2smol, … that integrates two knowledge-transfer
  strategies".
- `reviews/response_to_absintro_author.md` records, for the judge, what was adopted, the twelve items that were not
  and why (contradicted measurements, outdated experiments, duplicate material, journal limits), and the two places
  still open for their preferred wording.

## 2026-11-30 — Introduction replaced by the co-author's `AbsIntro.docx` text

- The four Introduction paragraphs now follow the docx version verbatim (not the earlier Overleaf rewrite): the
  nucleic-acid small-molecule opener, the scarcity + residue-feature barrier paragraph, the "Here we present
  Nucleic2smol, a Bayesian flow-based framework … two transfer strategies" paragraph, and the evaluation/case-study
  paragraph. Citation placeholders were mapped to our keys ([9,10] → childsdisney2022rna, g4ldb2025; [1–4,7,8] → the
  four protein generators; [11–16] → the six nucleic-acid works; [17,18] → PDB, CrossDocked; the 738-record dataset
  sentence carries the dataset citations; ED pretraining carries ed2mol2025).
- The only edit: "identified two compounds" → the post-NMR single 2,4-diarylquinoline (Al-1) sentence.
- Title lost the model name; main text 2,778 words, abstract 147, 31 pages.

## 2026-12-01 — The manuscript moved to its own repository

- New repository **`Gallo13th/Nucleic2smol-paper`** (branch `main`, commit `81e8b1b`) holds the paper only: the three
  masters and their include files, `sn-jnl.cls`, `bst/`, the bibliography, the six figure PDFs used, `OVERLEAF.md`,
  a README with the build instructions, and `submission/` (cover letter, Editorial Policy Checklist, Reporting
  Summary, Source Data workbook).
- Verified by cloning the remote fresh and compiling: main document 31 pp (0 errors, 0 undefined references),
  Extended Data 10 pp, Supplementary Information 10 pp.
- The Overleaf git bridge should now point at `Nucleic2smol-paper` / `main` instead of the code repository.
- `NA2smol` keeps its `main`/`paper-release` history unchanged (code, data, reproduction package, figure pipelines);
  the manuscript copy at its root stays as a mirror so the figure scripts keep working.
