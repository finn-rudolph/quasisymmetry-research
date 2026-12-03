"""M133 brief helper: M100's pcounts.py on strata it did not test, unchanged otherwise.

New strata (linear forms in the core coordinates (hh, g0, s0)):
  ell1: a_1 = g0/2 - 2 hh + 2 s0 = 0  (boundary of (i)'s elliptic region g0 (g0 - 4 hh + 4 s0) > 0)
  ell2: g0 - 4 hh = 0                 (boundary of (ii)'s elliptic region g0 (g0 - 4 hh) > 0)
  g80:  80 hh + 3 g0 = 0              (Phi(j = 2) of Lemma F_p's determinant D4)
Usage as pcounts.py: strata_extra.py p LTOP stratum [seed] [flags]
Random points of the coordinate space on the stratum (not on the variety): CLAIM-level counts, one engine.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M100')))
import pcounts  # noqa: E402

pcounts.STRATA['ell1'] = [('core', (-4, 1, 4))]
pcounts.STRATA['ell2'] = [('core', (-4, 1, 0))]
pcounts.STRATA['g80'] = [('core', (80, 3, 0))]

if __name__ == '__main__':
    pcounts.main()
