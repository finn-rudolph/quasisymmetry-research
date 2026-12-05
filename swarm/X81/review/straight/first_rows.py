"""Print the raw j=1 compatibility residuals of X81's axis_strain.straight (rational) per chart."""
import sys
sys.path.insert(0, 'swarm/X81')
from axis_strain import straight
for chart in ('u', 'w'):
    names, rows = straight(2, 0, chart)
    print('chart', chart, 'variables', names)
    for j, r, b, co in rows:
        if j == 1:
            print('  j', j, 'row', r, 'ypow', b, ':', co)
