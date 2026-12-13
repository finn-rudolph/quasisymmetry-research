"""Symbolic checks of the differential identities used in swarm/X165/review/definite.md section 3.

Run from the repository root:
    SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3 swarm/sw run M184 swarm/M184/checks/identities.py

Conventions (as in X154 continuation): M_ij = d_j B_i, D = B.grad on Cartesian components,
S f = M : Hess f = sum_ij M_ij d_i d_j f, Lcomm = [Laplacian, D] = 2 S + (Lap B).grad,
T_V = tr(M grad V) with (grad V)_ij = d_j V_i.

Part A checks *general* operator identities with generic polynomial fields (B divergence free via
B = curl of a random polynomial potential, H, V, u arbitrary).  Part B checks the MHD-specific
regularity formulas on exact equilibria: ABC Beltrami fields (force-free, H = F/2) and a
non-force-free Solov'ev-type axisymmetric equilibrium in Cartesian components.
Each check prints OK or raises; the script exits 3 if any check fails.
"""
import random
import sys

import sympy as sp

x, y, z = X = sp.symbols("x y z", real=True)
rng = random.Random(184)


def rpoly(deg, nterms=12):
    mons = [x**a * y**b * z**c for a in range(deg + 1) for b in range(deg + 1 - a)
            for c in range(deg + 1 - a - b)]
    return sum(sp.Rational(rng.randint(-5, 5), rng.randint(1, 4)) * rng.choice(mons)
               for _ in range(nterms))


def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in X])


def jac(V):  # (grad V)_ij = d_j V_i
    return sp.Matrix(3, 3, lambda i, j: sp.diff(V[i], X[j]))


def div(V):
    return sum(sp.diff(V[i], X[i]) for i in range(3))


def curl(V):
    return sp.Matrix([sp.diff(V[2], y) - sp.diff(V[1], z),
                      sp.diff(V[0], z) - sp.diff(V[2], x),
                      sp.diff(V[1], x) - sp.diff(V[0], y)])


def lap(f):
    if isinstance(f, sp.MatrixBase):
        return f.applyfunc(lap)
    return sum(sp.diff(f, v, 2) for v in X)


def Dop(B, f):
    if isinstance(f, sp.MatrixBase):
        return f.applyfunc(lambda g: Dop(B, g))
    return sum(B[i] * sp.diff(f, X[i]) for i in range(3))


def Sop(M, f):
    return sum(M[i, j] * sp.diff(f, X[i], X[j]) for i in range(3) for j in range(3))


def Lcomm(B, M, f):
    """2 S f + (Lap B).grad f, componentwise for vectors."""
    if isinstance(f, sp.MatrixBase):
        return f.applyfunc(lambda g: Lcomm(B, M, g))
    LB = lap(B)
    return 2 * Sop(M, f) + sum(LB[i] * sp.diff(f, X[i]) for i in range(3))


failures = []


def check(name, expr):
    if isinstance(expr, sp.MatrixBase):
        ok = all(sp.expand(e) == 0 for e in expr)
    else:
        ok = sp.expand(expr) == 0
    print(("OK   " if ok else "FAIL ") + name, flush=True)
    if not ok:
        failures.append(name)


# ---------------------------------------------------------------- Part A: general identities
Apot = sp.Matrix([rpoly(3), rpoly(3), rpoly(3)])
B = curl(Apot)                       # divergence free
assert sp.expand(div(B)) == 0
M = jac(B)
H = rpoly(4)
V = sp.Matrix([rpoly(3), rpoly(3), rpoly(3)])
u = rpoly(4)
c = Dop(B, B)                        # c = D B (general, not assumed a gradient here)

# A1: [Lap, D] f = 2 S f + (Lap B).grad f
f = rpoly(4)
check("A1 [Lap,D] = 2S + (Lap B).grad", lap(Dop(B, f)) - Dop(B, lap(f)) - Lcomm(B, M, f))

# A2: Lap D^2 H = D^2 Lap H + D Lcomm H + Lcomm(D H)
check("A2 Lap D^2 H = D^2 Lap H + D L H + L(DH)",
      lap(Dop(B, Dop(B, H))) - (Dop(B, Dop(B, lap(H))) + Dop(B, Lcomm(B, M, H)) + Lcomm(B, M, Dop(B, H))))

