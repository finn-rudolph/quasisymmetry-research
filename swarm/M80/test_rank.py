# Last updated 2026-11-23 11:35 by M80 (Claude Opus 5.5)
"""Internal test of floc.py's rank_at (regular representation over F_l): against plain Gaussian elimination over the
residue field F_q[z]/(h) written with fq_default arithmetic (field of degree k*d built as one fq_default field), at
random points of degrees (k, d) = (1, 1), (2, 1), (1, 2), (3, 2); and at an F_l-point against nmod_mat directly.
usage: test_rank.py l"""
import sys, random
sys.argv = [sys.argv[0], 'U1', sys.argv[1], '96', 'swarm/M80/decided_M76.txt']  # floc globals without factor files
L = int(sys.argv[2])
src = open('swarm/M80/floc.py').read()
src = src[:src.index('# ---------------- factor sets')]
exec(compile(src, 'floc_head', 'exec'))
from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_poly
MPc = fmpz_mod_poly_ctx(L)
rnd = random.Random(1)
def rand_irred(deg):
    while True:
        p = MPc([rnd.randrange(L) for _ in range(deg)] + [1])
        if p.is_irreducible(): return p
def gauss_rank(rows, F):
    rows = [list(r) for r in rows]; rk = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if not rows[i][c].is_zero()), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = rows[rk][c].inverse()
        for i in range(rk + 1, len(rows)):
            if not rows[i][c].is_zero():
                f = rows[i][c] * inv
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk
for k, d in [(1, 1), (2, 1), (1, 2), (3, 2)]:
    e = nmod_poly([int(x) for x in rand_irred(k).coeffs()], L)
    Fq = fq_default_ctx(modulus=MPc([int(x) for x in e.coeffs()]), var='r', fq_type='FQ_NMOD'); PF = fq_default_poly_ctx(Fq)
    while True:
        h = PF([Fq.random_element() for _ in range(d)] + [Fq(1)])
        if h.is_irreducible(): break
    rk, KE = rank_at(e, h, Fq, PF)
    # direct: the field E = F_l[t]/(mu) of degree k*d containing r-bar and z-bar: use E := F_q[z]/(h) via a tower-free
    # check: Gaussian elimination over E with elements as fq_default_poly mod h (inverse by xgcd)
    rb = Fq.gen()
    class El:
        def __init__(s, p): s.p = p.divmod(h)[1] if not p.is_zero() else p
        def is_zero(s): return s.p.is_zero()
        def __mul__(s, o): return El(s.p * o.p)
        def __sub__(s, o): return El(s.p - o.p)
        def inverse(s):
            g, a, b = s.p.xgcd(h); return El(a * g.leading_coefficient().inverse() if False else a / g.coeffs()[0])
    def val(poly):
        acc = PF([0])
        for (i, j), c in poly.items(): acc = acc + PF([0] * j + [Fq(c) * rb ** i])
        return El(acc)
    rows = []
    zero = El(PF([0]))
    for kA in range(KM + 1):
        for b in BASE:
            row = [zero] * NCOL
            for (ea, c), poly in b.items(): row[(ea + kA) * len(order) + c] = val(poly)
            rows.append(row)
    cols = sorted(set(j for r in rows for j, x in enumerate(r) if not x.is_zero()))
    rows = [[r[j] for j in cols] for r in rows]
    rg = gauss_rank(rows, None)
    print('(k, d) = (%d, %d): rank_at = %d, Gaussian elimination over E = %d: %s' % (k, d, rk, rg, rk == rg), flush=True)
# low-rank points: (-8, 40), (0, 24), (2, 0) as F_l-points, both methods
for r0, z0 in [(-8, 40), (0, 24), (2, 0)]:
    e = nmod_poly([(-r0) % L, 1], L)
    Fq = fq_default_ctx(modulus=MPc([(-r0) % L, 1]), var='r', fq_type='FQ_NMOD'); PF = fq_default_poly_ctx(Fq)
    h = PF([Fq((-z0) % L), Fq(1)])
    rk, KE = rank_at(e, h, Fq, PF)
    M = nmod_mat(NROW, NCOL, L); i = 0
    for kA in range(KM + 1):
        for b in BASE:
            for (ea, c), poly in b.items():
                v = sum(cc * pow(r0 % L, a, L) * pow(z0 % L, bb, L) for (a, bb), cc in poly.items()) % L
                if v: M[i, (ea + kA) * len(order) + c] = v
            i += 1
    print('(r, z) = (%d, %d): rank_at = %d, nmod_mat = %d' % (r0, z0, rk, M.rank()), flush=True)
