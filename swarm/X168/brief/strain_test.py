"""X168 brief, first test: low-order strain identities and the toroidal-model gap.

Exact sympy computations, no floating point.

A. General identity (any smooth B, W in Euclidean R^3, S = L_W g):
       [B,W] = S(B,.)^# - grad(B.W) - (curl B) x W,
       S(B,B) = 2( B.grad(B.W) - W.(B.grad)B ).
   With W = K - R (R a rotation, [K,B]=0) the left side is V = [R,B], so the
   angular strain equation S(B,.) = -n dPsi makes V a gradient up to W x J and
   the defect.  Checked on random polynomial fields.

B. Toroidal model B0 = (A/rho) e_phi (vacuum, every line a circle).  For one
   azimuthal mode n the strain system S(B0,.) = 0 with div W = 0 reduces to two
   equations P = T = 0 for a = W_rho(rho,z), and an explicit combination
       d_rho T - (1-n^2) T/rho - n^2 (1-n^2) P/rho^2 + d_z^2 P
            = -2 n^2 (1-n^2) a / rho^3
   is verified for generic a.  So |n|>=2 forces W=0 with two derivatives; the
   kernels at n=0, +-1 are checked (vertical shear b(rho) e_z, rigid motions).

C. Perturbed vacuum model B0 + eps*(beta/rho e_rho + gamma e_z) (curl- and
   divergence-free), W = exp(i(n phi + k z)) (a,b,c)(rho).  The linearized vacuum
   departure system is exactly S_W(B0,.) = 0, div W = 0 (see BRIEF_NOTES.md).
   Solve three equations for (a',b',c'), differentiate the remaining algebraic
   constraint twice, and factor the 3x3 determinant.  If it is not identically
   zero, a local solution vanishes off its zero set (three differentiations).

Run (A = 1 by scaling in C): PYTHONPATH=.venv/lib/python3.12/site-packages swarm/sw run X168 swarm/X168/brief/strain_test.py
"""
import random
import sys

import sympy as sp

ok = True


def check(name, expr):
    global ok
    z = sp.simplify(sp.expand(expr))
    good = (z == 0) if not isinstance(z, sp.MatrixBase) else all(e == 0 for e in z)
    print(f"[{'PASS' if good else 'FAIL'}] {name}", flush=True)
    ok = ok and good
    return good


# ---------------------------------------------------------------- A
x, y, zc = sp.symbols("x y z")
X = [x, y, zc]
random.seed(168)
monos = [sp.Integer(1), x, y, zc, x * x, x * y, y * zc, zc * zc, x * zc, y * y]


def rpoly():
    return sum(sp.Integer(random.randint(-4, 4)) * m for m in monos)


for trial in range(3):
    B = sp.Matrix([rpoly() for _ in range(3)])
    W = sp.Matrix([rpoly() for _ in range(3)])
    grad = lambda f: sp.Matrix([sp.diff(f, v) for v in X])
    dirv = lambda U, F: sp.Matrix([sum(U[j] * sp.diff(F[i], X[j]) for j in range(3)) for i in range(3)])
    bracket = dirv(B, W) - dirv(W, B)
    gW = sp.Matrix(3, 3, lambda i, j: sp.diff(W[i], X[j]))  # (grad W)_{ij} = d_j W_i
    S = gW + gW.T
    SB = S * B  # S(B,.)_j = sum_i S_{ji} B_i (S symmetric)
    theta = (B.T * W)[0]
    curlB = sp.Matrix([
        sp.diff(B[2], y) - sp.diff(B[1], zc),
        sp.diff(B[0], zc) - sp.diff(B[2], x),
        sp.diff(B[1], x) - sp.diff(B[0], y),
    ])
    check(f"A{trial}: [B,W] = S(B,.) - grad(B.W) - curl(B) x W",
          bracket - (SB - grad(theta) - curlB.cross(W)))
    DB = dirv(B, B)
    check(f"A{trial}: S(B,B) = 2(B.grad(B.W) - W.(B.grad)B)",
          (B.T * S * B)[0] - 2 * ((B.T * grad(theta))[0] - (W.T * DB)[0]))

