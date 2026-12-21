"""M290 (A2): the force identity for B' = a(Psi) B + beta(Psi) u/|u|^2, checked with certified jets.

Claims (result.md, A2):
 (1) J = curl B = lam B + mu u for a QS pair;
 (2) w = u/|u|^2: curl w = eps B + kap u, eps = e/|u|^2, where h_u(u,.) = L_u u^flat = e dPsi (when u(|u|^2) = 0);
 (3) J' x B' = Pi grad Psi, Pi = -a^2 mu - a a'|B|^2 - a beta kap
                                 + [a lam beta - a' beta C + eps beta^2 - beta'(a C + beta)]/|u|^2;
 (4) u = K Killing (helical K = d_z + q d_th, B x K = grad psi): lam_K = -I', mu_K = div(grad psi/k) + tau I + I I'/k,
     curl(K/k) = tau K with tau = 2q/k^2, k = |K|^2 (generalized Grad-Shafranov operator).
Test field: helically symmetric B = (K x grad psi + I(psi) K)/k with psi = r^2 (1 + d2 cos 2xi) + d3 r^3 cos 3xi,
xi = th - q z; u = f(psi) K with f' != 0 (u not Killing); polynomial a, beta, I, f.
"""
import sys
sys.path.insert(0, 'swarm/M290/code')
from jets import *


def cross(A, B):
    return [A[1] * B[2] - A[2] * B[1], A[2] * B[0] - A[0] * B[2], A[0] * B[1] - A[1] * B[0]]


def dot(A, B):
    return A[0] * B[0] + A[1] * B[1] + A[2] * B[2]


def curl(B, P):
    Br, Bt, Bz = B
    return [P.rinv * Bz.d(1) - Bt.d(2), Br.d(2) - Bz.d(0), P.rinv * ((P.r * Bt).d(0) - Br.d(1))]


def div(B, P):
    return P.rinv * (P.r * B[0]).d(0) + P.rinv * B[1].d(1) + B[2].d(2)


def grad(f, P):
    return [f.d(0), P.rinv * f.d(1), f.d(2)]


def poly(cs, t):
    out = Jet.const(0, t.order)
    pw = Jet.const(1, t.order)
    for c in cs:
        out = out + pw * acb(c)
        pw = pw * t
    return out


def dpoly(cs):
    return [i * cs[i] for i in range(1, len(cs))]


def v(j):
    return j.val()


q = arb(2) / 3
Icoef = [1, arb(1) / 3, arb(1) / 7]
fcoef = [1, arb(1) / 2, arb(1) / 5]
acoef = [arb(3) / 2, arb(1) / 4, arb(1) / 3]
bcoef = [arb(1) / 2, -arb(1) / 5, 0, arb(1) / 2]

