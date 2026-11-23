# Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5)
"""Prior-art test for M76 (I49): how big is the one-dimensional part of the set over which M75's Prop. 2 cannot
exclude a kernel (the 'curve d = 0' of fact f835a25f)?

For m in {1, 2, 3}, M75's eight eliminations (swarm/M75/macelim.py, perms of generic_verify.py, seeds 11-14) give
content-factor sets C_s in Q[r, z, A2]; a kernel with U_m != 0 lies over the intersection X_m of the V(c_s), s = 1..8.
X_m = the two common A2-free cylinders (r + 4, 18 r^2 - 30 r - z + 16; exact, cleared generically by the referee)
union a set of dimension <= 1 (Prop. 2). This script measures that set mod p on random planes: it meets a plane in
finitely many points iff it has a one-dimensional part, and their number is the degree of that part.

Slice: a random plane A2 = alpha r + beta z + gamma (meets every curve, vertical lines included). On it every factor
is a bivariate polynomial in (r, z) mod p. For each factor phi of elimination 1 (cylinders excluded): R_s(z) =
prod over the factors psi of elimination s of Res_r(phi, psi) (psi = phi gives 0: no information from s), G_phi =
gcd over s of R_s. deg G_phi bounds the number of points of the slice of X_m on phi (z-coordinates; superset);
sum over phi bounds the degree of the one-dimensional part of X_m. All zero => no curve outside the cylinders (CLAIM
mod p, one slice). usage: curve_slice.py m p seed"""
import sys, time, random
sys.path.insert(0, 'swarm/M75')
import macelim
from flint import nmod_mpoly_ctx, nmod_poly, Ordering, fmpq

m, p, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
PERMS = {1: ('321', '231'), 2: ('312', '132'), 3: ('123', '213')}[m]
CYL = {'r + 4', '18*r^2 - 30*r - z + 16'}
rnd = random.Random(seed)
al, be, ga = (rnd.randrange(1, p) for _ in range(3))
t0 = time.time()
E = []
import os, json
from flint import fmpq_mpoly_ctx
CACHE = 'swarm/M76/scratch/contents_m%d.json' % m
c3 = fmpq_mpoly_ctx.get(['r', 'z', 'A2'], ordering=Ordering.degrevlex)
os.makedirs(os.path.dirname(CACHE), exist_ok=True)
if os.path.exists(CACHE):     # scratch cache of the content factors (regenerable by macelim)
    for o, C in json.load(open(CACHE)):
        E.append((tuple(o), {k: c3.from_dict({tuple(e): fmpq(*c) for e, c in v}) for k, v in C.items()}))
else:
    for perm in PERMS:
        for s in (11, 12, 13, 14):
            R = macelim.run(11, perm, s, verbose=False)
            col, prow = R['T'][-1]
            assert R['name'](col) == '1*U%d' % m and set(prow) == {col} and prow[col].is_constant()
            E.append(((perm, s), {k: f for k, f in R['contents'].items() if k not in CYL}))
    json.dump([(o, {k: [(list(map(int, e)), (int(fmpq(c).p), int(fmpq(c).q))) for e, c in f.to_dict().items()]
                    for k, f in C.items()}) for o, C in E], open(CACHE, 'w'))
print('m=%d: 8 eliminations in %.0fs; factors per elimination (cylinders removed): %s' % (
    m, time.time() - t0, [len(c) for _, c in E]), flush=True)
for (o, C) in E[:2]:
    print('   %s: (total deg, deg_A2, terms): %s' % (o, sorted((f.total_degree(), f.degrees()[2], len(f)) for f in C.values())))
ctx2 = nmod_mpoly_ctx.get(['r', 'z'], modulus=p, ordering=Ordering.lex)
def red(f):   # restrict to the plane A2 = al r + be z + ga, mod p
    out = {}
    lin = ctx2.from_dict({(1, 0): al, (0, 1): be, (0, 0): ga})
    acc = ctx2.from_dict({})
    # group by power of A2
    byk = {}
    for (i, j, k), c in f.to_dict().items():
        c = fmpq(c); v = (int(c.p) * pow(int(c.q), -1, p)) % p
        byk.setdefault(k, {})[(i, j)] = (byk.get(k, {}).get((i, j), 0) + v) % p
    for k, dd in byk.items():
        acc = acc + ctx2.from_dict(dd) * lin ** k
    return acc
t1 = time.time()
S = [(o, {k: red(f) for k, f in C.items()}) for o, C in E]
print('restricted to the plane A2 = %d r + %d z + %d mod %d in %.0fs' % (al, be, ga, p, time.time() - t1), flush=True)
def zpoly(f):   # nmod_mpoly in (r, z) free of r -> nmod_poly in z
    cs = [0] * (f.degrees()[1] + 1)
    for (i, j), c in f.to_dict().items(): cs[j] = int(c)
    return nmod_poly(cs, p)
total = 0; t2 = time.time()
for k1, phi in S[0][1].items():
    G = None
    for o, C in S[1:]:
        Rs = nmod_poly([1], p)
        for k2, psi in C.items():
            res = phi.resultant(psi, 'r')
            assert res.is_zero() or res.degrees()[0] == 0, (res.degrees(), phi.degrees(), psi.degrees(), len(phi), len(psi), str(res)[:200])
            Rs = Rs * zpoly(res)
        if Rs.is_zero(): continue
        G = Rs if G is None else G.gcd(Rs)
        if G.degree() == 0: break
    dg = G.degree() if G is not None else -1
    total += max(dg, 0)
    print('   phi of %s (deg %d, A2-deg %d): deg gcd_s R_s = %s' % (S[0][0], E[0][1][k1].total_degree(), E[0][1][k1].degrees()[2], dg if G is not None else 'no information'), flush=True)
print('m=%d p=%d plane seed %d: upper bound for the degree of the 1-dim part of X_m outside the cylinders: %d (%.0fs)' % (
    m, p, seed, total, time.time() - t2))
