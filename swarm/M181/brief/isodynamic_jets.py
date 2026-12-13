"""M181 brief, first test: can an axisymmetric (rotational) side be isodynamic to high or infinite
transverse order at one regular torus?

Setting (derived in swarm/M181/BRIEF_NOTES.md, section "First test"): Grad-Shafranov in (rho, Z),
    psi_rr + psi_ZZ - psi_r/rho = -rho^2 p'(psi) - A A'(psi),
with |B|^2 = F = (|grad psi|^2 + A^2)/rho^2.  If F = Phi(psi) on a neighbourhood (or to infinite
order at one level), then with Pi = p + Phi/2 and x = rho^2
    psi_r = rho*(K(psi) - x*Pi'(psi)/2)                       (first integral: GS + eikonal)
    psi_Z^2 = c(x) = -(P^2/4) x^3 + K P x^2 + (Phi - K^2) x - a,   P = Pi', a = A^2,
and integrability of grad psi gives three profile ODEs (coefficients of x^2, x, 1)
    (E2) Phi P' = P Phi'/2 + 3 P^2/2
    (E1) 2 Phi K' - K Phi' + a P' - a' P/2 - 4 K P = 0
    (E0) a K' - a' K/2 + Phi - K^2 = 0
plus closure of every level curve (up-down symmetric about one horizontal line):
    I = K E0 - (P/2) E1 = 0,   E_k = int_{x-}^{x+} x^k dx / sqrt(c(x)).
Part 1 checks (E0)-(E2) symbolically from GS and the eikonal equation.
Part 2 finds closed level curves (order-one isodynamic tori) with a = A^2 = 1, Phi = 1.
Part 3 computes dI/dpsi = alpha*Phi' + beta along the ODE.  Observed: alpha = beta = 0 (also off the
closure set): I is a first integral of (E0)-(E2), because by integrability d(f/g)/dpsi = -d(1/g)/drho,
whose finite-part integral between the simple roots vanishes.  Hence Phi(psi) stays FREE and closure of
one level curve propagates to all of them.
Part 4 integrates (E0)-(E2) with an arbitrary Phi' (here Phi' = PHI1), rebuilds psi from its level
curves and checks GS and F = Phi(psi) by finite differences, as an independent numerical check.
Exit 3 if a stage cannot be completed.
"""
import sys
import mpmath as mp
import sympy as sp

mp.mp.dps = 25
PHI1 = mp.mpf('0.3')


def part1():
    r, psi = sp.symbols('rho psi', positive=True)
    Phi, a, P, K, Pd = (sp.Function(n)(psi) for n in ('Phi', 'a', 'P', 'K', 'p_prime'))
    x = r**2
    f = r * (K - x * P / 2)                     # psi_rho as a function of (rho, psi)
    g2 = x * Phi - a - f**2                     # psi_Z^2
    # GS with eikonal: f_r + f f_psi + g g_psi - f/r = -r^2 p' - (a)'/2, with g g_psi = (x Phi' - a')/2 - f f_psi
    gs = sp.diff(f, r) + (x * sp.diff(Phi, psi) - sp.diff(a, psi)) / 2 - f / r + r**2 * Pd + sp.diff(a, psi) / 2
    gs = sp.simplify(gs.subs(Pd, P - sp.diff(Phi, psi) / 2))   # Pi' = p' + Phi'/2
    # integrability f_psi g = g_r + g_psi f  <=>  2 g^2 f_psi - f (g^2)_psi - (g^2)_r = 0
    comp = sp.expand((2 * g2 * sp.diff(f, psi) - f * sp.diff(g2, psi) - sp.diff(g2, r)) / (2 * r))
    poly = sp.Poly(sp.expand(comp), r)
    E2 = Phi * sp.diff(P, psi) - P * sp.diff(Phi, psi) / 2 - sp.Rational(3, 2) * P**2
    E1 = 2 * Phi * sp.diff(K, psi) - K * sp.diff(Phi, psi) + a * sp.diff(P, psi) - sp.diff(a, psi) * P / 2 - 4 * K * P
    E0 = a * sp.diff(K, psi) - sp.diff(a, psi) * K / 2 + Phi - K**2
    c4, c2, c0 = poly.coeff_monomial(r**4), poly.coeff_monomial(r**2), poly.coeff_monomial(1)
    ratios = [sp.simplify(c4 / E2), sp.simplify(c2 / E1), sp.simplify(c0 / E0)]
    ok = (sp.simplify(gs) == 0 and all(q.is_number and q != 0 for q in ratios)
          and sp.simplify(comp - (c4 * r**4 + c2 * r**2 + c0)) == 0 and poly.degree() == 4)
    print("Part 1: GS residual of the first integral:", sp.simplify(gs))
    print("Part 1: integrability / 2rho = %s*E2 rho^4 + %s*E1 rho^2 + %s*E0 :" % tuple(ratios), ok)
    return ok


