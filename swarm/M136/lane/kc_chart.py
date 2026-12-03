"""M136: the Killing locus at the top rung. Print KC1..KC4 as polynomials in hF, rho, hFF, lGG (coefficients in the
rest); Jacobian rank of the level-5 system (N_2..N_6, W_2..W_7) at random Killing points (mod p)."""
import pickle, sys, random
from flint import nmod_mpoly_ctx, nmod_mat, nmod
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
KC = [ctx.from_dict(f) for f in dd['KC']]
for i, f in enumerate(KC):
    print('KC%d =' % (i + 1), f if len(f) < 40 else '(%d terms)' % len(f))
    for v in ('hF', 'rho', 'hFF', 'lGG'):
        dv = f.degrees()[ix[v]]
        if dv == 1:
            print('   affine in %s, coefficient %s' % (v, f.derivative(ix[v])))
eqs = [ctx.from_dict(f) for k, f in sorted(dd['N'].items())] + [ctx.from_dict(f) for k, f in sorted(dd['W'].items())]
rng = random.Random(1)
# Killing points: choose gam, bet, omF, lFF; solve KC1 for hF, KC2 for rho, KC3 for hFF, KC4 for lGG
for trial in range(3):
    val = {'gam': rng.randrange(1, p), 'bet': rng.randrange(1, p), 'omF': rng.randrange(p), 'lFF': rng.randrange(p)}
    def ev_partial(f, val):
        args = [ctx.constant(val[n]) if n in val else G[i] for i, n in enumerate(names)]
        return f.compose(*args, ctx=ctx)
    for kc, v in zip(KC, ('hF', 'rho', 'hFF', 'lGG')):
        g = ev_partial(kc, val)
        assert g.degrees()[ix[v]] == 1 and all(g.degrees()[j] == 0 for j in range(len(names)) if j != ix[v]), (v, g)
        c1 = int(g.derivative(ix[v]).constant_coefficient() if hasattr(g.derivative(ix[v]), 'constant_coefficient') else g.derivative(ix[v]).coeffs()[0])
        c0 = int(ev_partial(g, {v: 0}).coeffs()[0]) if len(ev_partial(g, {v: 0})) else 0
        val[v] = (-c0 * pow(c1, -1, p)) % p
    pt = [val[n] for n in names]
    res = [int(f(*pt)) for f in eqs]
    J = nmod_mat(len(eqs), len(names), [int(f.derivative(j)(*pt)) for f in eqs for j in range(len(names))], p)
    print('Killing point %d: residuals all zero: %s; Jacobian rank %d (of %d eqs, %d vars)' % (
        trial, all(r == 0 for r in res), J.rank(), len(eqs), len(names)))
    for k in range(1, len(eqs) + 1):
        Jk = nmod_mat(k, len(names), [int(f.derivative(j)(*pt)) for f in eqs[:k] for j in range(len(names))], p)
        print('   first %d eqs: rank %d' % (k, Jk.rank()))
