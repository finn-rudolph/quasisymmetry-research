"""Symbolic top-block obstruction for the 4 non-plane-wave symbol modes (M11): is rank 4 + [mu != 0] an identity?
Modes at z-degree N (all in ker L0, Raychaudhuri-corrected): chi-modes zeta = (chi_y, -chi_x, 0) with chi =
Re/Im (x+iy)^(N+1) (harmonic), and f-modes zeta = (-z f_x + chi_y, -z f_y - chi_x, f) with f = Re/Im (x+iy)^N and chi
(degree N+1 in x, y) solving the Raychaudhuri condition.  Prints the support of the obstruction vectors and searches
for a 4x4 minor (rows other than x^(N-2) z) that is a constant times a power of al.
usage: pwave3.py N
"""
import sys, itertools, time
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
x, y, z = X = sp.symbols('x y z')


def monos(d):
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def mono(m):
    return x**m[0] * y**m[1] * z**m[2]


al, p1x, p1y, q1x, q1y = B1s = sp.symbols('al p1x p1y q1x q1y')
m2 = monos(2)
P2 = sp.symbols('P2_0:%d' % len(m2))
Q2 = sp.symbols('Q2_0:%d' % len(m2))
B1x = p1x * x + p1y * y + al * z
B1y = q1x * x + q1y * y
B2x = sum(c * mono(m) for c, m in zip(P2, m2))
B2y = sum(c * mono(m) for c, m in zip(Q2, m2))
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
        pl = sp.expand(pl)
        dct = sp.Poly(pl, *X).as_dict() if pl != 0 else {}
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
w = sp.expand((x + sp.I * y)**(N + 1))
chis = [sp.re(w).expand(complex=True), sp.im(w).expand(complex=True)]
chis = [sp.expand(sp.simplify(c)) for c in [sp.expand(w + sp.conjugate(w).subs({sp.conjugate(x): x, sp.conjugate(y): y})) / 2,
                                             sp.expand(w - sp.conjugate(w).subs({sp.conjugate(x): x, sp.conjugate(y): y})) / (2 * sp.I)]]
wf = sp.expand((x + sp.I * y)**N)
fs = [sp.expand(wf + sp.conjugate(wf).subs({sp.conjugate(x): x, sp.conjugate(y): y})) / 2,
      sp.expand((wf - sp.conjugate(wf).subs({sp.conjugate(x): x, sp.conjugate(y): y})) / (2 * sp.I))]
for c in chis + fs:
    assert sp.expand(sp.diff(c, x, 2) + sp.diff(c, y, 2)) == 0 and c.free_symbols <= {x, y}
modes = [[sp.diff(c, y), -sp.diff(c, x), 0] for c in chis]
# f-modes: correct with chi of degree N+1 so that K(L1 zeta) = 0
cs = sp.symbols('c0:%d' % (N + 2))
chi_gen = sum(cs[k] * x**k * y**(N + 1 - k) for k in range(N + 2))
for f in fs:
    zeta = [-z * sp.diff(f, x) + sp.diff(chi_gen, y), -z * sp.diff(f, y) - sp.diff(chi_gen, x), f]
    assert all(e == 0 for e in [sp.expand(q) for q in Eop(zeta, Bdeg[0]) + [div(zeta)]])
    R = sp.Poly(Kop(Eop(zeta, Bdeg[1]), 0), x, y, z).as_dict()
    eqs = list(R.values())
    sol = sp.solve(eqs, cs, dict=True)
    assert len(sol) == 1
    zs = [sp.expand(sp.simplify(q.subs(sol[0]).subs({c: 0 for c in cs}))) for q in zeta]
    modes.append(zs)
print('modes built (%.1fs)' % (time.time() - t0), flush=True)
A = L0matrix(N)
piv = A.rref()[1]
rows, Mr = [], sp.zeros(0, A.shape[1])
for i in range(A.shape[0]):
    T = Mr.col_join(A[i, :])
    if T.rank() > Mr.rank():
        Mr, rows = T, rows + [i]
    if len(rows) == len(piv):
        break
Asq_inv = A.extract(rows, list(piv)).inv()
zdmon = [mm for mm in monos(N - 1) if mm[2] > 0]


def obstruction(m):
    r1 = Eop(m, Bdeg[1]) + [0]
    assert Kop(r1[:3], r1[3]) == 0
    rhs = sp.Matrix(coeffvec([-e for e in r1], N))
    sol = Asq_inv * rhs.extract(rows, [0])
    cv = [0] * A.shape[1]
    for k, j in enumerate(piv):
        cv[j] = sol[k]
    z1 = vec2zeta(cv, N + 1)
    rest = [sp.expand(a + b) for a, b in zip(Eop(z1, Bdeg[1]), Eop(m, Bdeg[2]))]
    dct = sp.Poly(Kop(rest, 0), *X).as_dict()
    return [sp.factor(dct.get(mm, 0)) for mm in zdmon]


O = [obstruction(m) for m in modes]
print('obstructions computed (%.1fs)' % (time.time() - t0), flush=True)
ipw = zdmon.index((N - 2, 0, 1))
for i, mm in enumerate(zdmon):
    print('  row', mm, ['0' if O[k][i] == 0 else ('const*al^k' if sp.factor(O[k][i]).free_symbols <= {al} else 'poly')
                         for k in range(4)])
Om = sp.Matrix(O).T          # rows: z-dep monomials, cols: 4 modes
others = [i for i in range(len(zdmon)) if i != ipw]
best = None
for R4 in itertools.combinations(others, 4):
    d = sp.factor(Om.extract(list(R4), [0, 1, 2, 3]).det())
    if d != 0 and d.free_symbols <= {al}:
        best = (R4, d)
        break
print('4x4 minor (rows avoiding x^(N-2)z) that is const*al^k:', best and ([zdmon[i] for i in best[0]], best[1]))
print('done (%.1fs)' % (time.time() - t0))
# structure: z^2 rows only see the f-modes; z^1 rows (minus x^(N-2) z) for the chi-modes
z2 = [i for i, mm in enumerate(zdmon) if mm[2] == 2]
z1r = [i for i, mm in enumerate(zdmon) if mm[2] == 1 and i != ipw]
print('F2 (z^2 rows, f-modes):')
for i in z2:
    print('  ', zdmon[i], [sp.factor(Om[i, 2]), sp.factor(Om[i, 3])])
print("C1' (z rows except x^(N-2)z, chi-modes):")
for i in z1r:
    print('  ', zdmon[i], [sp.factor(Om[i, 0]), sp.factor(Om[i, 1])])
for name, idx, cols in (('F2', z2, [2, 3]), ("C1'", z1r, [0, 1])):
    mins = [sp.factor(Om.extract(list(r2), cols).det()) for r2 in itertools.combinations(idx, 2)]
    print(name, '2x2 minors:', mins)
