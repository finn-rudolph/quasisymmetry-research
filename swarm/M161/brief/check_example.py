"""Sanity check of chartnum/helix_beta at M149's level-4 example helix (M149 result.md Sec. 4, first example)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import helix_beta as HB
par = np.array([1.58683535, -0.88757827, -0.26515677, 1.51900676, -4.40231981, -0.15461735, -0.06914567])
from scipy.optimize import least_squares
r = HB.analyse(par, need_beta=True)
HB.report("M149 example (8 digits)", par, r)
s = least_squares(HB.res, par, args=("degen",), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
r = HB.analyse(s.x, need_beta=True)
HB.report("refined", s.x, r)
