"""REVIEW_3: in the frozen normalization T^(i-i0+j0-a-j) L^(j0-a-j) A^a, list monomials of the rows used by the
smooth-conic and stationary-conic arguments that carry a positive T power and no L or A factor."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
from own_lib import raw_table  # noqa: E402
for name in ('C3', 'W11', 'W30', 'W31', 'H30', 'H41', 'H42', 'H40', 'H43', 'H44'):
    tab = raw_table(name)
    j0 = max(a + j for i, a, j, jm, pm, co in tab)
    i0 = min(i for i, a, j, jm, pm, co in tab if a == 0 and j == j0)
    pure = [(i, a, j, pm) for i, a, j, jm, pm, co in tab if i - i0 + j0 - a - j > 0 and j0 - a - j == 0 and a == 0]
    neg = sorted({(i - i0 + j0 - a - j, j0 - a - j, a) for i, a, j, jm, pm, co in tab if i - i0 + j0 - a - j < 0})
    print(name, 'j0', j0, 'i0', i0, 'pure positive-T monomials:', len(pure), pure[:3], '| negative (h, l, a):', neg)
