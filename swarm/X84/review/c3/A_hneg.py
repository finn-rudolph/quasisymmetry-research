"""List the h = -1 (negative T power) monomials of every row in the lane's frozen table, both engines."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from stationary_chart import table
ROWS = ['C3','W11','H30','H31','H32','H33','W30','W31','H40','H41','H42','H43','H44']
for eng in ('review', 'lane'):
    for k in ROWS:
        neg = [(h, l, a, fac, str(co)) for h, l, a, fac, co in table(eng, k) if h < 0]
        print(eng, k, len(neg), neg[:6], flush=True)
print('complete')
