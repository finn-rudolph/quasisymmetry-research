"""Write msolve inputs for the CORE10 (AX)(i) stage-10 core on a parameter line / plane / full space, mod p.
usage: gen.py TAG P MODE CHART [line spec]
MODE: line:h0a,h0b;g0a,g0b;s0a,s0b  (p = a + b t)   | full  | plane:<par>=<val>
CHART: full (core, guard h0 g0 s0) | B (core + Q, guard h0 g0 s0) | AN (core, guard h0 g0 s0 Q)
       | s9 (stage-9 core only, guard h0 g0 s0)
"""
import sys
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M46'); sys.path.insert(0, '/home/d92/Code/mhd')
import m46lib
from qslib import msolve
from flint import fmpz_mpoly_ctx
tag, P, mode, chart = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
drop = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 and sys.argv[5] else []
core = m46lib.load_core('stage9' if chart == 's9' else 'stage10')
keep = None
if chart.startswith('sub:'):
    keep = [int(x) for x in chart[4:].split(',')]

X = m46lib.X; PARS = m46lib.PARS
ctx8 = fmpz_mpoly_ctx.get(X + PARS, 'degrevlex')
def tof(f):
    d = {}
    for e, v in f.items():
        for a, c in v.items():
            d[tuple(e)+tuple(a)] = c
    return ctx8.from_dict(d)
F = [tof(f) for i, f in enumerate(core) if i not in drop and (keep is None or i in keep)]
g8 = ctx8.gens()
h0, g0, s0 = g8[5], g8[6], g8[7]
Qs = '20*h0^3*s0 - 24*h0^2*g0*s0 + 5*h0*g0^2*s0 - 56*h0^2*s0^2 + 14*h0*g0*s0^2 + 8*h0*s0^3 + 8*nr2*h0^2 - 6*nr2*h0*g0 - 48*nr2*h0*s0 + 8*nr2*g0*s0 + 16*nr2*s0^2 - 16*nr2^2 - 4*s1v*h0 - 4*ni2*h0 + 4*h0*s0'
s1v, s2v, nr2, nr3, ni2 = g8[:5]
Q = eval(Qs.replace('^', '**'))
# check Q divides the s2v-coefficient of core[2]
cf = tof(m46lib.load_core('stage10')[2]).derivative(1)
assert cf == 32*h0*g0*s0*Q, 'Q mismatch'
guard = h0*g0*s0
if mode == 'full':
    ctxo = ctx8
    sub = lambda f: f
elif mode.startswith('line:'):
    spec = mode[5:].split(';')
    ab = [tuple(int(x) for x in s.split(',')) for s in spec]
    ctxo = fmpz_mpoly_ctx.get(X + ['t'], 'degrevlex')
    go = ctxo.gens(); t = go[5]
    imgs = list(go[:5]) + [ab[i][0] + ab[i][1]*t for i in range(3)]
    sub = lambda f: f.compose(*imgs, ctx=ctxo)
elif mode.startswith('plane:'):
    par, val = mode[6:].split('=')
    rest = [q for q in PARS if q != par]
    ctxo = fmpz_mpoly_ctx.get(X + rest, 'degrevlex')
    go = ctxo.gens(); m = dict(zip(rest, go[5:]))
    imgs = list(go[:5]) + [m[q] if q in m else ctxo.from_dict({(0,)*7: int(val)}) for q in PARS]
    sub = lambda f: f.compose(*imgs, ctx=ctxo)
polys = [sub(f) for f in F]
gd = sub(guard)
if chart == 'B':
    polys = polys + [sub(Q)]
elif chart == 'Bsub':
    # Q = 0 <=> s1v = (Q + 4 h0 s1v + 4 h0 ni2 - 4 h0 ni2)/(4 h0): substitute, clear (4 h0)^d, strip h0
    A = Q + 4*h0*s1v                      # = 4 h0 s1v-free part ... A/(4h0) is the value of s1v
    assert A.degrees()[0] == 0
    out = []
    for f in F:
        d = f.degrees()[0]
        terms = {}
        for mon, c in f.to_dict().items():
            k = mon[0]; m2 = (0,) + tuple(mon[1:])
            terms.setdefault(k, {})[m2] = c
        acc = ctx8.from_dict({})
        for k, dct in terms.items():
            acc += ctx8.from_dict(dct) * A**k * (4*h0)**(d - k)
        while not acc.is_zero():
            q_, r_ = divmod(acc, h0)
            if not r_.is_zero(): break
            acc = q_
        out.append(acc)
    polys = [sub(f) for f in out]
elif chart == 'AN':
    gd = gd * sub(Q)
guards = [] if gd.is_constant() else [gd]
if gd.is_constant():
    assert int(gd.leading_coefficient()) % P != 0
info = msolve.write_input('%s.ms' % tag, polys, P, guards=guards)
print(tag, 'vars', info.variables, 'npolys', info.n_polys, 'bytes', info.n_bytes if hasattr(info,'n_bytes') else '', 'dropped', info.dropped_variables)
print('lint', msolve.lint_file('%s.ms' % tag).summary())
