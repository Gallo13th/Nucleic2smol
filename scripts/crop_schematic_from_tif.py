#!/usr/bin/env python3
"""Panel c of Figure 4: the displacement schematic, cropped from the experimental composite.

Source: Clivia-Competition(1).tif (the experimental side's composite of imaging, the
schematic, the compound structures and the dose-response curves). Only the drawn
schematic is used here; the structures appear as the inset in panel d.
"""
from pathlib import Path
import numpy as np
from PIL import Image

SRC = Path('/Users/letiangao/Library/Containers/com.tencent.xinWeChat/Data/Documents/'
           'xwechat_files/wxid_7ml36s3wvqsr22_c5d9/msg/file/2026-11/Clivia-Competition(1).tif')
OUT = Path('case_study/clivia_8hze/figures/panels/panel_schematic.png')

im = Image.open(SRC).convert('RGB')
W, H = im.size
# fractions measured on the composite: the schematic block sits at the left, between
# the imaging row and the dose-response curves
box = (int(W * 0.000), int(W * 0.0) + int(H * 0.393), int(W * 0.278), int(H * 0.582))
crop = np.asarray(im.crop(box))

# trim uniform white margins
mask = (crop < 245).any(axis=2)
ys, xs = np.where(mask)
pad = 6
crop = crop[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad]
Image.fromarray(crop).save(OUT)
print('panel_schematic.png', crop.shape)
