"""M136: the W rows and N's on the Killing strata (top rung, mod p). Rows r_k = (R_FFF,k, R_FGG,k, R_0,k) at Fix
(times bet powers). Prints: the 2x2 pivot minor of rows 0,1 factored; on KC1 = 0 (hF = 4 bet gam - gam^2): the row
polynomials and the N's factored."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']; nv = len(names)
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
gam, bet, rho, hF, hFF, omF, lFF, lGG = G
KC = [ctx.from_dict(f) for f in dd['KC']]
rows = {k: [ctx.from_dict(x) for x in r] for k, r in dd['rows'].items()}
N = {k: ctx.from_dict(f) for k, f in dd['N'].items()}


def fac(f, maxshow=6):
    if f.is_zero():
        return '0'
    c, fs = f.factor()
    return ' * '.join('(%s)^%d' % (str(g) if len(g) < 12 else '[%d terms, deg %d]' % (len(g), g.total_degree()), e) for g, e in fs[:maxshow]) + (' ...' if len(fs) > maxshow else '')


for k in range(3):
    print('row %d: terms %s' % (k, [len(x) for x in rows[k]]))
    for j, x in enumerate(rows[k]):
        print('   entry %d: %s' % (j, fac(x)))
d2 = rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
print('pivot 2x2 minor (rows 0,1; cols mFFF, mFGG):', fac(d2))
# restriction to KC1 = 0
sub = list(G); sub[ix['hF']] = 4 * bet * gam - gam ** 2
R = lambda f: f.compose(*sub, ctx=ctx)
print('\n== on KC1 = 0 (hF = 4 bet gam - gam^2)')
for k in range(4):
    print('row %d: %s' % (k, [fac(R(x)) for x in rows[k]]))
print('KC2..KC4 on KC1=0:', [fac(R(f)) for f in KC[1:]])
for k in sorted(N):
    print('N_%d on KC1=0: %s' % (k, fac(R(N[k]))))
