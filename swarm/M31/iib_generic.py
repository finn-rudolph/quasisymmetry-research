"""(ii-b), generic chart (g h (16h+g) != 0): from the 11 cofactors f_i(h, g, a2, a3, a4, n) (n = nr3) of
runs/iib_L9_elim.pkl derive polynomial conditions P_j(h, g) on the parameters alone and look at their common zeros."""
import sys, pickle
from flint import fmpq_mpoly_ctx, fmpq, Ordering
d = pickle.load(open('swarm/M31/runs/iib_L9_elim.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
gen = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
h, g, a2, a3, a4, n = [gen[v] for v in ('h0', 'g0', 'a2v', 'a3v', 'a4v', 'nr3')]
def mk(dd):
    return ctx.from_dict({m: fmpq(*[int(t) for t in (c.split('/') + ['1'])[:2]]) for m, c in dd.items()})
fs = []
for st, dd in d['polys']:
    f = mk(dd)
    q, r = divmod(f, n); assert r.is_zero()
    fs.append((st, q))
def coef(f, v, k):
    iv = ix[v]
    return ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f.to_dict().items() if m[iv] == k})
def deg(f, v):
    return f.degrees()[ix[v]]
def prem(f, p, v):
    """pseudo-remainder of f by p (degree 1 in v): lc(p)^d f(v = -rest/lc)"""
    assert deg(p, v) == 1
    lc = coef(p, v, 1); rest = coef(p, v, 0)
    dd = deg(f, v)
    acc = ctx.from_dict({})
    for k in range(dd + 1):
        acc = acc + coef(f, v, k) * (-rest) ** k * lc ** (dd - k)
    return acc
lin = [f for st, f in fs if deg(f, 'a3v') == 0 and deg(f, 'a4v') == 0]
print('conditions in (a2, n) only:', [len(f) for f in lin])
f1, f4 = lin[0], lin[1]
A1 = coef(coef(f1, 'a2v', 0), 'nr3', 0); A4 = coef(coef(f4, 'a2v', 0), 'nr3', 0)
print('f1: a2-coefficient', coef(f1, 'a2v', 1).factor(), ' n-coefficient', coef(f1, 'nr3', 1).factor())
print('f4: a2-coefficient', coef(f4, 'a2v', 1).factor(), ' n-coefficient', coef(f4, 'nr3', 1).factor())
e_a2 = f1 + f4                      # delta * a2 + (A1 + A4)
delta = coef(e_a2, 'a2v', 1)
print('f1 + f4 = delta a2 + B:  delta =', delta.factor(), '; B =', coef(e_a2, 'a2v', 0).factor())
e_n = prem(f1, e_a2, 'a2v')         # in (n) only
print('n-equation: n-coefficient', coef(e_n, 'nr3', 1).factor(), '; constant term', coef(e_n, 'nr3', 0).factor())
# substitute a2, n in the others
def red(f):
    f = prem(f, e_a2, 'a2v')
    f = prem(f, e_n, 'nr3')
    return f
others = [(st, f) for st, f in fs if f is not f1 and f is not f4]
red_o = [(st, red(f)) for st, f in others]
for st, f in red_o:
    print('stage %d: after (a2, n): %d terms, degrees %s' % (st, len(f), {v: dg for v, dg in zip(names, f.degrees()) if dg}))
pickle.dump(dict(names=names, e_a2=str(e_a2), e_n=str(e_n), red=[(st, {m: str(c) for m, c in f.to_dict().items()}) for st, f in red_o]),
            open('swarm/M31/runs/iib_generic.pkl', 'wb'))
