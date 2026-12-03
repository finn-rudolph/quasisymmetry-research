"""M136: why the W_n (pivot rows 0, 1) lose information on KC1 = 0 (top rung, mod p; build_l5.py --top --dump).
(1) the 2x2 pivot minor of rows 0, 1 (columns mFFF, mFGG) factors as KC1 * gam^3 * bet^16;
(2) on KC1 = 0 (hF = 4 bet gam - gam^2) the coefficient parts of rows 0 and 1 are proportional, so
    W_n = det(rows 0, 1, n) = E1 * mu_n there, with E1 the pure (m-free) combination of rows 0, 1 and mu_n the 2x2
    coefficient minor of rows 0, n. Hence {KC1 = 0, E1 = 0} (codimension 2) lies in V(W_2, W_3, ...).
Checks (2) as a polynomial identity and prints the factors of mu_2."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
gam, bet = G[0], G[1]
KC = [ctx.from_dict(f) for f in dd['KC']]
rows = {k: [ctx.from_dict(x) for x in r] for k, r in dd['rows'].items()}
Wd = {k: ctx.from_dict(f) for k, f in dd['W'].items()}
d2 = rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
c, fs = d2.factor()
print('(1) pivot minor =', c, '*', ' * '.join('(%s)^%d' % (g, e) for g, e in fs))
sub = list(G); sub[ix['hF']] = 4 * bet * gam - gam ** 2
R = lambda f: f.compose(*sub, ctx=ctx)
r = {k: [R(x) for x in v] for k, v in rows.items()}
# proportionality factor lam with r1coef = lam * r0coef: lam = r1[0] / r0[0]
q, rem = divmod(r[1][0], r[0][0])
assert rem.is_zero() and (r[1][1] - q * r[0][1]).is_zero()
print('(2) on KC1 = 0: row1 coefficient part = (%s) * row0 coefficient part' % q)
E1 = r[1][2] - q * r[0][2]
for k in sorted(Wd):
    if k < 2:
        continue
    det = (r[0][0] * (r[1][1] * r[k][2] - r[1][2] * r[k][1]) - r[0][1] * (r[1][0] * r[k][2] - r[1][2] * r[k][0])
           + r[0][2] * (r[1][0] * r[k][1] - r[1][1] * r[k][0]))
    mu = r[0][0] * r[k][1] - r[0][1] * r[k][0]
    ok = (det + E1 * mu).is_zero() or (det - E1 * mu).is_zero()
    print('    det(rows 0,1,%d) = +-E1 * mu_%d on KC1 = 0: %s' % (k, k, ok))
mu2 = r[0][0] * r[2][1] - r[0][1] * r[2][0]
c, fs = mu2.factor()
print('    mu_2 =', c, '*', ' * '.join('(%s)^%d' % (g, e) for g, e in fs))
c, fs = E1.factor()
print('    E1: %d terms, factors %s' % (len(E1), [(len(g), g.total_degree(), e) if len(g) > 6 else (str(g), e) for g, e in fs]))
print('    KC2 on KC1 = 0:', R(KC[1]))
