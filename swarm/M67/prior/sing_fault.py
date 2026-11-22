"""M67: fault injection for sing_check.py.  At the p = 31 tripB hit (13, 28, 6): the unmodified check, then the same
check with +1 added to the constant term of core[8] (before specialisation), then with core[9] replaced by core[9] + 1.
Expected: the unmodified run gives pair 1, tripB 1; the faults change the pair / tripB answers (to 0: unit ideal).
usage: swarm/sw run M67 swarm/M67/prior/sing_fault.py WORKDIR"""
import sys, os
from fractions import Fraction
work = sys.argv[1]
os.makedirs(work, exist_ok=True)
log = os.path.join(work, 'fake_log.txt')
open(log, 'w').write('LIST tripB (13, 28, 6) {}\n')
sys.argv = ['sing_check.py', '31', log, '0', '0', '1']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sing_check as S          # runs the unmodified check on the listed point
pt = (13, 28, 6)
for j in (8, 9):
    keep = list(S.POLY[j])
    S.POLY[j] = keep + [((0, 0, 0, 0, 0), (0, 0, 0), Fraction(1))]
    print('fault: core[%d] + 1 ->' % j, S.check(pt))
    S.POLY[j] = keep
print('restored ->', S.check(pt))
