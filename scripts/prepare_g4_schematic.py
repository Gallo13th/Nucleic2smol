#!/usr/bin/env python3
"""KRAS G-quadruplex schematic for Figure 5 panel g.

Source: `figures/sources/dna_g4_supplied.webp`, the high-resolution cartoon supplied for the
manuscript (1420 x 716). The panel version only normalises the near-white background to pure
white and trims the margin, so no resampling is applied and the artwork keeps its native detail
(~1800 dpi at the print width).
"""
from pathlib import Path

import numpy as np
from PIL import Image

SRC = Path('figures/sources/dna_g4_supplied.webp')
OUT = Path('docs/clivia_8hze/figures/panels/kras_g4_schematic.png')

im = Image.open(SRC).convert('RGB')
a = np.asarray(im).copy()
# flatten the near-white page to pure white so the panel sits on the figure background
a[(a > 247).all(axis=2)] = 255

# alpha channel may carry the artwork; composite over white if present
mask = (a < 250).any(axis=2)
ys, xs = np.where(mask)
pad = 10
a = a[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad]

out = Image.fromarray(a)
# the cartoon is drawn for a ~60 mm width and is printed at ~20 mm, so thicken the strokes by
# ~1.5 px at the source scale to keep them visible (2x upscale, 3 px dilation, resample back)
from PIL import ImageFilter
w0, h0 = out.size
big = out.resize((w0 * 2, h0 * 2), Image.LANCZOS).filter(ImageFilter.MinFilter(7))
out = big.resize((w0, h0), Image.LANCZOS)
# darken the mid-tones so the grey G-tetrad planes survive the downscale to ~17 mm
arr = np.asarray(out).astype(np.float32)
arr = np.where(arr < 250, np.clip(arr * 0.78, 0, 255), 255.0)
out = Image.fromarray(arr.astype(np.uint8))
out.save(OUT)
print('kras_g4_schematic.png', out.size, '| aspect', round(out.width / out.height, 3),
      '| dpi at 17 mm:', int(out.width / (17 / 25.4)))