for pt in [(0.3, -0.4, 0.4), (0.37, 1.3, -1.2), (0.2, 2.2, 2.3)]:
    P = Point(*[arb(str(x)) for x in pt], order=4)
    n = 6
    Rr = radial([P.r0, 1], n)
    r2 = Rr * Rr
    c2 = (angular(2, -2 * q, P.th0, P.z0, n) + angular(-2, 2 * q, P.th0, P.z0, n)) * acb(0.5)
    c3 = (angular(3, -3 * q, P.th0, P.z0, n) + angular(-3, 3 * q, P.th0, P.z0, n)) * acb(0.5)
    psi = r2 * (1 + c2 * acb(arb(1) / 4)) + r2 * Rr * c3 * acb(arb(1) / 6)
    one = Jet.const(1, n)
    K = [Jet.const(0, n), Rr * acb(q), one]
    k = dot(K, K)
    kinv = k.inv()
    gp = grad(psi, P)
    I_ = poly(Icoef, psi)
    B = [(a + I_ * b) * kinv for a, b in zip(cross(K, gp), K)]
    f_ = poly(fcoef, psi)
    finv = f_.inv()
    u = [f_ * c for c in K]
    gPsi = [f_ * c for c in gp]
    J = curl(B, P)
    u2 = dot(u, u)
    u2inv = u2.inv()
    w = [c * u2inv for c in u]
    Bsq = dot(B, B)
    C = dot(B, u)
    nn = dot(gPsi, gPsi)

    def span_coeffs(V):
        lam = dot(cross(V, u), gPsi) * nn.inv()
        mu = dot(cross(B, V), gPsi) * nn.inv()
        res = max(abs(v(V[i] - lam * B[i] - mu * u[i])).upper() for i in range(3))
        return lam, mu, res

    lam, mu, r1 = span_coeffs(J)
    cw = curl(w, P)
    eps, kap, r2_ = span_coeffs(cw)
    eta = [a + b for a, b in zip(cross(curl(u, P), u), grad(u2, P))]   # L_u u^flat as a vector
    e = dot(eta, gPsi) * nn.inv()
    eta_perp = max(abs(v(eta[i] - e * gPsi[i])).upper() for i in range(3))
    a_ = poly(acoef, psi)
    be = poly(bcoef, psi)
    ap = poly(dpoly(acoef), psi) * finv       # d/dPsi = (1/f) d/dpsi
    bp = poly(dpoly(bcoef), psi) * finv
    Bp = [a_ * B[i] + be * w[i] for i in range(3)]
    Jp = curl(Bp, P)
    Fp = cross(Jp, Bp)
    Pi = dot(Fp, gPsi) * nn.inv()
    Fperp = max(abs(v(Fp[i] - Pi * gPsi[i])).upper() for i in range(3))
    Pi_f = (-(a_ * a_) * mu - a_ * ap * Bsq - a_ * be * kap
            + (a_ * lam * be - ap * be * C + eps * be * be - bp * (a_ * C + be)) * u2inv)
    print('point', pt)
    print('  checks: u(|u|^2)=%.1e u(|B|^2)=%.1e divB=%.1e divu=%.1e |Bxu-gradPsi|=%.1e' % (
        float(abs(v(dot(u, grad(u2, P)))).upper()), float(abs(v(dot(u, grad(Bsq, P)))).upper()),
        float(abs(v(div(B, P))).upper()), float(abs(v(div(u, P))).upper()),
        float(max(abs(v(a - b)).upper() for a, b in zip(cross(B, u), gPsi)))))
    print('  (1) |J - lam B - mu u| <= %.1e' % float(r1))
    print('  (2) |curl w - eps B - kap u| <= %.1e ; |eta - e gradPsi| <= %.1e ; |eps - e/|u|^2| <= %.1e ; e = %s' % (
        float(r2_), float(eta_perp), float(abs(v(eps - e * u2inv)).upper()), v(e).real.str(8)))
    print('  (3) |J\'xB\' - Pi gradPsi| <= %.1e ; Pi = %s ; |Pi_formula - Pi| <= %.1e' % (
        float(Fperp), v(Pi).real.str(10), float(abs(v(Pi_f - Pi)).upper())))
    # (4) Killing normalisation: u = K, flux psi
    lamK = dot(cross(J, K), gp) * dot(gp, gp).inv()
    muK = dot(cross(B, J), gp) * dot(gp, gp).inv()
    tau = 2 * q * kinv * kinv
    cK = curl([c * kinv for c in K], P)
    Ip = poly(dpoly(Icoef), psi)
    gpk = [c * kinv for c in gp]
    muK_f = div(gpk, P) + tau * I_ + I_ * Ip * kinv
    print('  (4) |curl(K/k) - tau K| <= %.1e ; |lam_K + I\'| <= %.1e ; |mu_K - GS formula| <= %.1e ; |BxK - grad psi| <= %.1e' % (
        float(max(abs(v(cK[i] - tau * K[i])).upper() for i in range(3))), float(abs(v(lamK + Ip)).upper()),
        float(abs(v(muK - muK_f)).upper()),
        float(max(abs(v(a - b)).upper() for a, b in zip(cross(B, K), gp)))))
