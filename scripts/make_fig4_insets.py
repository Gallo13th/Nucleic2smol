#!/usr/bin/env python3
"""Compact Al-1 structure for the inset of Figure 4 panel d.

The schematic in panel c is cropped from the experimental composite by
`scripts/crop_schematic_from_tif.py` rather than drawn here.
"""
import io
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrow, Polygon
from PIL import Image

OUT = 'case_study/clivia_8hze/figures/panels'
MM = 1 / 25.4

# ---------------------------------------------------------------- structure
from rdkit import Chem
from rdkit.Chem.Draw import rdMolDraw2D

mol = Chem.MolFromSmiles('c1ccc(cc1)-c1cc(-c2ccccc2)c2ccccc2n1')
mol = Chem.RemoveHs(mol)
W, H = 40, 34
d = rdMolDraw2D.MolDraw2DCairo(int(W * 28), int(H * 28))
o = d.drawOptions()
o.bondLineWidth = 19
o.fixedBondLength = 70
o.padding = 0.02
o.addStereoAnnotation = False
o.useBWAtomPalette()
o.multipleBondOffset = 0.25   # wider gap between the two lines of an aromatic double bond
o.maxFontSize = 126
o.minFontSize = 106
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
