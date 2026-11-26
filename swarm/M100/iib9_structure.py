"""M100: why the plain count fails for (AX_p)(ii-b) at stage 9 (one pressure slice, mod 65521).

Generates the (ii-b) stage-9 system with qslib's exporter (linear elimination as in M35), solves base and targets with
msolve, and prints the linear parts in (nr3, ni3) of the reduced conditions at s1 = 0 (which unknowns their
coefficients involve).  The plain count says S - R = 2 (solutions over every slice); the ideal is the linear Killing
ideal (s1, nr3, ni3).
usage: iib9_structure.py [outdir]     (default swarm/M100/scratch)
"""
import os
import sys

from qslib.engines.axis import axis_system, write_axis_inputs
from qslib.msolve import run_msolve

out = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M100/scratch'
par = dict(h0='3/7', g0='-11/5', p0='2/9', l0='5/13')
s = axis_system(L=9, par=par, vac=False, mode='iib')
names = list(s.names)
used = sorted({names[i] for f in s.polys for i, d in enumerate(f.degrees()) if d}, key=names.index)
print('(ii-b) stage 9, pressure, slice (h0, g0, p0, l0) = (3/7, -11/5, 2/9, 5/13), p = 65521: %d raw conditions, '
      '%d after eliminating %s; variables %s' % (s.n_raw, len(s.polys), ' '.join(n for n, _, _ in s.eliminated), used))
files = write_axis_inputs(s, out, 'iib9')
ok = True
for label, info in files.items():
    r = run_msolve(info.path, timeout=600)
    print('  msolve %-5s sha256 %s: %s' % (label, info.sha256[:16], r.summary()))
    if label == 'base':
        txt = open(info.path + '.out').read()
        print('  base basis:', ' '.join(txt[txt.index('['):].split()))
    ok &= r.answer.ok
ctx = s.polys[0].context()
gens = ctx.gens()
idx = {n: i for i, n in enumerate(names)}
zero = ctx.from_dict({})


def sub(f, var, val):
    img = list(gens)
    img[idx[var]] = val
    return f.compose(*img, ctx=ctx)


print('linear parts at s1 = 0 (f = A nr3 + B ni3 + O(n3^2); the constant part is zero for every row):')
for k, f in enumerate(s.polys):
    f0 = sub(f, 's1', zero)
    if f0.is_zero():
        print('  row %d: = c * s1' % k)
        continue
    A = sub(sub(f0.derivative(idx['nr3']), 'nr3', zero), 'ni3', zero)
    B = sub(sub(f0.derivative(idx['ni3']), 'nr3', zero), 'ni3', zero)
    c0 = sub(sub(f0, 'nr3', zero), 'ni3', zero)
    vs = sorted({names[i] for g in (A, B) if not g.is_zero() for i, d in enumerate(g.degrees()) if d}, key=names.index)
    allv = sorted({names[i] for i, d in enumerate(f0.degrees()) if d}, key=names.index)
    print('  row %d: constant part zero %s; A, B have %d, %d terms in %s; the row involves %s'
          % (k, c0.is_zero(), len(A), len(B), vs or 'numbers only', allv))
sys.exit(0 if ok else 3)
