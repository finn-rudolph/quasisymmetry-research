"""Referee check of formula (C_Phi) of proofs/B4.5_shear.md by an independent route.

Route: Grad-Shafranov in normal coordinates around a closed meridian, first variation of the
return angle Theta(eps) = oint_{psi=eps} A(psi) / (rho |grad psi|) dl, all geometry computed
numerically from the curve. It does not use the lane's facts (F1)-(F3), its normal force
balance (N) or Lemma T.

1. sympy: for B = (psi_z/rho, A(psi)/rho, -psi_rho/rho) (cylindrical) the force balance
   (curl B) x B - grad p(psi) equals -(Dstar psi + x p' + A A') grad psi / x, so the GS
   equation is Dstar psi = -x p' - A A' with Dstar psi = psi_rr - psi_r/rho + psi_zz.
2. The meridian: the cubic-family curve rho^2 = m(1 + e cos t), dz/dt from psi_rho = rho U0,
   psi_z^2 = c, closed by the closure root v(e) (found here from the height z(pi) = 0).
   Checked numerically: (a) N = grad psi/|grad psi| with psi_rho = rho U0 is the geometric
   normal of the curve; (b) X F is constant along the curve for every p' (order >= 2), with
   value 2 (P0 - p'), which is the order-two condition.
3. For data (A0 = sqrt(a), A', p') with Phi0 = 1: psi_NN = Dstar psi + psi_rho/rho + k G
   (k the signed curvature, nabla_T T = k N), and
     Theta'(0) = oint [ A'/(rho G) - (A/(rho G)) (N_rho/(rho G) + psi_NN/G^2 + k/G) ] dl.
   Compared with (C_Phi): (A' - Phi1 A/2) I1 + A (a P0 - 2 K0) I2, Phi1 = 2 (P0 - p').
4. The zero-shear value of A' at order two (p' = P0) and on the shell (from (B')).
Numerical, mpmath 30 digits.
"""
import sys
import sympy as sp
from mpmath import mp, mpf, quad, sqrt, cos, sin, pi, findroot, polyroots, diff

mp.dps = 30


def gs_check():
    r, z = sp.symbols("r z", positive=True)
    psi = sp.Function("psi")(r, z)
    Af, pf = sp.Function("A"), sp.Function("p")
    Br, Bp, Bz = sp.diff(psi, z) / r, Af(psi) / r, -sp.diff(psi, r) / r
    # curl in cylindrical coordinates for an axisymmetric field
    cr = -sp.diff(Bp, z)
    cp = sp.diff(Br, z) - sp.diff(Bz, r)
    cz = sp.diff(r * Bp, r) / r
    # (curl B) x B
    fr = cp * Bz - cz * Bp
    fp = cz * Br - cr * Bz
    fz = cr * Bp - cp * Br
    gp = sp.diff(pf(psi), r), 0, sp.diff(pf(psi), z)
    dstar = sp.diff(psi, r, 2) - sp.diff(psi, r) / r + sp.diff(psi, z, 2)
    App = sp.diff(Af(psi), r) / sp.diff(psi, r)        # A'(psi)
    ppp = sp.diff(pf(psi), r) / sp.diff(psi, r)        # p'(psi)
    lam = -(dstar + r**2 * ppp + Af(psi) * App) / r**2
    res = [sp.simplify(fr - gp[0] - lam * sp.diff(psi, r)),
           sp.simplify(fp),
           sp.simplify(fz - gp[2] - lam * sp.diff(psi, z))]
    assert all(e == 0 for e in res), res
    print("ok: (curl B) x B - grad p = -(Dstar psi + x p' + A A') grad psi / x")


def shape(e, v, m):
    L = 1 / sqrt(e * e + v + v * v / 4)
    return L * (1 - v / 2), 2 * L / m, m * L * L * v * (1 - e * e)


def zdot(t, e, v, m):
    u = 1 + e * cos(t)
    return sqrt(m) / 2 * (1 - v / 2 - u) / sqrt(u + v)


def height_change(e, v, m):
    return quad(lambda t: zdot(t, e, v, m), [0, pi])


def closure(e, m):
    return findroot(lambda v: height_change(e, v, m), e * e / 2 + mpf(1) / 1000)


