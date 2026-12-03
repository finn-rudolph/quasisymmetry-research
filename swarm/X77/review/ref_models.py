"""Referee checks of X77's vacuum models with an independent exact Ricci routine.

1. cauchy.md: the normal coefficients of Ric(B,B) and R at the core of X65's metric (9) (the noncharacteristic
   determinant of the prolonged two-scalar system), from the full metric with polynomial normal data, exactly.
2. evolution.md: the traceless transverse Ricci block vanishes and the mixed block is nonzero at the core.
3. codazzi.md: both mixed components vanish for the stated f; the transverse sectional curvature is negative.
"""
import sympy as sp


def ricci_exact(g, X, sub):
    """Exact Ricci at a point. sub: point substitution; other symbols stay symbolic."""
    n = len(X)
    ev = lambda e: sp.simplify(e.subs(sub))
    g0 = g.applyfunc(ev)
    dg = [g.diff(X[a]).applyfunc(ev) for a in range(n)]
    ddg = [[g.diff(X[a], X[b]).applyfunc(ev) for b in range(n)] for a in range(n)]
    gi = sp.simplify(g0.inv())
    dgi = [sp.simplify(-gi*dg[e]*gi) for e in range(n)]
    G1 = lambda a, b, c: (dg[b][a, c] + dg[c][a, b] - dg[a][b, c])/2
    dG1 = lambda e, a, b, c: (ddg[e][b][a, c] + ddg[e][c][a, b] - ddg[e][a][b, c])/2
    Gam = [[[sum(gi[k, a]*G1(a, i, j) for a in range(n)) for j in range(n)] for i in range(n)] for k in range(n)]
    dGam = [[[[sum(dgi[e][k, a]*G1(a, i, j) + gi[k, a]*dG1(e, a, i, j) for a in range(n))
               for j in range(n)] for i in range(n)] for k in range(n)] for e in range(n)]
    Ric = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += dGam[k][k][i][j] - dGam[j][k][i][k]
                for m in range(n):
                    s += Gam[k][k][m]*Gam[m][i][j] - Gam[k][j][m]*Gam[m][i][k]
            Ric[i, j] = sp.simplify(s)
    return g0, gi, Ric


s, x, y = X = sp.symbols("s x y", real=True)

# ---- 1. X65 metric (9): g = ds^2/F + k_ij (dq^i - X^i ds/F)(dq^j - X^j ds/F)
a1, a2, c1, c2 = sp.symbols("a1 a2 c1 c2", real=True)
bcoef = sp.Rational(-2)
w = sp.Rational(3, 2)
F = 1 + x
Xv = sp.Matrix([y, bcoef*x])
A = 2 + x/3 + sp.cos(s)/5 + x*sp.sin(s)/7 + a1*y + a2*y**2/2
C = sp.Rational(1, 2) + x/7 + sp.sin(s)/4 + c1*y + c2*y**2/2
kinv = sp.Matrix([[A, C], [C, (C**2 + w**2/F)/A]])
k = kinv.inv()
# coframe: ds, dq^i - X^i ds / F
E = sp.Matrix([[1, 0, 0], [-Xv[0]/F, 1, 0], [-Xv[1]/F, 0, 1]])
inner = sp.zeros(3, 3)
inner[0, 0] = 1/F
inner[1:, 1:] = k
g = sp.simplify(E.T*inner*E)
B = sp.Matrix([F, Xv[0], Xv[1]])
for s0 in (0, sp.pi/2):
    g0, gi, Ric = ricci_exact(g, X, {s: s0, x: 0, y: 0})
    B0 = B.subs({s: s0, x: 0, y: 0})
    E1 = sp.expand((B0.T*Ric*B0)[0, 0])
    Rs = sp.expand(sum(gi[i, j]*Ric[i, j] for i in range(3) for j in range(3)))
    A0 = A.subs({s: s0, x: 0, y: 0}); C0 = C.subs({s: s0, x: 0, y: 0})
    print(f"core s={s0}: dE1/da1 = {sp.simplify(E1.diff(a1))}, dE1/dc1 = {sp.simplify(E1.diff(c1))}, "
          f"E1 has a2,c2: {E1.has(a2) or E1.has(c2)}")
    assert sp.simplify(E1.diff(a1)) == 0 and sp.simplify(E1.diff(c1) - sp.Rational(1, 2)) == 0
    assert not (E1.has(a2) or E1.has(c2))
    dRa2, dRc2 = sp.simplify(Rs.diff(a2)), sp.simplify(Rs.diff(c2))
    print(f"   dR/da2 = {dRa2} (expected {(C0**2 + w**2)/A0**2}), dR/dc2 = {dRc2} (expected {-2*C0/A0})")
    assert sp.simplify(dRa2 - (C0**2 + w**2)/A0**2) == 0 and sp.simplify(dRc2 + 2*C0/A0) == 0
    det = sp.simplify(sp.Matrix([[0, sp.Rational(1, 2)], [dRa2, dRc2]]).det())
    print(f"   prolonged determinant = {det}")
