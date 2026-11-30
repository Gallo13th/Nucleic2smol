#!/usr/bin/env python3
"""KRAS G-quadruplex schematic for Figure 5 panel g.

The experimental side supplied `修正.tif`: a 300 dpi CMYK composite (Japan Color 2001 Coated)
holding the G4 cartoon at ~58 mm width. Panel g shows it at ~23 mm, so a plain crop made the
strokes hair-thin. The pipeline therefore:
  1. converts through the embedded ICC profile (instead of PIL's equation-based CMYK->RGB),
  2. stretches the tone range so the line art is pure black on pure white,
  3. upscales, dilates the strokes by 7 px at the upscaled scale and resamples to a print-ready
     raster, so the lines keep a visible weight at the final size.
"""
import io
from pathlib import Path

import numpy as np
from PIL import Image, ImageCms, ImageFilter, ImageOps

SRC = Path('/Users/letiangao/Library/Containers/com.tencent.xinWeChat/Data/Documents/'
           'xwechat_files/wxid_7ml36s3wvqsr22_c5d9/msg/file/2026-11/修正.tif')
OUT = Path('docs/clivia_8hze/figures/panels/kras_g4_schematic.png')
TARGET_PX = 1100          # ~1200 dpi at the 23 mm print width

im = Image.open(SRC)
icc = im.info.get('icc_profile')
if icc:
    src_profile = ImageCms.ImageCmsProfile(io.BytesIO(icc))
    rgb = ImageCms.profileToProfile(im, src_profile, ImageCms.createProfile('sRGB'), outputMode='RGB')
else:
    rgb = im.convert('RGB')
print('source', im.mode, im.size, '| ICC', ImageCms.getProfileDescription(src_profile).strip() if icc else 'none')

gray = rgb.convert('L')
W, H = gray.size
box = (int(W * 0.072), int(H * 0.219), int(W * 0.353), int(H * 0.341))
crop = gray.crop(box)

# tone: the artwork is line art on white, so anchor the extremes and keep the light grey planes
arr = np.asarray(crop).astype(np.float32)
lo, hi = np.percentile(arr, 0.2), np.percentile(arr, 99.6)
arr = np.clip((arr - lo) / max(hi - lo, 1) * 255.0, 0, 255)
crop = Image.fromarray(arr.astype(np.uint8))

# trim the white margin
mask = np.asarray(crop) < 245
ys, xs = np.where(mask)
pad = 10
crop = crop.crop((max(0, xs.min() - pad), max(0, ys.min() - pad),
                  min(crop.width, xs.max() + pad), min(crop.height, ys.max() + pad)))

# thicken the strokes: 3x upscale, dilate 3 px, resample to the print raster
big = crop.resize((crop.width * 3, crop.height * 3), Image.LANCZOS)
big = big.filter(ImageFilter.MinFilter(7))
scale = TARGET_PX / big.width
big = big.resize((TARGET_PX, int(round(big.height * scale))), Image.LANCZOS)
big = ImageOps.autocontrast(big, cutoff=0.2)
big = big.convert('RGB')   # RGB so imshow does not apply a colormap
big.save(OUT)
print('kras_g4_schematic.png', big.size, '| aspect', round(big.width / big.height, 3))