# A3: div(D B) = tr(M^2) for div-free B  (gives Lap H = tr(M^2) when D B = grad H)
check("A3 div(DB) = tr(M^2)", div(c) - (M * M).trace())

# A4: D M = grad(DB) - M^2
check("A4 DM = grad c - M^2", Dop(B, M) - (jac(c) - M * M))

# A5: D grad w = grad(D w) - (grad w) M for a vector w; with w = c gives D grad c = grad Dc - (grad c) M
w = sp.Matrix([rpoly(3), rpoly(3), rpoly(3)])
check("A5 D grad w = grad Dw - (grad w) M", Dop(B, jac(w)) - (jac(Dop(B, w)) - jac(w) * M))

# A6: D^2 M = grad Dc - (grad c) M - D(M^2)
check("A6 D^2 M = grad Dc - (grad c)M - D(M^2)",
      Dop(B, Dop(B, M)) - (jac(Dop(B, c)) - jac(c) * M - Dop(B, M * M)))

# A7: D Lap B = Lap(DB) - Lcomm B   (with Lap c = grad tr M^2 when c is a gradient: see B-part)
check("A7 D Lap B = Lap c - L B", Dop(B, lap(B)) - (lap(c) - Lcomm(B, M, B)))

# A8: div(D^2 B) = 3 tr(M grad c) - 2 tr(M^3) for div-free B (no MHD needed)
check("A8 div(D c) = 3 tr(M grad c) - 2 tr M^3",
      div(Dop(B, c)) - (3 * (M * jac(c)).trace() - 2 * (M**3).trace()))

# A9: for c = grad H (any H): D c = grad(B.c) - M^T c, and curl(M^T c)_k = eps_kli d_i B_j d_l c_j
cH = grad(H)
check("A9a D grad H = grad(D H) - M^T grad H", Dop(B, cH) - (grad(B.dot(cH)) - M.T * cH))
eps = sp.LeviCivita
curlMTc = sp.Matrix([sum(eps(k, l, i) * sp.diff(B[j], X[i]) * sp.diff(cH[j], X[l])
                         for l in range(3) for i in range(3) for j in range(3)) for k in range(3)])
check("A9b curl(M^T grad H) is first order: eps d_iB_j d_l c_j", curl(M.T * cH) - curlMTc)

# A10: D T_V = -S u + E_1 when D V = -M V - grad u.  General form:
#      D tr(M grad V) = tr((DM) grad V) + tr(M grad(DV)) - tr(M (grad V) M).
TV = (M * jac(V)).trace()
check("A10a D T_V general", Dop(B, TV) - ((Dop(B, M) * jac(V)).trace()
                                          + (M * jac(Dop(B, V))).trace() - (M * jac(V) * M).trace()))
#      substituting DV = -MV - grad u into the middle term gives -S u - tr(M grad(MV)):
check("A10b tr(M grad(-MV - grad u)) = -S u - tr(M grad(MV))",
      (M * jac(-M * V - grad(u))).trace() - (-Sop(M, u) - (M * jac(M * V)).trace()))

# A11: D grad u = grad d - M^T grad u with d = D u
check("A11 D grad u = grad Du - M^T grad u", Dop(B, grad(u)) - (grad(Dop(B, u)) - M.T * grad(u)))

# A12: [D,S] u has coefficients DM and second derivatives of B only (explicit formula)
DS = Dop(B, Sop(M, u)) - Sop(M, Dop(B, u))
explicit = (sum(Dop(B, M)[i, j] * sp.diff(u, X[i], X[j]) for i in range(3) for j in range(3))
            - sum(M[i, j] * (sp.diff(B[k], X[i]) * sp.diff(u, X[k], X[j])
                             + sp.diff(B[k], X[j]) * sp.diff(u, X[k], X[i])
                             + sp.diff(B[k], X[i], X[j]) * sp.diff(u, X[k]))
                  for i in range(3) for j in range(3) for k in range(3)))
check("A12 [D,S]u = (DM):Hess u - M_ij(d_iB_k u_kj + d_jB_k u_ki + d_ijB_k u_k)", DS - explicit)