# ---------------------------------------------------------------- B
rho, z, n, A = sp.symbols("rho z n A", positive=True)
a = sp.Function("a")(rho, z)
I = sp.I
# mode exp(i n phi); orthonormal cylindrical components (a, Wphi, Wz)
Wphi = I * a / n                      # from S_phiphi = 2(i n Wphi + a)/rho = 0
Wz = -rho * sp.diff(a, z) / n**2      # from S_phiz = d_z Wphi + i n Wz/rho = 0
S_phiphi = 2 * (I * n * Wphi + a) / rho
S_phiz = sp.diff(Wphi, z) + I * n * Wz / rho
S_rhophi = I * n * a / rho + sp.diff(Wphi, rho) - Wphi / rho
divW = sp.diff(rho * a, rho) / rho + I * n * Wphi / rho + sp.diff(Wz, z)
check("B: S_phiphi = 0 with Wphi = i a/n", S_phiphi)
check("B: S_phiz = 0 with Wz = -rho a_z/n^2", S_phiz)
P = sp.expand(S_rhophi * (-I * n))     # = a_rho - (1-n^2) a/rho
check("B: S_rhophi*(-i n) = a_rho - (1-n^2)a/rho", P - (sp.diff(a, rho) - (1 - n**2) * a / rho))
Q = sp.expand(divW)                    # = a_rho - rho a_zz/n^2
check("B: div W = a_rho - rho a_zz/n^2", Q - (sp.diff(a, rho) - rho * sp.diff(a, z, 2) / n**2))
T = sp.expand(n**2 * (Q - P) / rho)    # = n^2(1-n^2)a/rho^2 - a_zz
lhs = sp.diff(T, rho) - (1 - n**2) * T / rho - n**2 * (1 - n**2) * P / rho**2 + sp.diff(P, z, 2)
check("B: compatibility = -2 n^2 (1-n^2) a / rho^3", lhs + 2 * n**2 * (1 - n**2) * a / rho**3)

# kernels at n = 0 and n = +-1, directly in the strain components
f, g = sp.Function("f"), sp.Function("g")
al, be, c0 = sp.symbols("alpha beta c0")


def strain_cyl(Wr, Wp, Wz_, m):
    """S(B0,.)/(A/rho) components (rho, phi, z) and div for mode exp(i m phi)."""
    d_phi = lambda F: I * m * F
    Srp = d_phi(Wr) / rho + sp.diff(Wp, rho) - Wp / rho
    Spp = 2 * (d_phi(Wp) / rho + Wr / rho)
    Spz = sp.diff(Wp, z) + d_phi(Wz_) / rho
    dv = sp.diff(rho * Wr, rho) / rho + d_phi(Wp) / rho + sp.diff(Wz_, z)
    return sp.Matrix([Srp, Spp, Spz, dv])


check("B: n=0 kernel  W = c0 rho e_phi + f(rho) e_z",
      strain_cyl(0, c0 * rho, f(rho), 0))
for m in (1, -1):
    check(f"B: n={m} kernel  W_rho = alpha+beta z, W_phi = i(alpha+beta z)/n, W_z = -rho beta",
          strain_cyl(al + be * z, I * (al + be * z) / m, -rho * be, m))

# ---------------------------------------------------------------- C
eps, beta, gam, k = sp.symbols("epsilon beta gamma k")
nn = sp.symbols("n")
ar, br, cr = sp.symbols("a b c")         # values of a(rho), b(rho), c(rho)
apr, bpr, cpr = sp.symbols("ap bp cp")   # their rho-derivatives
Br, Bp, Bz = eps * beta / rho, 1 / rho, eps * gam   # A = 1 by scaling
Srr = 2 * apr
Spp_ = 2 * (I * nn * br + ar) / rho
Szz = 2 * I * k * cr
Srp_ = I * nn * ar / rho + bpr - br / rho
Srz = I * k * ar + cpr
Spz_ = I * k * br + I * nn * cr / rho
E_r = Br * Srr + Bp * Srp_ + Bz * Srz
E_p = Br * Srp_ + Bp * Spp_ + Bz * Spz_
E_z = Br * Srz + Bp * Spz_ + Bz * Szz
Div = apr + ar / rho + I * nn * br / rho + I * k * cr
divB0 = sp.diff(rho * Br, rho) / rho + sp.diff(Bz, z)
curlB0 = sp.Matrix([sp.diff(Br, z) - sp.diff(Bz, rho), sp.diff(rho * Bp, rho) / rho])
check("C: B0 divergence-free", divB0)
check("C: B0 curl-free (phi, z components; rho component trivially 0)", curlB0)
sol = sp.solve([E_p, E_z, Div], [apr, bpr, cpr], dict=True)
assert len(sol) == 1, sol
sol = {kk: sp.cancel(v) for kk, v in sol[0].items()}
Mrow = lambda expr: sp.Matrix([[sp.cancel(sp.diff(expr, v)) for v in (ar, br, cr)]])
C1 = Mrow(sp.cancel(E_r.subs(sol)))
Mode = sp.Matrix([[sp.cancel(sp.diff(sol[d], v)) for v in (ar, br, cr)] for d in (apr, bpr, cpr)])
print("C: constraint row C1 =", C1, flush=True)


