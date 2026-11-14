"""Plane-wave accident in M8's Cartesian form V(B) = {div z = 0, (sym grad z) B = 0} (M11).

Normalisation: base point 0, B = (Bx, By, 1) (only the direction matters), Bx, By = O(|x|), and the curvature of the
line through 0, a = (B.grad)B(0) = (d_z Bx, d_z By)(0), rotated to a = (al, 0).
Mode: z_N = (0, x^N, 0) (plane wave along the curvature direction, binormal polarisation).
P1's top block (M_N, columns of h-degree N-1, N) <-> z_N + z_{N+1} with V(B) at degrees N-1, N and the first
compatibility K at degree N+1 (= solvability for z_{N+2}).  We solve degree N for z_{N+1} (L0 constant, explicit),
then compute K(rest of degree N+1) as a polynomial of degree N-1 in (x,y,z).
usage: pwave.py N [B2|B3]
"""
import sys, itertools, time
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
x, y, z = X = sp.symbols('x y z')


def monos(d):
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def mono(m):
    return x**m[0] * y**m[1] * z**m[2]


# background B (normalised), symbolic coefficients
al, p1x, p1y, q1x, q1y = sp.symbols('al p1x p1y q1x q1y')
B1x = p1x * x + p1y * y + al * z
B1y = q1x * x + q1y * y
m2 = monos(2)
P2 = sp.symbols('P2_0:%d' % len(m2))
Q2 = sp.symbols('Q2_0:%d' % len(m2))
B2x = sum(c * mono(m) for c, m in zip(P2, m2))
B2y = sum(c * mono(m) for c, m in zip(Q2, m2))
Bdeg = {0: (0, 0, 1), 1: (B1x, B1y, 0), 2: (B2x, B2y, 0)}


def Eop(zeta, Bv):
    """(E_0, E_1, E_2, D) with E_i = sum_j (d_i z_j + d_j z_i) B_j (linear in B); D = div z (only with B0)."""
    return [sp.expand(sum((sp.diff(zeta[j], X[i]) + sp.diff(zeta[i], X[j])) * Bv[j] for j in range(3)))
            for i in range(3)]


def div(zeta):
    return sp.expand(sum(sp.diff(zeta[i], X[i]) for i in range(3)))


def Kop(E, D):
    """Compatibility of L0 (B0 = e_z): K(E, D) = d_z(d_x E0 + d_y E1) - d_z^2 (D - E2/2) - Lap_2 (E2/2)."""
    return sp.expand(sp.diff(sp.diff(E[0], x) + sp.diff(E[1], y), z) - sp.diff(D - E[2] / 2, z, 2)
                     - (sp.diff(E[2], x, 2) + sp.diff(E[2], y, 2)) / 2)


# sanity: K(L0 zeta) = 0 for a random zeta
zr = [sum(sp.Rational(((7 * i + 3 * j + 11) % 13) - 6) * mono(m) for j, m in enumerate(monos(5))) for i in range(3)]
assert Kop(Eop(zr, Bdeg[0]), div(zr)) == 0


def coeffvec(polys, d):
    """coefficients of a list of polynomials, homogeneous of degree d, as a flat list."""
    out = []
    for pl in polys:
        P = sp.Poly(pl, *X)
        dct = {mon: c for mon, c in zip(P.monoms(), P.coeffs())}
        for m in monos(d):
            out.append(dct.get(m, 0))
    return out


def L0matrix(d):
    """matrix of zeta (degree d+1, 3 comps) -> (E, D) at degree d, B = e_z."""
    cols = []
    for c in range(3):
        for m in monos(d + 1):
            zeta = [0, 0, 0]
            zeta[c] = mono(m)
            cols.append(coeffvec(Eop(zeta, Bdeg[0]) + [div(zeta)], d))
    return sp.Matrix(cols).T


t0 = time.time()
zN = [0, x**N, 0]
# degree N-1: L0 zN = 0
assert all(e == 0 for e in Eop(zN, Bdeg[0]) + [div(zN)])
# degree N: L0 z1 = -L1 zN
r1 = Eop(zN, Bdeg[1]) + [0]
assert Kop(r1[:3], r1[3]) == 0, 'Raychaudhuri for the plane wave'
A = L0matrix(N)
rhs = sp.Matrix(coeffvec([-e for e in r1], N))
# exact particular solution via pivots
Ar, piv = A.rref()
rows = []
# choose independent rows greedily
Mrows = sp.zeros(0, A.shape[1])
for i in range(A.shape[0]):
    T = Mrows.col_join(A[i, :])
    if T.rank() > Mrows.rank():
        Mrows = T
        rows.append(i)
    if len(rows) == len(piv):
        break
Asq = A.extract(rows, list(piv))
sol_p = Asq.LUsolve(rhs.extract(rows, [0]))
cvec = [0] * A.shape[1]
for k, j in enumerate(piv):
    cvec[j] = sp.expand(sol_p[k])
ker = A.nullspace()
ts = sp.symbols('t0:%d' % len(ker))
for tk, kv in zip(ts, ker):
    for j in range(A.shape[1]):
        cvec[j] += tk * kv[j]
mN1 = monos(N + 1)
z1 = [sp.expand(sum(cvec[c * len(mN1) + k] * mono(m) for k, m in enumerate(mN1))) for c in range(3)]
chk = [sp.expand(a + b) for a, b in zip(Eop(z1, Bdeg[0]) + [div(z1)], r1)]
assert all(c == 0 for c in chk), 'degree N solved'
print('N =', N, ' dim ker L0 at degree N+1:', len(ker), ' (%.1fs)' % (time.time() - t0), flush=True)
# degree N+1: rest = L1 z1 + L2 zN ; condition K(rest) = 0 (degree N-1)
rest = [sp.expand(a + b) for a, b in zip(Eop(z1, Bdeg[1]), Eop(zN, Bdeg[2]))]
Kr = Kop(rest, 0)
Pk = sp.Poly(Kr, *X)
conds = {}
for mon, c in zip(Pk.monoms(), Pk.coeffs()):
    conds[mon] = sp.factor(c)
zfree = {m: c for m, c in conds.items() if m[2] == 0}
zdep = {m: c for m, c in conds.items() if m[2] > 0}
print('z-independent conditions:', len(zfree), ' involve t:', [bool(c.free_symbols & set(ts)) for c in zfree.values()])
print('z-dependent conditions:', len(zdep), ' involve t:', [bool(c.free_symbols & set(ts)) for c in zdep.values()])
for m, c in sorted(zdep.items()):
    print('  ', m, ':', c)
