# Last updated 2026-11-23 08:04 by the prior-art checker of M78 (Claude Opus 5.5)
"""M78 prior-art test 2 (companion of certificate.py): the stage-11 face system at a random (r, z) mod p with msolve
(unit or not, time); `msolve -v 2` on the written input shows the F4 pair degrees. usage: face_unit.py p seed"""
import sys, random
from fractions import Fraction
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import r2lib
from qslib import msolve
p, seed = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(seed); r0, z0 = rnd.randrange(1, p), rnd.randrange(1, p)
rows = r2lib.load(11)
P = []
for lab, f in rows:
    d = {}
    for m, c in f.items():
        c = c * Fraction(r0) ** m[5] * Fraction(z0) ** m[6]
        d[m[:5]] = d.get(m[:5], 0) + c
    d = {k: v for k, v in d.items() if v}
    if d: P.append(d)
path = 'swarm/M78/scratch/face_p%d_s%d.ms' % (p, seed)
msolve.write_input(path, P, p, ['S', 'R2', 'R3', 'A', 'B'])
run = msolve.run_msolve(path, timeout=150, mode='g2', threads=2)
a = run.answer
print('(r,z)=(%d,%d) mod %d: %s, %.1fs, maxrss %s kB' % (r0, z0, p, 'UNIT' if (a.ok and a.is_unit) else ('NO ANSWER ' + str(a.reason) if not a.ok else 'not unit, %d elements' % len(a.basis)), run.seconds, run.max_rss_kb))
