"""M136 brief writer, first test, part 2: how strong is the level-5 W filter on Fix, and how do the constants enter it?

Census coordinates (k = 1 chart): x = (gam, bet, rho, hF, hFF, omF, lFF, lGG). At a point x the W-row coefficients
n <= 1 fix the cubic m (4 unknowns: rank 4 at random points; symmetric (mFFF, mFGG): rank 2). The residuals of the
coefficients n >= 2 after that solve are the filter's conditions R_{r,n}(x) (r = W12, W21). We measure:
 (1) which residuals vanish identically on Fix (parity), at random points;
 (2) Jacobian ranks w.r.t. x of {N_2, ..., N_2k} and of the residuals up to order n, alone and together (derivatives
     exactly mod p via evaluation mod p^2 at x + p e_i): the number of independent conditions each adds;
 (3) the degree of the first residuals in each constant (finite differences mod a large prime, other coordinates
     fixed at random values).
"""
import random, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import l5w, hz

raw = l5w.load_rows(('L5_W12', 'L5_W21'))
model = hz.Model()
p = 1000037
from sympy import sqrt_mod
I0 = int(sqrt_mod(-1, p)); I0 = min(I0, p - I0)
M2 = p * p
I2 = hz.sqrt_m1(p, 2, I0)
NMAX = 6        # row coefficients 0..NMAX
NXI = 12        # N_2..N_12


def solve_unit(B, a, M):
    """solve B m = a mod M (B square, det a unit mod M) by Gauss-Jordan with unit pivots"""
    n = len(B)
    A = [B[i][:] + [a[i]] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i][c] % p)
        A[c], A[piv] = A[piv], A[c]
        inv = pow(A[c][c], -1, M)
        A[c] = [x * inv % M for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % M for x, y in zip(A[i], A[c])]
    return [A[i][n] for i in range(n)]


def conditions(x, M, I, ms, pivots):
    """values mod M: N_2..N_NXI (even), residuals of row coefficients after solving m from the pivot equations"""
    g, b, r = x[:3]
    c = list(x[3:])
    st = hz.fix_state(g, b, r, I, M)
    xi, A = model.run(st, c, NMAX + 7, M, I)
    rows = l5w.Rows(raw, c, M, I)
    rs = l5w.row_series(rows, A, M, NMAX)
    eqs = []
    for rname in ('L5_W12', 'L5_W21'):
        for n in range(NMAX + 1):
            eqs.append(((rname, n), [rs[rname].get(m, [0] * (NMAX + 1))[n] for m in ms],
                        (-rs[rname].get(None, [0] * (NMAX + 1))[n]) % M))
    piv = [e for e in eqs if e[0] in pivots]
    sol = solve_unit([e[1] for e in piv], [e[2] for e in piv], M)
    res = {}
    for key, row, rhs in eqs:
        if key in pivots:
            continue
        res[key] = (sum(a * s for a, s in zip(row, sol)) - rhs) % M
    Ns = [xi[j] % M for j in range(2, NXI + 1, 2)]
    return Ns, res


def jac_rank(rowsets):
    from l5w import rank_mod
    return rank_mod(rowsets, p) if rowsets else 0


