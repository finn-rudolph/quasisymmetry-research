"""M189: exact checks for the formal-rotation lemma (proof.md, Lemma F).

Independent of X154/check_coefficients.py: everything is rebuilt from the Lie derivative of the
Euclidean metric in cylindrical coordinates.

Part A (generic smooth functions).  With W = K - R = u e_rho + b e_phi + Z e_y (physical
components), B = Bphi (s e_rho + e_phi - q e_y), rho = 1 + x:
  A1  the three rows of (L_W g)(B, .) in the orthonormal frame;
  A2  the cross-derivative identity (F3) of proof.md, an identity in u, b, Z, T1, T2.
Part B (leading homogeneous terms).  For m = 1..8 insert W = f(phi) x^m e_y + (degree m+1),
n = p_{m-1} + ..., s = a x + beta y + ..., q = c x + a y + ... and extract
  B1  degree m-1 of (F3): the transport identity (F4);
  B2  the polynomial (l + L) applied to the right side of (F4), i.e. the three coefficients
      c0, c1, c2 of proof.md (F5).
Part C.  The three coefficients cannot vanish together for l = i k, k real nonzero, real a, beta, c.

Exit 0 on PASS, 1 on a failed identity, 3 if something did not finish.
Run: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M189 swarm/M189/checks/check_formal.py
"""
import sys
import sympy as sp

x, y, ph = sp.symbols("x y phi", real=True)
rho = 1 + x
ok = True


def report(name, cond):
    global ok
    print(("ok   " if cond else "FAIL ") + name)
    ok &= bool(cond)


# ---------------------------------------------------------------- Part A
u, b, Z, s, q, n, Bphi, Psi = [sp.Function(k)(x, ph, y) for k in ("u", "b", "Z", "s", "q", "n", "Bphi", "Psi")]
coords = (x, ph, y)
g = sp.diag(1, rho**2, 1)
Wc = [u, b / rho, Z]                      # coordinate components of W
Bc = [Bphi * s, Bphi / rho, -Bphi * q]    # coordinate components of B


def lie_g(V):
    L = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            t = sum(V[k] * sp.diff(g[i, j], coords[k]) for k in range(3))
            t += sum(g[k, j] * sp.diff(V[k], coords[i]) for k in range(3))
            t += sum(g[i, k] * sp.diff(V[k], coords[j]) for k in range(3))
            L[i, j] = t
    return L


Lg = lie_g(Wc)
row = [sum(Lg[i, j] * Bc[j] for j in range(3)) for i in range(3)]   # covariant components of (L_W g)(B,.)
row_rho, row_phi, row_y = row[0], row[1] / rho, row[2]              # physical components

ux, uy, uph = sp.diff(u, x), sp.diff(u, y), sp.diff(u, ph)
bx, by, bph = sp.diff(b, x), sp.diff(b, y), sp.diff(b, ph)
Zx, Zy, Zph = sp.diff(Z, x), sp.diff(Z, y), sp.diff(Z, ph)
S_rp = bx - b / rho + uph / rho          # strain components (twice the symmetric gradient)
S_py = by + Zph / rho
S_ry = uy + Zx
report("A1 rho row  = Bphi (2 s u_x + S_rp - q S_ry)",
       sp.simplify(row_rho - Bphi * (2 * s * ux + S_rp - q * S_ry)) == 0)
report("A1 y row    = Bphi (s S_ry + S_py - 2 q Z_y)",
       sp.simplify(row_y - Bphi * (s * S_ry + S_py - 2 * q * Zy)) == 0)
report("A1 phi row  = Bphi (s S_rp + 2 (b_phi + u)/rho - q S_py)",
       sp.simplify(row_phi - Bphi * (s * S_rp + 2 * (bph + u) / rho - q * S_py)) == 0)

# A2: with E1 = S_rp - T1, E2 = S_py - T2 (both zero by the meridional rows),
#     d_x(E2/rho) - d_y(E1/rho) = { d_phi(Z_x - u_y - 2Z/rho) - rho^2 [d_x(T2/rho) - d_y(T1/rho)] } / rho^2
T1, T2 = sp.Function("T1")(x, ph, y), sp.Function("T2")(x, ph, y)
E1, E2 = S_rp - T1, S_py - T2
lhs = sp.diff(E2 / rho, x) - sp.diff(E1 / rho, y)
rhs = (sp.diff(Zx - uy - 2 * Z / rho, ph)
       - rho**2 * (sp.diff(T2 / rho, x) - sp.diff(T1 / rho, y))) / rho**2
report("A2 cross-derivative identity (F3)", sp.simplify(lhs - rhs) == 0)

# divergence in the same components
div = sp.diff(rho * u, x) / rho + bph / rho + Zy
divc = sum(sp.diff(rho * Wc[k], coords[k]) for k in range(3)) / rho
report("A1 divergence = u_x + u/rho + b_phi/rho + Z_y", sp.simplify(div - divc) == 0)

# ---------------------------------------------------------------- Part B
a, beta, c = sp.symbols("a beta c", real=True)
l = sp.symbols("l")                      # l = i k on the mode e^{i k phi}
eps = sp.symbols("epsilon")
s1, q1 = a * x + beta * y, c * x + a * y


