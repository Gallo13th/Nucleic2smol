#!/usr/bin/env python3
"""Compact Al-1 structure and the aptamer-displacement schematic for Figure 4."""
import io
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrow, Polygon
from PIL import Image

OUT = 'docs/clivia_8hze/figures/panels'
MM = 1 / 25.4

# ---------------------------------------------------------------- structure
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D

mol = Chem.MolFromSmiles('c1ccc(cc1)-c1cc(-c2ccccc2)c2ccccc2n1')
mol = Chem.RemoveHs(mol)
W, H = 40, 34
d = rdMolDraw2D.MolDraw2DCairo(int(W * 28), int(H * 28))
o = d.drawOptions()
o.bondLineWidth = 14
o.fixedBondLength = 110
o.padding = 0.02
o.addStereoAnnotation = False
o.useBWAtomPalette()
o.maxFontSize = 120
o.minFontSize = 100
o.rotate = 180
rdMolDraw2D.PrepareAndDrawMolecule(d, mol)
d.FinishDrawing()
img = Image.open(io.BytesIO(d.GetDrawingText())).convert('RGB')
arr = np.asarray(img)
mask = (arr < 250).any(axis=2)
ys, xs = np.where(mask)
arr = arr[max(0, ys.min() - 8):ys.max() + 8, max(0, xs.min() - 8):xs.max() + 8]
Image.fromarray(arr).save(f'{OUT}/panel_core_compact.png')
print('structure', arr.shape)

# ---------------------------------------------------------------- schematic
INK = '#2B2B2B'
DYE = '#E8891B'
FADE = '#C8C8C8'
CMP_FILL = '#8C8C8C'
CMP_EDGE = '#3A3A3A'


def star(cx, cy, r_out, r_in, n=10, **kw):
    pts = []
    for k in range(2 * n):
        r = r_out if k % 2 == 0 else r_in
        a = np.pi / 2 + k * np.pi / n
        pts.append([cx + r * np.cos(a), cy + r * np.sin(a)])
    return Polygon(pts, closed=True, **kw)


def hexagon(cx, cy, r, **kw):
    pts = [[cx + r * np.cos(a), cy + r * np.sin(a)] for a in np.linspace(0, 2 * np.pi, 7)[:-1]]
    return Polygon(pts, closed=True, **kw)


def bulb(ax, x0, interior, bound=True):
    R, stem_h, leg = 16.0, 34.0, 8.0
    cx = x0 + R
    y_leg_bottom = 0.0
    y_stem_bottom = y_leg_bottom + leg
    y_head_bottom = y_stem_bottom + stem_h
    y_head = y_head_bottom + R
    # legs
    for dx in (-R * 0.52, R * 0.52):
        ax.plot([cx + dx, cx + dx], [y_leg_bottom, y_stem_bottom], color=INK, lw=2.4, solid_capstyle='round', zorder=5)
    # stem sides
    for dx in (-R * 0.52, R * 0.52):
        ax.plot([cx + dx, cx + dx], [y_stem_bottom, y_head_bottom + 1.0], color=INK, lw=2.4, zorder=5)
    # rungs
    for k in (1, 2):
        yy = y_stem_bottom + stem_h * k / 3.0
        ax.plot([cx - R * 0.52, cx + R * 0.52], [yy, yy], color=INK, lw=2.2, zorder=5)
    # head
    ax.add_patch(Circle((cx, y_head), R, fill=True, fc='white', ec=INK, lw=2.6, zorder=4))
    if interior == 'dye':
        ax.add_patch(star(cx, y_head, 11.5, 5.8, fc=DYE, ec=DYE, lw=0.6, zorder=6))
        for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            ax.plot([cx + np.cos(ang) * R * 0.82, cx + np.cos(ang) * R * 1.28],
                    [y_head + np.sin(ang) * R * 0.82, y_head + np.sin(ang) * R * 1.28],
                    color=DYE, lw=1.6, solid_capstyle='round', zorder=3)
    elif interior == 'compound':
        ax.add_patch(hexagon(cx, y_head, 8.8, fc=CMP_FILL, ec=CMP_EDGE, lw=1.4, zorder=6))
    return cx, y_head


fig, ax = plt.subplots(figsize=(44 * MM, 46 * MM))
ax.set_xlim(-4, 110); ax.set_ylim(-3, 84); ax.set_aspect('equal'); ax.axis('off')

bulb(ax, 4.0, 'dye')
# arrow + compound
ax.add_patch(FancyArrow(40.0, 34.0, 19.0, 0.0, width=1.8, head_width=7.0, head_length=6.0,
                        length_includes_head=True, color=INK, zorder=5))
ax.add_patch(hexagon(49.5, 50.0, 9.0, fc=CMP_FILL, ec=CMP_EDGE, lw=1.4, zorder=6))
bulb(ax, 64.0, 'compound')
# displaced dye, faded, outside the right bulb
ax.add_patch(star(102.0, 52.0, 11.0, 5.2, fc=FADE, ec='none', alpha=0.9, zorder=3))

fig.subplots_adjust(0, 0, 1, 1)
fig.savefig(f'{OUT}/panel_schematic.pdf')
fig.savefig(f'{OUT}/panel_schematic.png', dpi=600)
print('schematic written')
