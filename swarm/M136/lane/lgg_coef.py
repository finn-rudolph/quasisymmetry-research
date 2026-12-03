"""M136: in the Lam chart (lFF -> Lam - omF^2 - gam^2 lGG), the coefficient of lGG in the low equations, factored,
on the top (stratum 1) and on strata 2, 3 (KC1 = 0; KC1 = KC2 = 0 substituted)."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
gam, bet = G[0], G[1]
ls = list(G); ls[ix['lFF']] = G[ix['lFF']] - G[ix['omF']] ** 2 - gam ** 2 * G[ix['lGG']]
N = {k: ctx.from_dict(f).compose(*ls, ctx=ctx) for k, f in dd['N'].items()}
W = {k: ctx.from_dict(f).compose(*ls, ctx=ctx) for k, f in dd['W'].items()}
KC = [ctx.from_dict(f).compose(*ls, ctx=ctx) for f in dd['KC']]
jl = ix['lGG']


def show(nm, f):
    if f.degrees()[jl] != 1:
        print('  %s: degree %d in lGG' % (nm, f.degrees()[jl])); return
    A = f.derivative(jl)
    c, fs = A.factor()
    print('  %s: lGG coefficient (%d terms) = %s * %s' % (nm, len(A), c, ' * '.join(
        '(%s)^%d' % (str(g) if len(g) <= 14 else '[%d terms deg %d]' % (len(g), g.total_degree()), e) for g, e in fs)))


print('== top (stratum 1), Lam chart')
for k in sorted(N):
    show('N%d' % k, N[k])
for k in sorted(W):
    show('W%d' % k, W[k])
print('KC4 in Lam chart:', KC[3] if len(KC[3]) < 40 else len(KC[3]), ' degree in lGG', KC[3].degrees()[jl])
for i, var in enumerate(('hF', 'rho')):
    kc = KC[i]
    coef = kc.derivative(ix[var])
    num = -(kc - coef * G[ix[var]])
    assert len(coef) == 1
    sub = list(G); sub[ix[var]] = num * pow(int(coef.coeffs()[0]), -1, p)
    assert coef.degrees() == [0] * len(names)
    N = {k: f.compose(*sub, ctx=ctx) for k, f in N.items()}
    KC = [f.compose(*sub, ctx=ctx) for f in KC]
    print('== stratum %d (KC1..KC%d = 0), Lam chart' % (i + 2, i + 1))
    for k in sorted(N):
        show('N%d' % k, N[k])
