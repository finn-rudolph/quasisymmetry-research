"""M40 t10: the reduced statement (R_A) in KERNEL FORM, without determinants and without solving for the points:
    invariant stage-9 equations (unreduced, in all even kernel coordinates)
  + linearised odd system  C(e) w + c_P(e) vP + c_u(e) vu = 0   with the PRESCRIBED velocity (vP, vu)
  + chart (s = 0: zz q = 1 and (vP, vu) = (1, -1);  s != 0: (vP, vu) = (q + 4hs, -q + (g - 4h)s))
is the unit ideal  <=>  (R_A) on the slice / line (off nothing: no guards are used).
usage: t10_kerform.py p h g s [dh dg ds]     (with a direction: tt symbolic along (dh, dg, ds))
env TMO (default 600), PAIRS (default 2000)
"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model, modp
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
p = int(sys.argv[1]); h, g, s = [Fraction(a) for a in sys.argv[2:5]]
line = [Fraction(a) for a in sys.argv[5:8]] if len(sys.argv) >= 8 else None
M = Model(p, 9, verbose=False)
params = {'tt': tuple(line)} if line else {}
B = M.build(h, g, s, params=params, verbose=False)
assert M.validate(B, verbose=False)
names = B['names']                       # even kernel coordinates (+ tt)
onames = M.onames                         # odd kernel coordinates (unknown kernel vector w)
big = ['zz'] + onames + names
ctx2 = nmod_mpoly_ctx.get(tuple(big), p, Ordering.degrevlex)
off_e = 1 + len(onames)
g2 = dict(zip(big, ctx2.gens()))


def lift(f, extra=None):
    """polynomial in the even ring -> big ring, optionally multiplied by the variable `extra`"""
    d = {}
    for mon, c in f.to_dict().items():
        m = [0] * len(big)
        m[off_e:off_e + len(names)] = mon
        if extra is not None:
            m[big.index(extra)] += 1
        d[tuple(m)] = int(c)
    return ctx2.from_dict(d)


sym_s = line is not None and line[2] != 0
q = 2 * B['extras']['u2_200']
# h, g, s as polynomials in the big ring
def par(val, d):
    f = ctx2.from_dict({(0,) * len(big): modp(val, p)}) if modp(val, p) else ctx2.from_dict({})
    if line and d:
        f = f + g2['tt'] * modp(d, p)
    return f
H, G_, S_ = par(h, line[0] if line else 0), par(g, line[1] if line else 0), par(s, line[2] if line else 0)
Q = lift(q)
s_zero = (modp(s, p) == 0) and not sym_s
if s_zero:
    vP, vu = ctx2.from_dict({(0,) * len(big): 1}), ctx2.from_dict({(0,) * len(big): p - 1})
else:
    vP, vu = Q + 4 * H * S_, -Q + (G_ - 4 * H) * S_
polys = [lift(f) for st, mon, f in B['inv']]
for st, mon, d in B['odd']:
    f = ctx2.from_dict({})
    for n, c in d.items():
        if n == 'Pp':
            f = f + lift(c) * vP
        elif n == 'q11':
            f = f + lift(c) * vu
        else:
            f = f + lift(c, extra=n)
    polys.append(f)
if s_zero:
    polys.append(g2['zz'] * Q - 1)
vs = [v for v in big if s_zero or v != 'zz']
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
tag = ('t10_%s_%s_%s_%s_p%d' % (h, g, s, 'line' + '_'.join(str(x) for x in line) if line else 'slice', p)).replace('/', 'o').replace('-', 'm')
info = msolve.write_input(os.path.join(RUNS, tag + '.ms'), polys, p, variables=vs)
print('kernel form: %d polys, %d variables, max degree %d, max terms %d; file %s' % (info.n_polys, len(info.variables), max(f.total_degree() for f in polys), max(len(f) for f in polys), os.path.basename(info.path)), flush=True)
run = msolve.run_msolve(info.path, timeout=int(os.environ.get('TMO', '600')), mode='g2', threads=4, max_pairs=int(os.environ.get('PAIRS', '2000')))
a = run.answer
print('msolve: %s%s; %.1fs, peak %s kB' % (a.status, '' if a.ok else ' (' + a.reason + ')', run.seconds, run.max_rss_kb), flush=True)
if a.ok and not a.is_unit:
    print('basis size', len(a.basis))
try:
    os.remove(info.path + '.out')
except OSError:
    pass