def run(e, m, cases):
    v = closure(e, m)
    K, P, a = shape(e, v, m)
    A = sqrt(a)
    rho = lambda t: sqrt(m * (1 + e * cos(t)))
    zt = lambda t: quad(lambda s: zdot(s, e, v, m), [0, t])
    # derivatives of the upper arc, t in (0, pi)
    rp = lambda t: diff(rho, t)
    rpp = lambda t: diff(rho, t, 2)
    zp = lambda t: zdot(t, e, v, m)
    zpp = lambda t: diff(lambda s: zdot(s, e, v, m), t)
    worst_geom = mpf(0)
    xf_vals = {}

    def geom(t):
        x = rho(t) ** 2
        sp_ = sqrt(rp(t) ** 2 + zp(t) ** 2)
        T = (rp(t) / sp_, zp(t) / sp_)
        n_left = (-T[1], T[0])
        # psi_rho = rho U0 fixes the side on which psi increases
        U0 = K - P * x / 2
        G = sqrt(x - a)
        Nr_target = rho(t) * U0 / G
        sgn = 1 if n_left[0] * Nr_target >= 0 else -1
        N = (sgn * n_left[0], sgn * n_left[1])
        # signed curvature: nabla_T T = k N
        kl = (rp(t) * zpp(t) - zp(t) * rpp(t)) / sp_ ** 3   # w.r.t. n_left
        k = sgn * kl
        return x, sp_, N, k, G, U0, Nr_target

    for t in [pi / 7, pi / 3, pi / 2, 2 * pi / 3, 6 * pi / 7]:
        x, sp_, N, k, G, U0, Nr_target = geom(t)
        worst_geom = max(worst_geom, abs(N[0] - Nr_target))
        # |N_z| should be sqrt(c)/G
        c = x - a - x * U0 ** 2
        worst_geom = max(worst_geom, abs(abs(N[1]) - sqrt(c) / G))
        # order two: X F = -2 p' + (2/x)(psi_rho/rho + k G - rho N_rho/G); its p'-free part / 2
        q = (G * N[0] / rho(t) + k * G - rho(t) * N[0] / G) / x
        xf_vals[float(t)] = q
    qs = list(xf_vals.values())
    spread = max(abs(q - P) for q in qs)

    def integrand(t, A1, pp):
        x, sp_, N, k, G, U0, _ = geom(t)
        r = rho(t)
        psi_nn = -x * pp - A * A1 + G * N[0] / r + k * G
        return (A1 / (r * G) - (A / (r * G)) * (N[0] / (r * G) + psi_nn / G ** 2 + k / G)) * sp_

    def cubic_int(num):
        roots = sorted(polyroots([-P * P / 4, K * P, 1 - K * K, -a], maxsteps=200, extraprec=200),
                       key=lambda w: w.real)
        x0, xm, xp = [w.real for w in roots]
        mid, half = (xm + xp) / 2, (xp - xm) / 2
        f = lambda s: num(mid + half * cos(s)) / ((P / 2) * sqrt(mid + half * cos(s) - x0))
        return quad(f, [0, pi / 2, pi])

    I1 = cubic_int(lambda x: 1 / (x - a))
    I2 = cubic_int(lambda x: 1 / (x - a) ** 2)
    print(f"e={float(e):.2f} m={float(m)} v={float(v):.8f} K={float(K):.6f} P={float(P):.6f} a={float(a):.6f}"
          f"  z(pi)={float(height_change(e, v, m)):.1e}")
    print(f"   geometry: |N - grad psi/G| <= {float(worst_geom):.1e};  (X F + 2p')/2 - P0 spread {float(spread):.1e}")
    worst = mpf(0)
    for A1, pp in cases(K, P, a, A, I1, I2):
        direct = 2 * quad(lambda t: integrand(t, A1, pp), [0, pi / 2, pi])
        Phi1 = 2 * (P - pp)
        formula = (A1 - Phi1 * A / 2) * I1 + A * (a * P - 2 * K) * I2
        worst = max(worst, abs(direct - formula) / max(1, abs(formula)))
        print(f"   A'={float(A1):+.6f} p'={float(pp):+.6f}: direct {float(direct):+.12f}  (C_Phi) {float(formula):+.12f}"
              f"  diff {float(abs(direct - formula)):.1e}")
    return worst, worst_geom, spread


def cases(K, P, a, A, I1, I2):
    shell = (4 * K * K - 4 - 8 * a * K * P + 3 * a * a * P * P) / (a * P - 2 * K) / (2 * A)
    zero = A * (2 * K - a * P) * I2 / I1
    return [(shell, P), (zero, P), (mpf(0), P), (mpf(1), P / 3), (mpf(-2), 2 * P + 1)]


def main():
    gs_check()
    worst = mpf(0)
    for e, m in [(mpf(1) / 10, mpf(1)), (mpf(1) / 2, mpf(1)), (mpf(1) / 2, mpf(3)), (mpf(9) / 10, mpf(1))]:
        w, g, s = run(e, m, cases)
        worst = max(worst, w, g, s)
    print(f"largest discrepancy {float(worst):.1e}")
    if worst > mpf(10) ** -10:
        print("FAILED")
        sys.exit(1)
    print("OK: (C_Phi) equals the GS first variation of the return angle; the family curve is an order-two join")


main()
