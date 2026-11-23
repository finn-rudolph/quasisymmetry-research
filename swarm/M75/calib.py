# M75: the stage-10 calibration cone in detail: leading B-coefficients of the 17 rows on r = -6, z unknown; prints the
# reduced Groebner basis (mod p) with rational reconstruction: compare A with X41's x_e/h0^3 = (297 - 35 z)/4.
import sys
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import r2lib
from fractions import Fraction
from qslib import msolve, exact
p = int(sys.argv[1]); N = r2lib.NAMES
rows = r2lib.load(10)
names = ['S', 'R2', 'R3', 'A', 'z']
P = []
for lab, f in rows:
    top, g = r2lib.initial(f, (0, 0, 0, 0, 1))
    q = {}
    for m, c in g.items():
        ex = (m[0], m[1], m[2], m[3], m[6]); q[ex] = q.get(ex, 0) + c * Fraction(-6) ** m[5]
    q = {k: v for k, v in q.items() if v != 0}
    if q: P.append(q)
path = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/calib_%d.ms' % p
msolve.write_input(path, P, p, names, keep_unused=True)
a = msolve.run_msolve(path, timeout=60, mode='g2', threads=1).answer
print('calibration r = -6, p = %d: %s' % (p, '[1]' if a.is_unit else '%d basis elements' % len(a.basis)))
import re
for b in a.basis:
    terms = re.findall(r'([+-]?\d+)((?:\*[A-Za-z0-9]+\^\d+)*)', str(b))
    print("    raw:", str(b)[:150]); print("   ", " + ".join('(%s)%s' % (exact.rational_reconstruction(int(c) % p, p), mon.replace('^1', '')) for c, mon in terms)[:200])
