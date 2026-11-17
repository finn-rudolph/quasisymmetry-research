"""(ii-b), generic chart, continued: eliminate a3, a4 -> polynomials P_j(h, g); factor them; write a Singular input for
the ideal they generate in Q[h, g]."""
import sys, pickle
from flint import fmpq_mpoly_ctx, fmpq, Ordering
d = pickle.load(open('swarm/M31/runs/iib_generic.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
gen = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
def mk(dd):
    return ctx.from_dict({m: fmpq(*[int(t) for t in (c.split('/') + ['1'])[:2]]) for m, c in dd.items()})
def coef(f, v, k):
    iv = ix[v]
    return ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f.to_dict().items() if m[iv] == k})
def deg(f, v):
    return f.degrees()[ix[v]]
def prem(f, p, v):
    lc = coef(p, v, 1); rest = coef(p, v, 0)
    dd = deg(f, v)
    acc = ctx.from_dict({})
    for k in range(dd + 1):
        acc = acc + coef(f, v, k) * (-rest) ** k * lc ** (dd - k)
    return acc
def fac_str(f, mx=12):
    c, fa = f.factor()
    return '%s * ' % c + ' * '.join(('(%s)' % q if len(q) <= mx else '<%d terms, deg h %d g %d>' % (len(q), q.degrees()[ix['h0']], q.degrees()[ix['g0']])) + ('^%d' % e if e > 1 else '') for q, e in fa)
red = [(st, mk(dd)) for st, dd in d['red']]
a3only = [f for st, f in red if deg(f, 'a4v') == 0]
a4s = [f for st, f in red if deg(f, 'a4v') == 1]
for f in a3only:
    print('a3-only: %d terms; a3-coefficient: %s' % (len(f), fac_str(coef(f, 'a3v', 1))))
for f in a4s:
    print('with a4: %d terms; a4-coefficient: %s; a3-coefficient: %s' % (len(f), fac_str(coef(f, 'a4v', 1)), fac_str(coef(f, 'a3v', 1))))
piv = min(a3only, key=len)
P = []
for f in a3only:
    if f is piv:
        continue
    r = prem(f, piv, 'a3v')
    if not r.is_zero():
        P.append(r)
b = [prem(f, piv, 'a3v') for f in a4s]
pb = min(b, key=len)
for f in b:
    if f is pb:
        continue
    r = prem(f, pb, 'a4v')
    if not r.is_zero():
        P.append(r)
print('%d polynomials in (h, g):' % len(P))
fl = []
for r in P:
    c, fa = r.factor()
    print('  %d terms, deg h %d, deg g %d: %s' % (len(r), deg(r, 'h0'), deg(r, 'g0'), fac_str(r)))
    fl.append([(str(q), e) for q, e in fa])
pickle.dump(dict(P=[str(r) for r in P], fac=fl), open('swarm/M31/runs/iib_generic2.pkl', 'wb'))
