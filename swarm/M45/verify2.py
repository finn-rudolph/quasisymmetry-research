"""M45: independent evaluation of the second-order obstruction (cross-check of secondorder.py).

Given the first-order kernel (f, g) at an exceptional torus and h from secondorder.extend, build the field
    v = e^{i k phi} [a0(tau^) + (psi - s) a1(tau^) + (psi - s)^2 a2(tau^) / 2]        (tau^ = ellipse angle)
with v = f, G v = g, G^2 v = h on the torus, and evaluate in CARTESIAN components by central differences (mpmath):
    Y = sym(Dv) B, div v on T;  d/de of Y.B, Y.K, Y.grad psi, div v;  d^2/de^2 of Y.B, Y.K   along x0 + e grad psi(x0).
Nine of the ten numbers must vanish (to the accuracy of the float64 data); the tenth, d^2/de^2 (Y.B), must equal the
obstruction r(tau) of secondorder.py (times e^{i k phi}).

Usage:  swarm/sw run M45 swarm/M45/verify2.py <s> <k> <N> [c]
"""
import sys
import numpy as np
import mpmath as mp
import sympy as sp

sys.path.insert(0, 'swarm/M45')
import secondorder as so        # noqa: E402
import regular as rg            # noqa: E402


def trig(vals):
    N = len(vals)
    co = np.fft.fft(vals) / N
    H = (N - 1) // 2
    return {n: complex(co[n % N]) for n in range(-H, H + 1)}


def tev(co, tau, d=0):
    return sum(mp.mpc(v) * (1j * n) ** d * mp.expj(n * tau) for n, v in co.items())


