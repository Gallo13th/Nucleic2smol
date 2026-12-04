"""Heavy-atom-count model keyed by the cavity volume of the conditioning pocket.

The two tables shipped next to this file were compiled from PDB ligand--protein and
ligand--RNA complexes: the pocket cavity volume (convex-hull volume of the pocket
atom coordinates) was binned into 50 bins, and for every bin the mean and standard
deviation of the ligand heavy-atom count are stored. Generation draws the heavy-atom
count from the Gaussian of the bin that contains the pocket volume and clamps the
draw to mu +/- 1.5 sigma, matching the Methods description.

Public API
----------
load_cavity_table(kind)              -> pandas.DataFrame
pocket_cavity_volume(pocket_pos)     -> float or None  (A^3, convex-hull volume)
sample_heavy_atom_count(volume, kind='protein', rng=None) -> int
sample_heavy_atom_count_for_pocket(pocket_pos, kind='protein') -> int
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

_TABLE_FILES = {
    "rna": Path(__file__).with_name("cavity_volume_to_natom_prob_table_rna.csv"),
    "protein": Path(__file__).with_name("cavity_volume_to_natom_prob_table_protein.csv"),
}
_CACHE: dict[str, pd.DataFrame] = {}


def _normalise_kind(kind: Optional[str]) -> str:
    """Map free-form modality labels onto the two shipped tables."""
    if kind is None:
        return "protein"
    s = str(kind).strip().lower()
    if s.startswith(("rna", "nucle", "nt", "dna", "hybrid")):
        return "rna"
    return "protein"


def load_cavity_table(kind: str = "protein") -> pd.DataFrame:
    """Load (and cache) the cavity-volume -> heavy-atom-count table of one modality."""
    kind = _normalise_kind(kind)
    if kind not in _CACHE:
        df = pd.read_csv(_TABLE_FILES[kind])
        df = df.sort_values("volume_low").reset_index(drop=True)
        _CACHE[kind] = df
    return _CACHE[kind]


def pocket_cavity_volume(pocket_pos) -> Optional[float]:
    """Convex-hull volume (A^3) of the pocket atom coordinates.

    This is the estimator already used for point clouds in ``dataloader/featurizer.py``
    (``estimate_pointcloud_volume_fast``), reproduced here without importing the
    featurizer so that the size model can be used on its own.
    """
    coords = np.asarray(pocket_pos, dtype=np.float64)
    if coords.ndim != 2 or coords.shape[1] != 3 or len(coords) < 4:
        return None
    try:
        from scipy.spatial import ConvexHull

        return float(ConvexHull(coords, qhull_options="QJ").volume)
    except Exception:
        return None


def sample_heavy_atom_count(
    volume: Optional[float],
    kind: str = "protein",
    rng: Optional[np.random.Generator] = None,
) -> int:
    """Draw a heavy-atom count from the cavity-volume table.

    The bin containing ``volume`` supplies ``(mu, sigma)``; the draw is a Gaussian
    clamped to ``mu +/- 1.5 sigma`` and to at least one atom. Volumes outside the
    tabulated range use the nearest bin.
    """
    table = load_cavity_table(kind)
    rng = rng if rng is not None else np.random.default_rng()

    if volume is None or not np.isfinite(volume):
        row = table.iloc[len(table) // 2]
    else:
        hit = table[(table["volume_low"] < volume) & (table["volume_high"] >= volume)]
        if len(hit):
            row = hit.iloc[0]
        else:
            row = table.iloc[0] if volume < table["volume_low"].iloc[0] else table.iloc[-1]

    mu = float(row["n_atoms_mu"])
    sigma = float(row["n_atoms_sigma"])
    if not np.isfinite(sigma) or sigma <= 0:
        return max(1, int(round(mu)))

    draw = rng.normal(mu, sigma)
    draw = min(max(draw, mu - 1.5 * sigma), mu + 1.5 * sigma)
    return max(1, int(round(draw)))


def sample_heavy_atom_count_for_pocket(
    pocket_pos,
    kind: str = "protein",
    rng: Optional[np.random.Generator] = None,
) -> int:
    """Convenience wrapper: pocket coordinates -> cavity volume -> heavy-atom count."""
    return sample_heavy_atom_count(pocket_cavity_volume(pocket_pos), kind=kind, rng=rng)


def modality_from_pocket_pdb(pdb_path: str) -> str:
    """Guess the table to use from the residue names of a pocket PDB file."""
    nucleotides = {
        "A", "C", "G", "U", "T", "DA", "DC", "DG", "DT", "DU",
        "RA", "RC", "RG", "RU", "ADE", "CYT", "GUA", "URI", "THY",
    }
    try:
        with open(pdb_path, "r", errors="ignore") as fh:
            for line in fh:
                if line.startswith(("ATOM", "HETATM")):
                    resname = line[17:20].strip().upper()
                    if resname in nucleotides:
                        return "rna"
                    if resname not in ("HOH", "WAT", "H2O", "DOD"):
                        # the first polymer residue decides
                        return "protein"
    except OSError:
        pass
    return "protein"