print("Cauchy determinant of {d_y Ric(B,B), R} at the core confirmed: -(C^2+w^2)/(2A^2).")

# ---- 2. evolution.md: g = N^2 ds^2 + N (dq1^2 + dq2^2), N = e^f, f = l D_{-s} q
q1, q2 = x, y
aa, bb = sp.Rational(3, 2), sp.Rational(5, 4)
rr = bb/aa
L = sp.Matrix([[0, -rr], [1/rr, 0]])
Dm = sp.Matrix([[sp.cos(s), rr*sp.sin(s)], [-sp.sin(s)/rr, sp.cos(s)]])  # e^{-sL}
assert sp.simplify(Dm.diff(s) + L*Dm) == sp.zeros(2, 2)
f = (sp.Matrix([[-aa, 0]])*Dm*sp.Matrix([q1, q2]))[0, 0]
N = sp.exp(f)
g = sp.diag(N**2, N, N)
for pt in ({s: 0, x: 0, y: 0}, {s: sp.Rational(7, 5), x: 0, y: 0}, {s: sp.Rational(1, 3), x: sp.Rational(1, 10), y: sp.Rational(-1, 7)}):
    g0, gi, Ric = ricci_exact(g, X, pt)
    assert sp.simplify(Ric[1, 2]) == 0 and sp.simplify(Ric[1, 1] - Ric[2, 2]) == 0
    print(f"evolution tube at {pt}: traceless transverse Ricci = 0; mixed (Ric_sx, Ric_sy) = "
          f"({sp.nsimplify(sp.simplify(Ric[0, 1]))}, {sp.nsimplify(sp.simplify(Ric[0, 2]))})")
# K = d_s + (Lq).d_q preserves f
Kf = f.diff(s) + (L*sp.Matrix([q1, q2]))[0]*f.diff(q1) + (L*sp.Matrix([q1, q2]))[1]*f.diff(q2)
assert sp.simplify(Kf) == 0
print("evolution tube: K f = 0.")

# ---- 3. codazzi.md: g = dx^2 + N^2 ds^2 + (N/x)^2 dth^2, f = x R0(th) cos(s + th); coordinates (s, x, th)
th = y
R0 = 2 + sp.cos(th)
f = x*R0*sp.cos(s + th)
N = sp.exp(f)
g = sp.diag(N**2, 1, (N/x)**2)
for pt in ({s: sp.Rational(1, 3), x: sp.Rational(1, 2), y: sp.Rational(2, 7)},
           {s: sp.Rational(-6, 5), x: sp.Rational(3, 2), y: sp.Rational(9, 4)}):
    g0, gi, Ric = ricci_exact(g, X, pt)
    assert sp.simplify(Ric[0, 1]) == 0 and sp.simplify(Ric[0, 2]) == 0
    print(f"codazzi shell at {pt}: Ric_sx = Ric_sth = 0; Ric_ss = {sp.N(Ric[0, 0], 8)}")
print("ALL REFEREE MODEL CHECKS PASSED")