check("C: eps*C1 -> (2/(beta rho^2))(-1, -i n, 0) as eps -> 0 (the toroidal S_phiphi)",
      (eps * C1).applyfunc(lambda e: sp.limit(e, eps, 0))
      - sp.Matrix([[-2 / (beta * rho**2), -2 * I * nn / (beta * rho**2), 0]]))


def compat(sub):
    """Eliminate c by C1, then return the 2x2 compatibility determinant (numerator, denominator)."""
    C1s = C1.subs(sub).applyfunc(sp.cancel)
    Ms = Mode.subs(sub).applyfunc(sp.cancel)
    la = sp.cancel(-C1s[0] / C1s[2])
    lb = sp.cancel(-C1s[1] / C1s[2])
    ell = sp.Matrix([[la, lb]])
    Mt = (Ms[:2, :2] + Ms[:2, 2] * ell).applyfunc(sp.cancel)      # (a,b)' = Mt (a,b)
    C2 = (Ms[2, :2] + Ms[2, 2] * ell - sp.diff(ell, rho) - ell * Mt).applyfunc(sp.cancel)
    C3 = (sp.diff(C2, rho) + C2 * Mt).applyfunc(sp.cancel)
    d2 = sp.cancel(C2[0] * C3[1] - C2[1] * C3[0])
    nu, de = sp.fraction(sp.together(d2))
    return sp.expand(nu), sp.factor(de)


for sub in ({beta: 1, gam: 0},):     # gamma != 0 together with beta != 0 did not finish in 580 s
    nu, de = compat(sub)
    print(f"C: {sub}: denominator =", de, flush=True)
    Pe = sp.Poly(nu, eps)
    low = min(mm[0] for mm in Pe.monoms())
    print(f"C: {sub}: numerator eps-degree {Pe.degree()}, lowest eps power {low}", flush=True)
    print(f"C: {sub}: lowest eps coefficient =", sp.factor(Pe.coeff_monomial(eps**low)), flush=True)
    Pr = sp.Poly(nu, rho)
    print(f"C: {sub}: numerator as polynomial in rho, coefficients factored:", flush=True)
    for mono, cf in zip(Pr.monoms(), Pr.coeffs()):
        print(f"      rho^{mono[0]}:", sp.factor(cf), flush=True)
    # imaginary part for real eps, n, k, rho: only the rho^2 coefficient is complex
    er, nr, kr = sp.symbols("e_r n_r k_r", real=True)
    nu_real = nu.subs({eps: er, nn: nr, k: kr})
    check("C: Im(numerator) = -4 eps n k^2 (1+eps^2)(1-eps^2) rho^2 for real eps, n, k",
          sp.im(sp.expand(nu_real)) + 4 * er * nr * kr**2 * (1 + er**2) * (1 - er**2) * rho**2)

# k = 0 is excluded by the elimination above (C1[2] is proportional to k).  There c decouples:
# a field-aligned vertical displacement solves the whole local system for every n.
cfun = sp.Function("cf")
eb = sp.symbols("e_b", positive=True)
Wstream = sp.exp(-I * nn * sp.log(rho) / eb)      # rho^(-i n/eps), beta = 1, gamma = 0
E_list = [E_r, E_p, E_z, Div]
subs_stream = {ar: 0, br: 0, cr: Wstream, apr: 0, bpr: 0, cpr: sp.diff(Wstream, rho), k: 0,
               eps: eb, beta: 1, gam: 0}
check("C: k=0 stream W = rho^(-i n/eps) e^{i n phi} e_z solves S(B0,.)=0 and div W=0 for every n",
      sp.Matrix([sp.simplify(e.subs(subs_stream)) for e in E_list]))
print("ALL PASS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
