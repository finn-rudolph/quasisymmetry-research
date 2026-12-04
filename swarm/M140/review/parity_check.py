"""M140 referee: on Fix x {omega_G = l_FG = 0} the 'automatic' equations of Z_J (Dk, odd orders of Xi_4 and L,
Re M_j(A,A,A) at odd j, Im at even j) vanish at random points, and the others do not (lane's engine, float)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / 'copy'))
import zsym
rng = np.random.default_rng(11)
y = zsym.random_starts(rng, 40)
Fm, Fa, dg = zsym.residuals(y, 5, full=True)
scale = np.abs(Fm).max(axis=1)
print('random symmetric points: 40; max |automatic| / max |imposed| per point: max %.1e, median %.1e' % (
    (np.abs(Fa).max(axis=1) / scale).max(), np.median(np.abs(Fa).max(axis=1) / scale)))
print('imposed equations: min over points of min |F_i| / max|F|: %.1e' % (np.abs(Fm).min(axis=1) / scale).min())
