"""Full top-block obstruction Phi_N in V(B) (M11): all 5 symbol-kernel modes at z-degree N, not only the plane wave.
For each mode m (in ker L0 at degree N and in ker of the Raychaudhuri map K L1), solve degree N for z_{N+1}
(particular + t * ker L0), and compute K(L1 z_{N+1} + L2 m) (degree N-1).  The t-dependence must be confined to the
z-independent coefficients and be onto there (alpha != 0); the obstruction of m is then the z-dependent part o(m).
Top-block kernel = S (5 vectors of degree N+1) + {m : o(m) = 0}.
usage: pwave2.py N [mode: sym|rand] [seed]
"""
import sys, itertools, time, random
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
mode = sys.argv[2] if len(sys.argv) > 2 else 'rand'
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
random.seed(seed)
x, y, z = X = sp.symbols('x y z')


def monos(d):
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def mono(m):
    return x**m[0] * y**m[1] * z**m[2]


al, p1x, p1y, q1x, q1y = B1s = sp.symbols('al p1x p1y q1x q1y')
m2 = monos(2)
P2 = sp.symbols('P2_0:%d' % len(m2))
Q2 = sp.symbols('Q2_0:%d' % len(m2))
allpar = list(B1s) + list(P2) + list(Q2)
if mode == 'rand':
    val = {s: sp.Rational(random.randint(-30, 30), random.randint(1, 7)) for s in allpar}
    if val[al] == 0:
        val[al] = 1
    # put the background ON the plane-wave accident (mu = 0) when seed is odd: solve for Q2_zz (= Q2[0])
    if seed % 2 == 1:
        val[Q2[0]] = -val[al] * (val[p1y] + val[q1x]) / 2
else:
    val = {}
sub = lambda e: e.subs(val) if val else e
B1x = sub(p1x * x + p1y * y + al * z)
B1y = sub(q1x * x + q1y * y)
B2x = sub(sum(c * mono(m) for c, m in zip(P2, m2)))
B2y = sub(sum(c * mono(m) for c, m in zip(Q2, m2)))
Bdeg = {0: (0, 0, 1), 1: (B1x, B1y, 0), 2: (B2x, B2y, 0)}


def Eop(zeta, Bv):
    return [sp.expand(sum((sp.diff(zeta[j], X[i]) + sp.diff(zeta[i], X[j])) * Bv[j] for j in range(3)))
            for i in range(3)]


def div(zeta):
    return sp.expand(sum(sp.diff(zeta[i], X[i]) for i in range(3)))


def Kop(E, D):
    return sp.expand(sp.diff(sp.diff(E[0], x) + sp.diff(E[1], y), z) - sp.diff(D - E[2] / 2, z, 2)
                     - (sp.diff(E[2], x, 2) + sp.diff(E[2], y, 2)) / 2)


def coeffvec(polys, d):
    out = []
    for pl in polys:
        P = sp.Poly(pl, *X) if pl != 0 else None
        dct = {mon: c for mon, c in zip(P.monoms(), P.coeffs())} if P is not None else {}
        for m in monos(d):
            out.append(dct.get(m, 0))
    return out


def L0matrix(d):
    cols = []
    for c in range(3):
        for m in monos(d + 1):
            zeta = [0, 0, 0]
            zeta[c] = mono(m)
            cols.append(coeffvec(Eop(zeta, Bdeg[0]) + [div(zeta)], d))
    return sp.Matrix(cols).T


def vec2zeta(v, d):
    md = monos(d)
    return [sp.expand(sum(v[c * len(md) + k] * mono(m) for k, m in enumerate(md))) for c in range(3)]


t0 = time.time()
# symbol kernel at z-degree N: ker L0 (degree N-1 eqs) intersect ker (K L1) (degree N-2)
A_prev = L0matrix(N - 1)
kerN = [vec2zeta(v, N) for v in A_prev.nullspace()]
assert len(kerN) == N + 4
Rmat = sp.Matrix([coeffvec([Kop(Eop(m, Bdeg[1]), 0)], N - 2) for m in kerN]).T   # (N-1) x (N+4)
Sk = Rmat.nullspace()
assert len(Sk) == 5, len(Sk)
modes = []
for v in Sk:
    modes.append([sp.expand(sum(v[k] * kerN[k][c] for k in range(len(kerN)))) for c in range(3)])
# make the plane wave the first mode if present (rand mode: check it is in the span)
pw = [0, x**N, 0]
A = L0matrix(N)
piv = A.rref()[1]
rows = []
Mr = sp.zeros(0, A.shape[1])
for i in range(A.shape[0]):
    T = Mr.col_join(A[i, :])
    if T.rank() > Mr.rank():
        Mr, rows = T, rows + [i]
    if len(rows) == len(piv):
        break
Asq_inv = A.extract(rows, list(piv)).inv()
kerA = A.nullspace()
ts = sp.symbols('t0:%d' % len(kerA))
print('N=%d  symbol kernel 5, ker L0(deg N+1) %d  (%.1fs)' % (N, len(kerA), time.time() - t0), flush=True)


def obstruction(m):
    r1 = Eop(m, Bdeg[1]) + [0]
    assert Kop(r1[:3], r1[3]) == 0
    rhs = sp.Matrix(coeffvec([-e for e in r1], N))
    sol = Asq_inv * rhs.extract(rows, [0])
    cv = [0] * A.shape[1]
    for k, j in enumerate(piv):
        cv[j] = sol[k]
    for tk, kv in zip(ts, kerA):
        for j in range(A.shape[1]):
            cv[j] += tk * kv[j]
    z1 = vec2zeta(cv, N + 1)
    assert all(sp.expand(a + b) == 0 for a, b in zip(Eop(z1, Bdeg[0]) + [div(z1)], r1))
    rest = [sp.expand(a + b) for a, b in zip(Eop(z1, Bdeg[1]), Eop(m, Bdeg[2]))]
    Kr = sp.Poly(Kop(rest, 0), *X)
    dct = {mon: c for mon, c in zip(Kr.monoms(), Kr.coeffs())}
    zf = [dct.get(mm, 0) for mm in monos(N - 1) if mm[2] == 0]
    zd = [dct.get(mm, 0) for mm in monos(N - 1) if mm[2] > 0]
    return zf, zd


cols_zd, Tz = [], None
for k, m in enumerate([pw] + modes):
    zf, zd = obstruction(m)
    tinzd = any(sp.expand(c).free_symbols & set(ts) for c in zd)
    Tm = sp.Matrix([[sp.expand(c).coeff(t) for t in ts] for c in zf])
    if Tz is None:
        Tz = Tm
    print('  mode %d: t in z-dep rows: %s; rank of t-matrix on z-indep rows: %d of %d'
          % (k, tinzd, Tm.rank(), len(zf)), flush=True)
    cols_zd.append([sp.expand(c) for c in zd])
Phi = sp.Matrix(cols_zd).T
print('Phi (z-dep obstruction) shape', Phi.shape, '; columns: plane wave, then the 5 symbol modes')
if mode == 'rand':
    print('rank [pw]:', Phi[:, 0].rank(), ' rank [5 modes]:', Phi[:, 1:].rank(), ' rank [pw|5 modes]:', Phi.rank())
    mu = val[Q2[0]] * 2 + val[al] * (val[p1y] + val[q1x])
    print('mu =', mu, ' (%.1fs)' % (time.time() - t0))