rng = random.Random(5)
for ms, pivots, tag in ((l5w.MS, {('L5_W12', 0), ('L5_W21', 0), ('L5_W12', 1), ('L5_W21', 1)}, '4 unknowns'),
                        (('mFFF', 'mFGG'), {('L5_W12', 0), ('L5_W12', 1)}, 'symmetric (mFFF, mFGG)')):
    print('==== %s; pivots %s' % (tag, sorted(pivots)), flush=True)
    for trial in range(2):
        x = [rng.randrange(1, p) for _ in range(8)]
        t0 = time.time()
        Ns, res = conditions(x, p, I0, ms, pivots)
        zero = sorted(k for k, v in res.items() if v == 0)
        print(' point %d: residuals identically zero at this point: %s' % (trial, zero))
        # Jacobian mod p via evaluation mod p^2
        N0, R0 = conditions(x, M2, I2, ms, pivots)
        J_N, J_R = [[] for _ in Ns], {k: [] for k in res}
        for i in range(8):
            xe = x[:]
            xe[i] += p
            N1, R1 = conditions(xe, M2, I2, ms, pivots)
            for j in range(len(Ns)):
                d = (N1[j] - N0[j]) % M2
                assert d % p == 0
                J_N[j].append(d // p)
            for k in res:
                d = (R1[k] - R0[k]) % M2
                assert d % p == 0
                J_R[k].append(d // p)
        print('  Jacobian ranks (8 coordinates), time %.1fs:' % (time.time() - t0))
        for kN in range(1, len(Ns) + 1):
            print('   N_2..N_%d: rank %d' % (2 * kN, jac_rank(J_N[:kN])))
        keys = sorted(res, key=lambda k: (k[1], k[0]))
        for n in range(2, NMAX + 1):
            sub = [J_R[k] for k in keys if k[1] <= n]
            only = jac_rank(sub)
            for kN in (1, 2, 3):
                both = jac_rank(J_N[:kN] + sub)
                print('   W residuals n<=%d: rank %d; with N_2..N_%d: rank %d' % (n, only, 2 * kN, both))
        sys.stdout.flush()

print('\n==== degree of the first residuals in each coordinate (4 unknowns; others random; finite differences)')
pivots = {('L5_W12', 0), ('L5_W21', 0), ('L5_W12', 1), ('L5_W21', 1)}
names = ('gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG')
x0 = [rng.randrange(1, p) for _ in range(8)]
# the residual is rational in x (solve by Cramer); multiply by det(pivot block)^1 is polynomial: test the numerator
# degree via the product res * det, det from the 4x4 pivot block.


def numer(x):
    g, b, r = x[:3]
    c = list(x[3:])
    st = hz.fix_state(g, b, r, I0, p)
    _, A = model.run(st, c, NMAX + 7, p, I0)
    rows = l5w.Rows(raw, c, p, I0)
    rs = l5w.row_series(rows, A, p, 3)
    eqs = {}
    for rname in ('L5_W12', 'L5_W21'):
        for n in range(4):
            eqs[(rname, n)] = [rs[rname].get(m, [0] * 4)[n] for m in l5w.MS] + [rs[rname].get(None, [0] * 4)[n]]
    piv = [eqs[k] for k in sorted(pivots)]
    out = {}
    for k in (('L5_W12', 2), ('L5_W21', 2), ('L5_W12', 3)):
        Mx = [r[:] for r in piv] + [eqs[k]]
        out[k] = det_mod(Mx)
    return out


def det_mod(Mx):
    Mx = [r[:] for r in Mx]
    n = len(Mx)
    d = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if Mx[i][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            Mx[c], Mx[piv] = Mx[piv], Mx[c]
            d = -d
        d = d * Mx[c][c] % p
        inv = pow(Mx[c][c], -1, p)
        for i in range(c + 1, n):
            f = Mx[i][c] * inv % p
            if f:
                Mx[i] = [(a - f * bb) % p for a, bb in zip(Mx[i], Mx[c])]
    return d % p


def degree(vals):
    """smallest d with (d+1)-th finite difference zero (vals at t = 0, 1, 2, ...)"""
    v = vals[:]
    for d in range(len(vals) - 1):
        v = [(v[i + 1] - v[i]) % p for i in range(len(v) - 1)]
        if all(a == 0 for a in v):
            return d
    return '>%d' % (len(vals) - 2)


DMAX = 40
for i in range(3, 8):
    t0 = time.time()
    series = {}
    for t in range(DMAX + 2):
        x = x0[:]
        x[i] = t
        for k, v in numer(x).items():
            series.setdefault(k, []).append(v)
    print(' %s: degree of the augmented 5x5 determinant (pivots n<=1 + one row) in %s: %s  [%.0fs]' % (
        names[i], names[i], {('%s_%d' % k): degree(v) for k, v in series.items()}, time.time() - t0), flush=True)