def Lop(P):
    return s1 * sp.diff(P, x) - q1 * sp.diff(P, y)


def homog(expr, d):
    """degree-d part in (x, y) of a polynomial/rational expression regular at 0."""
    e = expr.subs({x: eps * x, y: eps * y}, simultaneous=True)
    return sp.expand(sp.series(e, eps, 0, d + 1).removeO().coeff(eps, d))


for m in range(1, 9):
    fhat = sp.symbols("fhat")
    pc = sp.symbols(f"p0:{m}")
    # mode e^{l phi}: d_phi -> l.  n_{m-1} = phat (general homogeneous of degree m-1); for m = 1, n = O_1
    phat = sum(pc[j] * x**(m - 1 - j) * y**j for j in range(m)) if m >= 2 else sp.Integer(0)
    # leading terms.  u, b start in degree m+1; their coefficients cancel from degree m-1 of (F3):
    um1 = sum(sp.symbols(f"U{j}") * x**(m + 1 - j) * y**j for j in range(m + 2))
    Zm1 = sum(sp.symbols(f"Zc{j}") * x**(m + 1 - j) * y**j for j in range(m + 2))
    uu, ZZ = um1, fhat * x**m + Zm1
    # T1, T2 through degree m (Bphi = 1 + O_1, (Psi_x, Psi_y) = (q1, s1) + O_2; for m = 1 the defect is absent)
    T1m = q1 * (sp.diff(uu, y) + sp.diff(ZZ, x)) - 2 * s1 * sp.diff(uu, x) - phat * q1
    T2m = -s1 * (sp.diff(uu, y) + sp.diff(ZZ, x)) + 2 * q1 * sp.diff(ZZ, y) - phat * s1
    left = l * (sp.diff(ZZ, x) - sp.diff(uu, y) - 2 * ZZ / rho)
    right = rho**2 * (sp.diff(T2m / rho, x) - sp.diff(T1m / rho, y))
    F3 = homog(left - right, m - 1)
    # (F4):  l fhat m x^{m-1} = -m fhat[(m+1) a x^{m-1} + (m-1) beta x^{m-2} y] - L phat
    rhsF4 = m * fhat * ((l + (m + 1) * a) * x**(m - 1) + (m - 1) * beta * x**(m - 2) * y) if m >= 2 \
        else fhat * (l + 2 * a)
    F4 = sp.expand(F3 - (rhsF4 + Lop(phat)))
    report(f"B1 m={m}: degree {m-1} of (F3) is  m fhat{{(l+(m+1)a)x^(m-1)+(m-1)beta x^(m-2)y}} + L phat = 0", F4 == 0)
    if m >= 2:
        # transport (l + L) phat = 0 and (F4) with -L phat = l phat  give  (l + L) RHS = 0
        Q = (l + (m + 1) * a) * x**(m - 1) + (m - 1) * beta * x**(m - 2) * y
        R = sp.expand(l * Q + Lop(Q))
        c0 = (l + (m + 1) * a) * (l + (m - 1) * a) - (m - 1) * beta * c
        c1 = 2 * (m - 1) * beta * (l + (m - 1) * a)
        c2 = (m - 1) * (m - 2) * beta**2
        target = c0 * x**(m - 1) + c1 * x**(m - 2) * y + (c2 * x**(m - 3) * y**2 if m >= 3 else 0)
        report(f"B2 m={m}: (l+L)Q = c0 x^(m-1) + c1 x^(m-2) y + c2 x^(m-3) y^2", sp.expand(R - target) == 0)

# ---------------------------------------------------------------- Part C
k = sp.symbols("k", real=True, nonzero=True)
mm = sp.symbols("m", integer=True, positive=True)
c0 = sp.expand(((l + (mm + 1) * a) * (l + (mm - 1) * a)).subs(l, sp.I * k))
report("C  beta = 0: c0 = (ik+(m+1)a)(ik+(m-1)a), real part -k^2+(m^2-1)a^2, imaginary part 2 m a k",
       sp.simplify(sp.re(c0) - (-k**2 + (mm**2 - 1) * a**2)) == 0 and sp.simplify(sp.im(c0) - 2 * mm * a * k) == 0)
# imaginary part zero with k != 0 forces a = 0, and then the real part is -k^2 != 0.
report("C  beta = 0: c0 has no zero with k != 0", sp.simplify(sp.re(c0).subs(a, 0) + k**2) == 0)
# beta != 0: m >= 3 has c2 = (m-1)(m-2) beta^2 != 0; m = 2 has c1 = 2 beta (i k + a) != 0.
report("C  beta != 0, m = 2: c1 = 2 beta (ik + a), modulus^2 = 4 beta^2 (k^2 + a^2)",
       sp.simplify(sp.Abs(2 * beta * (sp.I * k + a))**2 - 4 * beta**2 * (k**2 + a**2)) == 0)

if ok:
    print("PASS")
    sys.exit(0)
print("FAILED")
sys.exit(1)
