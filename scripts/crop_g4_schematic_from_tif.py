#!/usr/bin/env python3
"""KRAS G-quadruplex schematic for Figure 5 panel g, cropped from the experimental composite.

Source: 修正.tif (the experimental side's composite; the left third holds the G4 cartoon with
the 3' and 5' ends marked).
"""
from pathlib import Path
import numpy as np
from PIL import Image

SRC = Path('/Users/letiangao/Library/Containers/com.tencent.xinWeChat/Data/Documents/'
           'xwechat_files/wxid_7ml36s3wvqsr22_c5d9/msg/file/2026-11/修正.tif')
OUT = Path('docs/clivia_8hze/figures/panels/kras_g4_schematic.png')

im = Image.open(SRC).convert('RGB')
W, H = im.size
box = (int(W * 0.075), int(H * 0.222), int(W * 0.350), int(H * 0.338))
crop = np.asarray(im.crop(box))
mask = (crop < 240).any(axis=2)
ys, xs = np.where(mask)
pad = 8
crop = crop[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad]
img = Image.fromarray(crop)
from PIL import ImageEnhance
img = ImageEnhance.Contrast(img).enhance(1.35)     # the source is a CMYK scan of line art
img = ImageEnhance.Sharpness(img).enhance(1.2)
img.save(OUT)
print('kras_g4_schematic.png', crop.shape)