def roots(Phi, a, P, K):
    cs = [-(P**2) / 4, K * P, Phi - K**2, -a]
    rs = mp.polyroots(cs, maxsteps=200, extraprec=60)
    if any(abs(mp.im(z)) > mp.mpf(10)**-20 for z in rs):
        return None
    rs = sorted(mp.re(z) for z in rs)
    if not (rs[0] < 0 < rs[1] < rs[2]):
        return None
    return rs  # x3 < 0 < x- < x+


def Ek(Phi, a, P, K, k, rs=None):
    rs = rs or roots(Phi, a, P, K)
    x3, xm, xp = rs
    h = lambda t: (xm + (xp - xm) * (1 - mp.cos(t)) / 2)
    return 2 / abs(P) * mp.quad(lambda t: h(t)**k / mp.sqrt(h(t) - x3), [0, mp.pi])


def closure(Phi, a, P, K):
    rs = roots(Phi, a, P, K)
    if rs is None:
        return None
    return K * Ek(Phi, a, P, K, 0, rs) - P / 2 * Ek(Phi, a, P, K, 1, rs)


def rhs(Phi, a, P, K, phi1):
    """(a', P', K') from (E0)-(E2) given Phi' = phi1."""
    Pp = (P * phi1 / 2 + 3 * P**2 / 2) / Phi
    Kp = (K * phi1 - a * Pp + P * (Phi - K**2) / K + 4 * K * P) / (2 * Phi - a * P / K)
    ap = 2 * (a * Kp + Phi - K**2) / K
    return ap, Pp, Kp


def gradI(Phi, a, P, K):
    return [mp.diff(lambda u: closure(u, a, P, K), Phi), mp.diff(lambda u: closure(Phi, u, P, K), a),
            mp.diff(lambda u: closure(Phi, a, u, K), P), mp.diff(lambda u: closure(Phi, a, P, u), K)]


def alpha_beta(Phi, a, P, K):
    """dI/dpsi = alpha*Phi' + beta along (E0)-(E2)."""
    gI = gradI(Phi, a, P, K)
    vals = []
    for phi1 in (0, 1):
        ap, Pp, Kp = rhs(Phi, a, P, K, phi1)
        vals.append(gI[0] * phi1 + gI[1] * ap + gI[2] * Pp + gI[3] * Kp)
    return vals[1] - vals[0], vals[0]