# A13: D of (4): if Lap u + 2 T_V = 0 identically along the flow then Lap d = 4 S u + E, with
#      E = (Lap B).grad u - 2 E_1.  Check the general identity
#      D(Lap u + 2 T_V) = Lap d - 2 S u - (Lap B).grad u + 2 D T_V.
d = Dop(B, u)
LB = lap(B)
check("A13 D(Lap u) = Lap d - 2 S u - (Lap B).grad u",
      Dop(B, lap(u)) - (lap(d) - 2 * Sop(M, u) - sum(LB[i] * sp.diff(u, X[i]) for i in range(3))))

# ---------------------------------------------------------------- Part B: MHD-specific formulas
def mhd_checks(tag, B, H):
    M = jac(B)
    assert sp.simplify(div(B)) == 0
    c = Dop(B, B)
    assert sp.simplify(c - grad(H)) == sp.zeros(3, 1), tag + ": not an equilibrium D B = grad H"
    simp = sp.simplify
    ok = lambda e: (all(simp(t) == 0 for t in e) if isinstance(e, sp.MatrixBase) else simp(e) == 0)
    res = {}
    res["Lap H = tr M^2"] = ok(lap(H) - (M * M).trace())
    Dc = Dop(B, c)
    res["div Dc = 3 tr(M grad c) - 2 tr M^3"] = ok(div(Dc) - (3 * (M * jac(c)).trace() - 2 * (M**3).trace()))
    res["curl Dc = -eps d_iB_j d_l c_j"] = ok(curl(Dc) + sp.Matrix(
        [sum(eps(k, l, i) * sp.diff(B[j], X[i]) * sp.diff(c[j], X[l])
             for l in range(3) for i in range(3) for j in range(3)) for k in range(3)]))
    res["D Lap B = grad tr M^2 - L B"] = ok(Dop(B, lap(B)) - (grad((M * M).trace()) - Lcomm(B, M, B)))
    DH = Dop(B, H)
    res["Lap D^2H = D^2 tr M^2 + D L H + L DH"] = ok(
        lap(Dop(B, DH)) - (Dop(B, Dop(B, (M * M).trace())) + Dop(B, Lcomm(B, M, H)) + Lcomm(B, M, DH)))
    res["D^2 H = |c|^2 + B.Dc"] = ok(Dop(B, DH) - (c.dot(c) + B.dot(Dc)))
    for k, v in res.items():
        print(("OK   " if v else "FAIL ") + f"B[{tag}] {k}", flush=True)
        if not v:
            failures.append(f"{tag}: {k}")


a1, b1, c1 = sp.Rational(1), sp.Rational(2, 3), sp.Rational(5, 7)
Babc = sp.Matrix([a1 * sp.sin(z) + c1 * sp.cos(y), b1 * sp.sin(x) + a1 * sp.cos(z), c1 * sp.sin(y) + b1 * sp.cos(x)])
mhd_checks("ABC", Babc, Babc.dot(Babc) / 2)

# Solov'ev-type: psi = R^2 Z^2 + (R^2 - 1)^2 / 8 * k ... use psi with Delta* psi = -(a R^2 + b):
# Delta* psi = psi_RR - psi_R/R + psi_ZZ.  Take psi = R^4/8 + q Z^2 R^2 (Delta* = R^2 (1 + 2q)) and
# I constant (I'I' = 0); then J = Delta* psi ... p'(psi) = -(1+2q) with mu0 = 1.
Rr = sp.sqrt(x**2 + y**2)
q = sp.Rational(1, 3)
R2 = x**2 + y**2
psi = R2**2 / 8 + q * z**2 * R2
I0 = sp.Rational(3, 2)
# B = grad psi x grad phi + I grad phi, grad phi = (-y, x, 0)/R^2
gphi = sp.Matrix([-y, x, 0]) / R2
Bsol = grad(psi).cross(gphi) + I0 * gphi
Bsol = sp.simplify(Bsol)
F = sp.simplify(Bsol.dot(Bsol))
# force balance: J x B = grad p with p = -(1 + 2q) psi  (sign fixed by the check below)
Jsol = curl(Bsol)
for sgn in (1, -1):
    p = sgn * (1 + 2 * q) * psi
    if sp.simplify(Jsol.cross(Bsol) - grad(p)) == sp.zeros(3, 1):
        break
else:
    raise SystemExit("Solov'ev field is not an equilibrium with linear p(psi)")
mhd_checks("Solovev", Bsol, sp.simplify(p + F / 2))

if failures:
    print("FAILED:", failures)
    sys.exit(3)
print("all identity checks passed")
