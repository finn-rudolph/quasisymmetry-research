"""M136: Jacobian of the level-5 system at random Killing points (mod p): rank of N_2..N_K and W_2..W_n, and the
kernel of the normal part (directions hF, rho, hFF, lGG at fixed gam, bet, omF, lFF; the Killing locus is the graph
of (hF, rho, hFF, lGG) over (gam, bet, omF, lFF), so these are normal coordinates)."""
import pickle, sys, random
from flint import nmod_mpoly_ctx, nmod_mat
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']; nv = len(names)
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
KC = [ctx.from_dict(f) for f in dd['KC']]
eqs = [('N%d' % k, ctx.from_dict(f)) for k, f in sorted(dd['N'].items())] + \
      [('W%d' % k, ctx.from_dict(f)) for k, f in sorted(dd['W'].items())]
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)


def killing_point():
    val = {'gam': rng.randrange(1, p), 'bet': rng.randrange(1, p), 'omF': rng.randrange(p), 'lFF': rng.randrange(p)}
    for kc, v in zip(KC, ('hF', 'rho', 'hFF', 'lGG')):
        args = [ctx.constant(val[n]) if n in val else G[i] for i, n in enumerate(names)]
        g = kc.compose(*args, ctx=ctx)
        d = g.to_dict()
        e1 = tuple(1 if j == ix[v] else 0 for j in range(nv)); e0 = tuple([0] * nv)
        assert set(d) <= {e0, e1}
        val[v] = (-int(d.get(e0, 0)) * pow(int(d[e1]), -1, p)) % p
    return [val[n] for n in names]


normal = [ix[v] for v in ('hF', 'rho', 'hFF', 'lGG')]
for trial in range(3):
    pt = killing_point()
    assert all(int(f(*pt)) == 0 for _, f in eqs) and all(int(f(*pt)) == 0 for f in KC)
    rows = [[int(f.derivative(j)(*pt)) for j in range(nv)] for _, f in eqs]
    out = []
    for nm in ('N', 'W'):
        sel = [r for (n, _), r in zip(eqs, rows) if n[0] == nm]
        out.append('%s-only rank %d' % (nm, nmod_mat(len(sel), nv, sum(sel, []), p).rank()))
    full = nmod_mat(len(rows), nv, sum(rows, []), p)
    print('Killing point %d: %s; all: rank %d of %d' % (trial, ', '.join(out), full.rank(), len(rows)))
    # prefix ranks in the order N_2, N_4, ..., then W
    acc = []
    for (n, _), r in zip(eqs, rows):
        acc.append(r)
        print('   +%s -> rank %d' % (n, nmod_mat(len(acc), nv, sum(acc, []), p).rank()), end='')
    print()
    # kernel of the full Jacobian (8 vars): basis
    K = full.nullspace()[0]
    rk = full.rank()
    ker = [[int(K[i, j]) for i in range(nv)] for j in range(nv - rk)]
    for v in ker:
        print('   kernel vector:', dict(zip(names, v)))
    # tangent of the Killing locus: 4 directions; check if kernel = Killing tangent + extra
    T = []
    for free in ('gam', 'bet', 'omF', 'lFF'):
        # implicit differentiation of the graph: dKC . (e_free + sum x_normal e_normal) = 0
        A = nmod_mat(4, 4, [int(kc.derivative(j)(*pt)) for kc in KC for j in normal], p)
        b = nmod_mat(4, 1, [(-int(kc.derivative(ix[free])(*pt))) % p for kc in KC], p)
        x = A.solve(b)
        t = [0] * nv; t[ix[free]] = 1
        for jj, j in enumerate(normal):
            t[j] = int(x[jj, 0])
        T.append(t)
    TT = nmod_mat(4 + len(ker), nv, sum(T + ker, []), p)
    print('   rank of (Killing tangent 4 + kernel %d) = %d' % (len(ker), TT.rank()))
