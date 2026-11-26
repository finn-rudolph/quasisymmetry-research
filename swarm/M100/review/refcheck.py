"""Referee of M100: the dual-number Jacobian of pcounts.py against the exact polynomial engine (pcross, unpatched),
in a case the lane did not check: stage L with ONE parameter symbolic (the others numeric at the point), so that the
unknown columns at every level <= L-1 and that parameter's column are compared entry by entry.

usage: refcheck.py p L seed par [--s0zero] [--n2zero]      par in h0, g0, s0, p0, l0
Exit 3 on a mismatch.  Exact mod p.
"""
import os
import random
import sys
import time
from fractions import Fraction

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M100'))
import pcounts as pc  # noqa: E402
from qslib.engines import pcross  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = {a for a in sys.argv[1:] if a.startswith('--')}
pc.P = int(args[0])
L, seed, sp = int(args[1]), int(args[2]), args[3]
s0zero = '--s0zero' in flags or '--n2zero' in flags
n2zero = '--n2zero' in flags
forms = pc.STRATA['s0'] if s0zero else []
t0 = time.time()
names, J, labels, pv, tang = pc.build(L, False, s0zero, n2zero, random.Random(seed), forms)
print('dual build: p = %d, L = %d, seed %d, params (h0,g0,s0,p0,l0) = %s, %d rows x %d cols, %.1fs'
      % (pc.P, L, seed, pv, J.shape[0], J.shape[1], time.time() - t0), flush=True)
t1 = time.time()
par = {k: Fraction(pc.POINT[k]) for k in pc.PARS}
par[sp] = 'sym'
SB, LS, info = pcross.crossing(L, par, p=pc.P, s0zero=s0zero, n2zero=n2zero)
conds = pcross.conditions(SB, LS, L)
enames = list(SB.names)
assert enames == [sp] + names[len(pc.PARS):], 'engine names differ'
print('exact build (%s symbolic): %d rows, %.1fs' % (sp, len(conds), time.time() - t1), flush=True)
lab2 = [(n + r + 1, n, nm, r) for n, nm, r, f in conds]
assert lab2 == labels, 'row labels differ'
vals = [pc.POINT[nm] for nm in enames]
col = {nm: j for j, nm in enumerate(names)}
bad = 0
nz = 0
for i, (n, nm, r, f) in enumerate(conds):
    v = int(f(*vals)) % pc.P
    if v != pc.VALS[i] % pc.P:
        bad += 1
    for nmv in enames:
        d = f.derivative(nmv)
        x = 0 if d.is_zero() else int(d(*vals)) % pc.P
        nz += x != 0
        if x != J[i, col[nmv]] % pc.P:
            bad += 1
print('compared values and %d columns (%s and the unknowns) of %d rows: %d non-zero entries; %s (%.1fs total)'
      % (len(enames), sp, len(conds), nz, 'OK' if bad == 0 else '%d MISMATCHES' % bad, time.time() - t0))
sys.exit(3 if bad else 0)
