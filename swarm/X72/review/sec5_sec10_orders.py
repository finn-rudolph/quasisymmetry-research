"""Referee checks (X72), the two expansion checks that need care with expression size.

(a) Sec. 5 witness Phi = phi + eps R z cos(phi): the three-form D = dH^d(LH)^d(L2H) at order eps^2 is
    -32 z R^-11 dR^dphi^dz; orders 0 and 1 vanish. Coefficients are extracted order by order from the series of
    H, LH, L2H (each truncated in eps), and the full nonlinear D is evaluated at (R, phi, z) = (2, 0, 1).
(b) Sec. 10 case B with l = 1, k = 2: B = grad phi + t (T1 e_phi + P) + t^2 (Q + grad h). The t^3 coefficient of D
    equals dH0 ^ dK_1 ^ d(L0 (-2R^-3 h_R + 2R^-4 h_phiphi)), K_1 = -2 R^-3 P_R.
Run: SW_CORES=8-11 swarm/sw run X72 swarm/X72/review/sec5_sec10_orders.py
"""
import sys
import sympy as sp

R = sp.Symbol('R', positive=True)
ph, z, eps, t = sp.symbols('phi z epsilon t', real=True)
fails = []


def check(name, expr):
    e = sp.simplify(sp.expand(expr))
    ok = (e == 0)
    print(f"{'OK ' if ok else 'FAIL'} {name}" + ("" if ok else f": residual {e}"), flush=True)
    if not ok:
        fails.append(name)


def grad_phys(f):
    return (sp.diff(f, R), sp.diff(f, ph) / R, sp.diff(f, z))


def Bdot(B, f):
    g = grad_phys(f)
    return sp.expand(sum(B[i] * g[i] for i in range(3)))


def jac3(f, g, h):
    M = sp.Matrix([[sp.diff(q, v) for v in (R, ph, z)] for q in (f, g, h)])
    return M.det(method='berkowitz')


def coeffs(f, var, N):
    """Taylor coefficients f_0..f_N in var of a polynomial-in-var expression"""
    f = sp.expand(f)
    return [f.coeff(var, i) for i in range(N + 1)]


def series_coeffs(f, var, N):
    return [sp.expand(sp.diff(f, var, i).subs(var, 0) / sp.factorial(i)) for i in range(N + 1)]


def order_coeff(Hc, Kc, Jc, N):
    return sp.expand(sum(jac3(Hc[a], Kc[b], Jc[N - a - b]) for a in range(N + 1) for b in range(N + 1 - a)))


# ------------------------------------------------------------------ (a) Sec. 5 witness
chi = ph + eps * R * z * sp.cos(ph)
B = grad_phys(chi)
H = sp.expand(sum(c**2 for c in B))          # polynomial in eps
LH = Bdot(B, H)
L2H = Bdot(B, LH)
Hc, Kc, Jc = coeffs(H, eps, 2), coeffs(LH, eps, 2), coeffs(L2H, eps, 2)
for N, target in ((0, 0), (1, 0), (2, -32 * z * R**-11)):
    check(f"Sec 5: order eps^{N} of D is {target}", order_coeff(Hc, Kc, Jc, N) - target)
Dfull = jac3(H, LH, L2H)
for e in (sp.Rational(1, 100), sp.Rational(-1, 1000)):
    val = Dfull.subs({R: 2, ph: 0, z: 1, eps: e})
    val = sp.nsimplify(val)
    pred = -32 * e**2 / 2**11
    print(f"     Sec 5: full nonlinear D(2,0,1) at eps={e}: {sp.N(val, 12)}; leading term {sp.N(pred, 12)};"
          f" ratio {sp.N(val / pred, 10)}", flush=True)

# ------------------------------------------------------------------ (b) Sec. 10 case B, l = 1, k = 2
T1 = sp.Function('T1')(R, z)
PR, Pz = sp.Function('PR')(R, z), sp.Function('Pz')(R, z)
QR, Qp, Qz = [sp.Function(s)(R, z) for s in ('QR', 'Qp', 'Qz')]
h = sp.Function('h')(R, ph, z)
gh = grad_phys(h)
Bt = (t * PR + t**2 * (QR + gh[0]), 1 / R + t * T1 + t**2 * (Qp + gh[1]), t * Pz + t**2 * (Qz + gh[2]))
trunc = lambda f, N: sp.expand(sum(sp.expand(f).coeff(t, i) * t**i for i in range(N + 1)))
Ht = trunc(sum(c**2 for c in Bt), 3)
LHt = trunc(Bdot(Bt, Ht), 3)
L2Ht = trunc(Bdot(Bt, LHt), 3)
Hc, Kc, Jc = coeffs(Ht, t, 3), coeffs(LHt, t, 3), coeffs(L2Ht, t, 3)
H0 = R**-2
L0 = lambda f: sp.diff(f, ph) / R**2
check("Sec 10: H_0 = R^-2, K_0 = 0, J2_0 = J2_1 = 0", sp.Abs(Hc[0] - H0) + sp.Abs(Kc[0]) + sp.Abs(Jc[0]) + sp.Abs(Jc[1]))
check("Sec 10: K_1 = -2 R^-3 P_R (axisymmetric)", Kc[1] + 2 * R**-3 * PR)
check("Sec 10: J2_2 = L0 K_2 + P.grad K_1", Jc[2] - L0(Kc[2]) - (PR * sp.diff(Kc[1], R) + Pz * sp.diff(Kc[1], z)))
check("Sec 10: non-axisymmetric part of K_2 is (16)", sp.diff(Kc[2] - (-2 * R**-3 * gh[0] + 2 * R**-4 * sp.diff(h, ph, 2)), ph))
c3 = order_coeff(Hc, Kc, Jc, 3)
pred = jac3(H0, Kc[1], L0(-2 * R**-3 * gh[0] + 2 * R**-4 * sp.diff(h, ph, 2)))
check("Sec 10: order t^3 = t^(l+k) of D is dH0^dK_l^d(L0(K_k - mean))", c3 - pred)
check("Sec 10: that term is -2R^-5 K_{l,z} (L0 X)_phi... i.e. prop. to P_R,z-derivative times X_phiphi",
      pred - (-2 * R**-3) * (-sp.diff(Kc[1], z)) * R**-2 * sp.diff(-2 * R**-3 * gh[0] + 2 * R**-4 * sp.diff(h, ph, 2), ph, 2))

print(flush=True)
if fails:
    print(f"{len(fails)} FAILED: {fails}")
    sys.exit(1)
print("all checks passed")
