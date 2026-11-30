#!/usr/bin/env python3
"""Build the hand-off pack: every sub-panel artwork, its placement and a positioning map.

Run after `make_kras_figure5.py` and `assemble_main_figure.py`, which write the placement CSVs.
"""
import csv
import shutil
import subprocess
from pathlib import Path

import pikepdf
from PIL import Image, ImageDraw, ImageFont

ROOT = Path.cwd()
HAND = ROOT / 'handoff'
FIG = ROOT / 'docs/clivia_8hze/figures'
PAN = FIG / 'panels'
COMBINED = ROOT / 'figures/figure4_noletters.pdf'
SRC_W, SRC_H = 237.8, 279.0   # the artist artwork, mm

PANEL_NAMES = {'a': 'panel_a_workflow', 'b': 'panel_b_fragment_gate', 'c': 'panel_c_product_gate',
               'd': 'panel_d_relaxed_docking', 'e': 'panel_e_ensemble_triage'}


def cut_combined(rows, out_dir):
    """Slice panels a-e out of the artist artwork with per-page crop boxes."""
    out_dir.mkdir(parents=True, exist_ok=True)
    for r in rows:
        trim = r['crop_mm_left_right_top_bottom']
        if not trim:
            continue
        left, right, top, bottom = [float(v) for v in trim.strip('()').split(',')]
        x0, x1, y0, y1 = left, right, SRC_H - bottom, SRC_H - top
        mm = 72 / 25.4
        pdf = pikepdf.open(COMBINED)
        for page in pdf.pages:
            box = [x0 * mm, y0 * mm, x1 * mm, y1 * mm]
            page.CropBox = box
            page.MediaBox = box
        pdf.save(out_dir / f"{PANEL_NAMES[r['panel']]}.pdf")


def labelled_preview(pdf, canvas_mm, rows, out, header, mode):
    font_path = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
    try:
        font = ImageFont.truetype(font_path, 20)
        font_hdr = ImageFont.truetype(font_path, 21)
    except Exception:
        font = font_hdr = ImageFont.load_default()
    tmp = '/tmp/_handoff_prev'
    subprocess.run(['pdftoppm', '-r', '220', '-png', '-singlefile', str(pdf), tmp], check=True)
    im = Image.open(tmp + '.png').convert('RGB')
    d = ImageDraw.Draw(im)
    k = im.width / canvas_mm[0]
    for r in rows:
        x, w, h = float(r['x_mm']), float(r['w_mm']), float(r['h_mm'])
        y = canvas_mm[1] - (float(r['y_from_bottom_mm']) + h) if mode == 'bottom' else float(r['y_from_top_mm'])
        d.rectangle([x * k, y * k, (x + w) * k, (y + h) * k], outline=(200, 30, 30), width=3)
        txt = f"{r['panel']}: x {x:.1f}, y {y:.1f} (from top), {w:.1f} x {h:.1f} mm"
        tw = d.textlength(txt, font=font)
        d.rectangle([x * k + 2, y * k + 2, x * k + tw + 12, y * k + 28], fill=(255, 255, 255))
        d.text((x * k + 6, y * k + 4), txt, fill=(200, 30, 30), font=font)
    d.rectangle([0, 0, im.width - 1, 44], fill=(255, 255, 255))
    d.text((8, 8), header, fill=(0, 0, 0), font=font_hdr)
    im.save(out)


def main():
    rows4 = list(csv.DictReader(open(FIG / 'figure4_placements.csv')))
    rows5 = list(csv.DictReader(open(FIG / 'figure5_placements.csv')))
    shutil.rmtree(HAND, ignore_errors=True)
    HAND.mkdir()

    # ---------------- Figure 4 ----------------
    f4 = HAND / 'figure4'
    (f4 / 'source_panels').mkdir(parents=True)
    for r in rows4:
        for ext in ('.png', '.pdf'):
            src = Path(r['source_png']).with_suffix(ext)
            if src.exists():
                shutil.copy2(src, f4 / 'source_panels')
    shutil.copy2(PAN / 'panel_core_compact.png', f4 / 'source_panels/panel_core_compact_unused.png')
    shutil.copy2(FIG / 'figure4_placements.csv', f4 / 'placements.csv')
    shutil.copy2(FIG / 'main_figure.png', f4 / 'canvas_preview_300dpi.png')
    labelled_preview(ROOT / 'figures/figure5_clivia.pdf', (178.7, 101.7), rows4,
                     f4 / 'canvas_preview_labelled.png',
                     'Figure 4 - canvas 178.7 x 101.7 mm - panel origin from the top-left corner', 'top')

    # ---------------- Figure 5 ----------------
    f5 = HAND / 'figure5'
    (f5 / 'source_panels').mkdir(parents=True)
    (f5 / 'source_combined').mkdir(parents=True)
    cut_combined(rows5, f5 / 'source_panels')
    for r in rows5:
        src = Path(r['source'])
        if src.suffix == '.pdf' and 'figure4_noletters' in src.name:
            continue                      # panels a-e are cut above
        if src.exists():
            shutil.copy2(src, f5 / 'source_panels')
    shutil.copy2(COMBINED, f5 / 'source_combined/figure4_noletters_full.pdf')
    shutil.copy2(PAN / 'panel_g_tht_noG4.pdf', f5 / 'source_panels/panel_g_tht_noG4.pdf')
    if (FIG / 'panel_g_tht_final.png').exists():
        shutil.copy2(FIG / 'panel_g_tht_final.png', f5 / 'source_panels/panel_g_tht_supplied_1200dpi.png')
    (f5 / 'g4_artwork').mkdir()
    shutil.copy2(ROOT / 'figures/sources/dna_g4_supplied.webp', f5 / 'g4_artwork')
    shutil.copy2(PAN / 'kras_g4_schematic.png', f5 / 'g4_artwork/kras_g4_schematic_prepared.png')
    shutil.copy2(FIG / 'figure5_placements.csv', f5 / 'placements.csv')
    shutil.copy2(FIG / 'figure5_kras.pdf', f5 / 'canvas_preview.pdf')
    labelled_preview(FIG / 'figure5_kras.pdf', (183.0, 243.0), rows5,
                     f5 / 'canvas_preview_labelled.png',
                     'Figure 5 - canvas 183.0 x 243.0 mm - panel origin from the top-left corner', 'bottom')

    shutil.copy2(ROOT / 'docs/handoff_README.md', HAND / 'README.md')
    print('handoff built:', sorted(p.name for p in HAND.iterdir()))


if __name__ == '__main__':
    main()
