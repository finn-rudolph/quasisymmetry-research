"""fork C: the h = -1 (Laurent in T) terms of the lane's frozen table on the referee rows, row by row."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from stationary_chart import table
for name in ['C3', 'W11', 'W30', 'W31', 'H30', 'H31', 'H32', 'H33', 'H40', 'H41', 'H42', 'H43', 'H44']:
    neg = [(h, l, a, fac, str(co)) for h, l, a, fac, co in table('review', name) if h < 0]
    print(name, len(neg), neg, flush=True)
print('complete')