def main(s, kv, N, c):
    mp.mp.dps = 50
    cf = float(sp.Rational(c))
    kers, S = so.kernel_first_order(s, kv, N, c)
    f, g, sval = kers[0]
    h, r, size, first, smin, smax, pts = so.extend(s, kv, N, c, f, g)
    taus = 2 * np.pi * np.arange(N) / N
    Rv = np.array([p[0] for p in pts]); zv = np.array([p[1] for p in pts])
    sq = np.sqrt(cf)
    # geometry on the nodes (float64): G tau^, G^2 tau^, |grad psi|^2, G |grad psi|^2, by sympy lambdas
    Rs, zs = sp.symbols('R z', real=True)
    psi = (Rs ** 2 - 1) ** 2 + sp.nsimplify(c) * Rs ** 2 * zs ** 2
    pR, pz = sp.diff(psi, Rs), sp.diff(psi, zs)
    Gs = lambda e: pR * sp.diff(e, Rs) + pz * sp.diff(e, zs)
    th = sp.atan2(sp.sqrt(sp.nsimplify(c)) * Rs * zs, Rs ** 2 - 1)
    n2 = pR ** 2 + pz ** 2
    lam = lambda e: sp.lambdify((Rs, zs), e, 'numpy')
    Gt, GGt, N2, GN2 = lam(Gs(th))(Rv, zv), lam(Gs(Gs(th)))(Rv, zv), lam(n2)(Rv, zv), lam(Gs(n2))(Rv, zv)
    D = so.fourier_D(N)
    d1 = lambda arr: (D @ arr.T).T                       # d / d tau
    a0 = f
    a0p, a0pp = d1(a0), d1(d1(a0))
    a1 = (g - a0p * Gt) / N2
    a1p = d1(a1)
    a2 = (h - a0pp * Gt ** 2 - a0p * GGt - GN2 * a1 - 2 * N2 * a1p * Gt) / N2 ** 2
    ca = [[trig(a[j]) for j in range(3)] for a in (a0, a1, a2)]
    cr = trig(r)
    sm, cm = mp.mpf(s), mp.mpf(cf)
    sqm = mp.sqrt(cm)

    def geom(x):
        return mp.sqrt(x[0] ** 2 + x[1] ** 2), mp.atan2(x[1], x[0]), x[2]

    def dpsi(Rm, zm):
        return 4 * Rm * (Rm ** 2 - 1) + 2 * cm * Rm * zm ** 2, 2 * cm * Rm ** 2 * zm

    def vfield(x):
        Rm, ph, zm = geom(x)
        t = mp.atan2(sqm * Rm * zm, Rm ** 2 - 1)
        dp = (Rm ** 2 - 1) ** 2 + cm * Rm ** 2 * zm ** 2 - sm
        F = [tev(ca[0][j], t) + dp * tev(ca[1][j], t) + dp ** 2 * tev(ca[2][j], t) / 2 for j in range(3)]
        e = mp.expj(kv * ph)
        cph, sph = mp.cos(ph), mp.sin(ph)
        return [e * (F[0] * cph - F[1] * sph), e * (F[0] * sph + F[1] * cph), e * F[2]]

    def Bfield(x):
        Rm, ph, zm = geom(x)
        a, b = dpsi(Rm, zm)
        BR, BP, BZ = b / Rm, 1 / Rm, -a / Rm
        cph, sph = mp.cos(ph), mp.sin(ph)
        return mp.matrix([BR * cph - BP * sph, BR * sph + BP * cph, BZ])

    def gradpsi(x):
        Rm, ph, zm = geom(x)
        a, b = dpsi(Rm, zm)
        return mp.matrix([a * mp.cos(ph), a * mp.sin(ph), b])

    h1 = mp.mpf(10) ** -14

    def quantities(x):
        J = mp.zeros(3, 3)
        for m_ in range(3):
            xp = list(x); xm = list(x)
            xp[m_] += h1; xm[m_] -= h1
            vp, vm = vfield(xp), vfield(xm)
            for i in range(3):
                J[i, m_] = (vp[i] - vm[i]) / (2 * h1)
        Bv = Bfield(x)
        Y = (J + J.T) * Bv / 2
        Kv = mp.matrix([-x[1], x[0], 0])
        dot = lambda a_, b_: sum(a_[i] * b_[i] for i in range(3))
        return [dot(Y, Bv), dot(Y, Kv), dot(Y, gradpsi(x)), J[0, 0] + J[1, 1] + J[2, 2]]

    h2 = mp.mpf(10) ** -7
    print(f's = {s!r}, k = {kv}, N = {N}, c = {c}: first-order kernel singular value {sval:.1e}; '
          f'secondorder.py: max |r| = {np.max(np.abs(r)):.6e}')
    for tau, phi in ((0.3, 0.7), (1.9, 2.9), (4.1, -1.3), (5.5, 0.2)):
        Rm, zm, td = rg.curve_point(sm, cm, mp.mpf(tau), lib=mp)
        x0 = [Rm * mp.cos(phi), Rm * mp.sin(phi), zm]
        n = gradpsi(x0)
        q0 = quantities(x0)
        qp = quantities([x0[i] + h2 * n[i] for i in range(3)])
        qm = quantities([x0[i] - h2 * n[i] for i in range(3)])
        d1q = [(a - b) / (2 * h2) for a, b in zip(qp, qm)]
        d2q = [(a - 2 * b + c_) / h2 ** 2 for a, b, c_ in zip(qp, q0, qm)]
        e = mp.expj(-kv * phi)
        r_cart = d2q[0] * e
        r_form = tev(cr, mp.mpf(tau))
        print(f'  tau = {tau}, phi = {phi}: on T |Y.B|, |Y.K|, |Y.grad psi|, |div| = '
              + ' '.join(mp.nstr(abs(q), 3) for q in q0))
        print('     first normal derivatives (all four must vanish): ' + ' '.join(mp.nstr(abs(q), 3) for q in d1q))
        print(f'     second normal derivative of Y.K (must vanish): {mp.nstr(abs(d2q[1]), 3)}')
        print(f'     second normal derivative of Y.B: Cartesian {mp.nstr(r_cart, 10)}   forms (secondorder.py) '
              f'{mp.nstr(r_form, 10)}   |difference| = {mp.nstr(abs(r_cart - r_form), 3)}')


if __name__ == '__main__':
    s = float(sys.argv[1]); kv = int(sys.argv[2]); N = int(sys.argv[3])
    c = sys.argv[4] if len(sys.argv) > 4 else '2'
    main(s, kv, N, c)