def part2_3():
    Phi, a = mp.mpf(1), mp.mpf(1)
    found = []
    # scan P (= Pi') for each K, find sign changes of the closure integral
    # (K, P) -> (-K, -P) reverses the sign of I (orientation of psi); scan K > 0 only
    for K in [mp.mpf(s) / 10 for s in range(1, 31)]:
        prev = None
        for j in range(1, 400):
            P = mp.mpf(j) / 100
            I = closure(Phi, a, P, K)
            if I is not None and prev is not None and prev[1] is not None and mp.sign(I) != mp.sign(prev[1]):
                try:
                    Pz = mp.findroot(lambda u: closure(Phi, a, u, K), (prev[0], P), solver='anderson')
                except Exception:
                    Pz = None
                if Pz is not None and closure(Phi, a, Pz, K) is not None:
                    found.append((K, Pz))
            prev = (P, I)
    print("Part 2: closed order-one isodynamic meridians (Phi=1, A^2=1): %d found on the K grid" % len(found))
    if not found:
        return None
    for K, P in found[::max(1, len(found) // 8)]:
        rs = roots(Phi, a, P, K)
        alpha, beta = alpha_beta(Phi, a, P, K)
        print("  K=%s  P=%s  x-=%s x+=%s  x*=2K/P=%s  alpha=%s  beta=%s" % tuple(
            mp.nstr(v, 8) for v in (K, P, rs[1], rs[2], 2 * K / P, alpha, beta)))
    print("Part 3: off the closure set (I != 0), dI/dpsi for Phi' = 0 and Phi' = 1:")
    for K, P in [(mp.mpf(1), mp.mpf('0.2')), (mp.mpf(2), mp.mpf('0.5')), (mp.mpf('1.5'), mp.mpf('1.0'))]:
        al, be = alpha_beta(Phi, a, P, K)
        print("  K=%s P=%s  I=%s  alpha=%s beta=%s" % tuple(mp.nstr(v, 6) for v in (K, P, closure(Phi, a, P, K), al, be)))
    return found


def part4(K0, P0):
    """Integrate (Phi, a, P, K) in psi with Phi' chosen to keep I = 0 (RK4), rebuild psi from its level
    curves, and check GS and F = Phi(psi) by finite differences."""
    def field(y):
        Phi, a, P, K = y
        phi1 = PHI1                      # free profile: any choice keeps the closure (Part 3)
        ap, Pp, Kp = rhs(Phi, a, P, K, phi1)
        return [phi1, ap, Pp, Kp]

    def rk4(y, h):
        k1 = field(y)
        k2 = field([u + h / 2 * v for u, v in zip(y, k1)])
        k3 = field([u + h / 2 * v for u, v in zip(y, k2)])
        k4 = field([u + h * v for u, v in zip(y, k3)])
        return [u + h / 6 * (p + 2 * q + 2 * r + w) for u, p, q, r, w in zip(y, k1, k2, k3, k4)]

    y0 = [mp.mpf(1), mp.mpf(1), P0, K0]
    traj = {0: y0}
    for sgn in (1, -1):
        y = y0
        for n in range(1, 5):
            y = rk4(y, sgn * mp.mpf('0.01'))
            traj[sgn * n] = y
    for n in sorted(traj):
        y = traj[n]
        print("Part 4: psi-psi0=%5.2f  Phi=%s a=%s P=%s K=%s  closure I=%s" % (
            n / 100, *(mp.nstr(v, 10) for v in y), mp.nstr(closure(*y), 3)))

    cache = {}
    def sol(s):
        if s not in cache:
            y, m = y0, 4
            for _ in range(m):
                y = rk4(y, s / m)
            cache[s] = y
        return cache[s]

    def Zup(rho, s):
        Phi, a, P, K = sol(s)
        x3, xm, xp = roots(Phi, a, P, K)
        # rho^2 = x = xm + u^2, d rho = u du / rho, g = (|P|/2) u sqrt((x - x3)(xp - x)): no singularity at rho-
        U = mp.sqrt(rho**2 - xm)
        return -mp.quad(lambda u: (K - (xm + u**2) * P / 2)
                        / (abs(P) / 2 * mp.sqrt((xm + u**2 - x3) * (xp - xm - u**2))), [0, U])

    rs0 = roots(*y0)
    rho0 = mp.sqrt(rs0[1] + (rs0[2] - rs0[1]) * mp.mpf('0.3'))
    Z0 = Zup(rho0, mp.mpf(0))
    def psi_of(rho, Z):
        # safeguarded secant on a bracket (Zup is monotone in psi near the chosen point)
        lo, hi = mp.mpf('-0.01'), mp.mpf('0.01')
        flo, fhi = Zup(rho, lo) - Z, Zup(rho, hi) - Z
        if mp.sign(flo) == mp.sign(fhi):
            raise RuntimeError("root not bracketed")
        for _ in range(200):
            mid = hi - fhi * (hi - lo) / (fhi - flo)
            if not (min(lo, hi) < mid < max(lo, hi)):
                mid = (lo + hi) / 2
            fm = Zup(rho, mid) - Z
            if abs(fm) < mp.mpf(10)**-22 or abs(hi - lo) < mp.mpf(10)**-22:
                return mid
            if mp.sign(fm) == mp.sign(flo):
                lo, flo = mid, fm
            else:
                hi, fhi = mid, fm
        raise RuntimeError("no convergence")
    for hh in (mp.mpf(10)**-3, mp.mpf(10)**-3 / 2, mp.mpf(10)**-3 / 4):
        v = {}
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if abs(i) + abs(j) <= 1:
                    v[i, j] = psi_of(rho0 + i * hh, Z0 + j * hh)
        pr = (v[1, 0] - v[-1, 0]) / (2 * hh)
        pz = (v[0, 1] - v[0, -1]) / (2 * hh)
        prr = (v[1, 0] - 2 * v[0, 0] + v[-1, 0]) / hh**2
        pzz = (v[0, 1] - 2 * v[0, 0] + v[0, -1]) / hh**2
        s0 = v[0, 0]
        Phi, a, P, K = sol(s0)
        phi1, ap, Pp, Kp = field(sol(s0))
        pprime = P - phi1 / 2                     # p' = Pi' - Phi'/2
        gs = prr + pzz - pr / rho0 + rho0**2 * pprime + ap / 2      # A A' = a'/2
        F = (pr**2 + pz**2 + a) / rho0**2
        scale = abs(prr) + abs(pzz) + abs(pr / rho0)
        print("Part 4: FD check at rho=%s Z=%s (psi=%s, h=%s): GS residual=%s (terms ~%s), F-Phi(psi)=%s" % tuple(
            mp.nstr(t, 6) for t in (rho0, Z0, s0, hh, gs, scale, F - Phi)))
        print("Part 4: profiles there: p'=%s  A A'=%s  Phi'=%s" % tuple(mp.nstr(t, 8) for t in (pprime, ap / 2, phi1)))
    return gs, F - Phi


def main():
    if not part1():
        print("Part 1 failed: profile ODEs do not match the integrability condition"); sys.exit(3)
    found = part2_3()
    if not found:
        print("No closed order-one meridian found on the grid; stopping"); sys.exit(3)
    K0, P0 = found[len(found) // 2]
    part4(K0, P0)


if __name__ == '__main__':
    main()
