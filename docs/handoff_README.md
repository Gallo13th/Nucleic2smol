# Sub-figure artwork and placement — Figures 4 and 5

Everything needed to reassemble the two composite figures by hand (Illustrator, Inkscape, PowerPoint,
Affinity, etc.). Each folder contains the artwork, a placement table and a labelled preview.

## Conventions

- **Units:** millimetres. **Origin:** top-left corner of the canvas; y increases downwards
  (the same numbers appear on the labelled previews).
- Place each panel at its `x_mm` / `y_mm`, scaled to exactly `w_mm × h_mm`; do not rescale afterwards,
  the panel text is set for that size.
- Panel letters are set in Helvetica/Arial **bold at 9 pt**, placed 1.4 mm above the panel's top-left
  corner; the panel titles are 7 pt regular, 3.6 mm to the right of the letter.

## Figure 4 — Clivia aptamer (canvas 178.7 × 101.7 mm)

| panel | source file | x | y | w × h (mm) |
|---|---|---|---|---|
| a | `figure4/source_panels/panel_pocket_8HZE_NI4.png` | 2.0 | 0.0 | 42.6 × 38.1 |
| b | `figure4/source_panels/panel_filter_scaffold.png` | 51.6 | 0.0 | 39.4 × 38.1 |
| c | `figure4/source_panels/panel_schematic.png` * | 98.0 | 0.0 | 80.6 × 38.1 |
| d | `figure4/source_panels/panel_competition.png` | 2.0 | 49.1 | 53.0 × 46.6 |
| e | `figure4/source_panels/panel_imaging.png` | 62.0 | 49.1 | 53.8 × 46.6 |
| f | `figure4/source_panels/panel_imaging_quantification.png` | 122.8 | 49.1 | 53.4 × 46.6 |

\* panel c is the displacement cartoon taken from `Clivia-Competition(1).tif` (left part);
the original TIF is not copied here — the prepared PNG is what the figure uses.

The Al-1 structure inside panel d is part of `panel_competition.png`; the separate, untrimmed
structure drawing is `figure4/source_panels/panel_core_compact_unused.png` if you want to place it
yourself. Its RDKit parameters (for a matching look) are in `scripts/make_fig4_insets.py`:
`bondLineWidth = 19`, `fixedBondLength = 70`, `multipleBondOffset = 0.25`, rotation 180°.

## Figure 5 — KRAS case study (canvas 183.0 × 243.0 mm)

| panel | source file | x | y | w × h (mm) |
|---|---|---|---|---|
| a | `figure5/source_panels/panel_a_workflow.pdf` | 4.0 | 8.0 | 175.0 × 52.1 |
| b | `figure5/source_panels/panel_b_fragment_gate.pdf` | 4.0 | 67.1 | 41.1 × 50.0 |
| c | `figure5/source_panels/panel_c_product_gate.pdf` | 50.1 | 67.1 | 37.4 × 50.0 |
| d | `figure5/source_panels/panel_d_relaxed_docking.pdf` | 92.5 | 67.1 | 37.4 × 50.0 |
| e | `figure5/source_panels/panel_e_ensemble_triage.pdf` | 134.9 | 67.1 | 35.4 × 50.0 |
| f | `figure5/source_panels/panel_f_grid.pdf` | 4.0 | 124.1 | 115.0 × 114.8 |
| g | `figure5/source_panels/panel_g_tht.pdf` | 133.0 | 124.1 | 50.0 × 43.1 |
| h | `figure5/source_panels/kras_qpcr_panel_h.pdf` | 133.0 | 179.2 | 46.0 × 43.0 |

- `source_combined/figure4_noletters_full.pdf` is the original artist artwork (237.8 × 279.0 mm) from
  which panels **a–e** were cut; the individual PDFs above are already cropped to the right window,
  so they can be placed directly. The crop windows are also listed in `placements.csv`.
- **Panel g variants:** `panel_g_tht.pdf` already contains the G-quadruplex cartoon; the same panel
  without it is `panel_g_tht_noG4.pdf` (see `handoff/figure5/source_panels/panel_g_tht_noG4.pdf`).
  The cartoon itself, at its native resolution as supplied, is
  `g4_artwork/dna_g4_supplied.webp` (1420 × 716) and the prepared panel version is
  `g4_artwork/kras_g4_schematic_prepared.png` (1191 × 549, white flattened, margin trimmed).
  If you place it yourself in the inset-free panel g, the box we used is
  x = 0.575, y = 0.535, w = 0.425, h = 0.445 in axes fractions, i.e. **x 28.8 mm, y 23.1 mm from
  the panel's bottom-left, 21.3 × 19.2 mm**, keeping it clear of the fitted curve.

## Also in this pack

- `figure5/canvas_preview_labelled.png`, `figure4/canvas_preview_labelled.png` — the assembled figure
  with every panel boxed and annotated (use these as the positioning map).
- `placements.csv` in each folder — the same numbers in machine-readable form, plus the crop windows.
