"""M45: verification of a kernel element of the linearised one-torus system at an exceptional torus.

Input: runs/root_*.json from hp.py (s*, k, c and the null vector w0 of M - 1 at tau = 0).
1. Propagate w0 with the regular system (piecewise Chebyshev, NF subintervals = Fourier nodes): periodicity defect.
2. Engine 1 (onetorus.py: jet form of the six equations, Fourier differentiation of (f, g)): residual of E1..E6.
3. Engine 3 (independent code path): Cartesian coordinates, the field v extended off the torus as
   v = e^{ik phi}[f(tau^) + (psi - s) g^(tau^)], all derivatives by central differences at high precision:
   Y = sym(Dv) B = 0, div v = 0 on T, d/dn (Y.B) = d/dn (Y.K) = 0 on T, at points that are not collocation nodes.

Usage:  swarm/sw run M45 swarm/M45/verify.py swarm/M45/runs/root_<tag>.json [NF] [Nc] [prec]
"""
import sys
import json
import mpmath as mp
import sympy as sp
import flint

sys.path.insert(0, 'swarm/M45')
import regular as rg            # noqa: E402
import onetorus as ot           # noqa: E402
import hp                       # noqa: E402


def trig_coeffs(vals):
    """Coefficients c_n, |n| <= (N-1)/2, of the trigonometric interpolant through vals at tau_j = 2 pi j / N (N odd)."""
    N = len(vals)
    H = (N - 1) // 2
    roots = [mp.expj(-2 * mp.pi * j / N) for j in range(N)]
    return {n: sum(vals[j] * roots[(n * j) % N] for j in range(N)) / N for n in range(-H, H + 1)}


def trig_eval(co, tau, deriv=0):
    return sum(cn * (1j * n) ** deriv * mp.expj(n * tau) for n, cn in co.items())


def main(path, NF=121, Nc=16, prec=200):
    hp.setprec(prec)
    data = json.load(open(path))
    kv = data['k']; c = sp.Rational(data['c']); s = mp.mpf(data['s'])
    cm = mp.mpf(c.p) / c.q
    w0 = mp.matrix([mp.mpc(a, b) for a, b in data['w0']])
    psi = ot.solovev_psi(c)
    print(f'k = {kv}, c = {c}, s* = {mp.nstr(s, 40)}, NF = {NF}, Nc = {Nc}, prec = {prec}')
    # 1. propagate
    Phis = hp.transfer_matrices(s, kv, cm, m=NF, Nc=Nc)
    ws = [w0]
    for P in Phis:
        ws.append(hp.to_mp(P) * ws[-1])
    wn = max(mp.norm(w) for w in ws)
    print('1. periodicity |w(2 pi) - w(0)| / max|w| =', mp.nstr(mp.norm(ws[-1] - ws[0]) / wn, 5))
    ws = ws[:NF]
    taus = [2 * mp.pi * j / NF for j in range(NF)]
    pts = [rg.curve_point(s, cm, t, lib=mp) for t in taus]
    f = [[None] * NF for _ in range(3)]
    g = [[None] * NF for _ in range(3)]
    for j in range(NF):
        Rv, zv, td = pts[j]
        A, defect, Mft, Mg = rg.state_matrix(psi, Rv, zv, kv, modules='mpmath')
        gj = Mg * ws[j]
        for a in range(3):
            f[a][j] = ws[j][a]
            g[a][j] = gj[a]
    scale = max(abs(x) for a in range(3) for x in f[a])
    f = [[x / scale for x in row] for row in f]
    g = [[x / scale for x in row] for row in g]
    cf = [trig_coeffs(row) for row in f]
    cg = [trig_coeffs(row) for row in g]
    H = (NF - 1) // 2
    tail = max(abs(co[n]) for co in cf + cg for n in (H, -H, H - 1, -H + 1))
    print('   max |f| = 1 (normalised), max |g| =', mp.nstr(max(abs(x) for a in range(3) for x in g[a]), 8),
          ', top Fourier coefficients of (f, g):', mp.nstr(tail, 5))
    # 2. engine 1: residual of the six equations (jet form), Fourier derivatives
    fn, _, _ = ot.compiled(psi)
    D = ot.fourier_D(NF)
    dft = [[pts[m][2] * sum(D[m, n] * f[a][n] for n in range(NF)) for m in range(NF)] for a in range(3)]
    dgt = [[pts[m][2] * sum(D[m, n] * g[a][n] for n in range(NF)) for m in range(NF)] for a in range(3)]
    res = [mp.mpf(0)] * 6
    size = [mp.mpf(0)] * 6
    for m in range(NF):
        A, cft, cgc, cgt, junk = ot.point_coeffs(fn, pts[m][0], pts[m][1], kv)
        for i in range(6):
            terms = []
            for a in range(3):
                terms += [A[i, a] * f[a][m], cft[i, a] * dft[a][m], cgc[i, a] * g[a][m], cgt[i, a] * dgt[a][m]]
            res[i] = max(res[i], abs(sum(terms)))
            size[i] = max(size[i], max(abs(t) for t in terms))
    print('2. engine 1 (jet form + Fourier differentiation): max |E_i| / max |term of E_i|, i = 1..6:')
    print('   ', [mp.nstr(r / sz, 4) for r, sz in zip(res, size)])
    # 3. engine 3: Cartesian, central differences
    sq = mp.sqrt(cm)

    def geom(x):
        Rv = mp.sqrt(x[0] ** 2 + x[1] ** 2)
        ph = mp.atan2(x[1], x[0])
        return Rv, ph, x[2]

    def psi_of(Rv, zv):
        return (Rv ** 2 - 1) ** 2 + cm * Rv ** 2 * zv ** 2

    def dpsi(Rv, zv):
        return 4 * Rv * (Rv ** 2 - 1) + 2 * cm * Rv * zv ** 2, 2 * cm * Rv ** 2 * zv

    # g^ on Gamma: g = f'(tau) G(tau^) + |grad psi|^2 g^
    ghat = [[None] * NF for _ in range(3)]
    for j in range(NF):
        Rv, zv, td = pts[j]
        pR, pz = dpsi(Rv, zv)
        Xe, Ye = Rv ** 2 - 1, sq * Rv * zv
        r2 = Xe ** 2 + Ye ** 2
        tR, tz = (Xe * sq * zv - Ye * 2 * Rv) / r2, Xe * sq * Rv / r2
        Gtau = pR * tR + pz * tz
        for a in range(3):
            ghat[a][j] = (g[a][j] - trig_eval(cf[a], taus[j], 1) * Gtau) / (pR ** 2 + pz ** 2)
    cgh = [trig_coeffs(row) for row in ghat]

    def vfield(x):
        Rv, ph, zv = geom(x)
        th = mp.atan2(sq * Rv * zv, Rv ** 2 - 1)
        dps_ = psi_of(Rv, zv) - s
        F = [trig_eval(cf[a], th) + dps_ * trig_eval(cgh[a], th) for a in range(3)]
        e = mp.expj(kv * ph)
        cph, sph = mp.cos(ph), mp.sin(ph)
        return [e * (F[0] * cph - F[1] * sph), e * (F[0] * sph + F[1] * cph), e * F[2]]

    def Bfield(x):
        Rv, ph, zv = geom(x)
        pR, pz = dpsi(Rv, zv)
        BR, BP, BZ = pz / Rv, 1 / Rv, -pR / Rv
        cph, sph = mp.cos(ph), mp.sin(ph)
        return [BR * cph - BP * sph, BR * sph + BP * cph, BZ]

    def gradpsi(x):
        Rv, ph, zv = geom(x)
        pR, pz = dpsi(Rv, zv)
        return [pR * mp.cos(ph), pR * mp.sin(ph), pz]

    # central differences: raise the working precision (the trigonometric data stay as computed)
    mp.mp.prec = max(420, 2 * prec)
    h1 = mp.mpf(2) ** (-130)

    def jac(x):
        J = mp.zeros(3, 3)
        for m_ in range(3):
            xp = list(x); xm = list(x)
            xp[m_] += h1; xm[m_] -= h1
            vp, vm = vfield(xp), vfield(xm)
            for i in range(3):
                J[i, m_] = (vp[i] - vm[i]) / (2 * h1)
        return J

    def Yvec(x):
        J = jac(x)
        Bv = mp.matrix(Bfield(x))
        return (J + J.T) * Bv / 2, J, Bv

    h2 = mp.mpf(2) ** (-65)
    worst = [mp.mpf(0)] * 4
    for tau, phi in ((mp.mpf('0.3'), mp.mpf('0.7')), (mp.mpf('1.9'), mp.mpf('2.9')), (mp.mpf('4.1'), mp.mpf('-1.3')),
                     (mp.mpf('5.5'), mp.mpf('0.2'))):
        Rv, zv, td = rg.curve_point(s, cm, tau, lib=mp)
        x = [Rv * mp.cos(phi), Rv * mp.sin(phi), zv]
        Y, J, Bv = Yvec(x)
        n = gradpsi(x)
        Kv = lambda y: mp.matrix([-y[1], y[0], 0])
        xp = [x[i] + h2 * n[i] for i in range(3)]
        xm = [x[i] - h2 * n[i] for i in range(3)]
        Yp, _, Bp = Yvec(xp)
        Ym, _, Bm = Yvec(xm)
        dot = lambda a_, b_: sum(a_[i] * b_[i] for i in range(3))
        dYB = (dot(Yp, Bp) - dot(Ym, Bm)) / (2 * h2)
        dYK = (dot(Yp, Kv(xp)) - dot(Ym, Kv(xm))) / (2 * h2)
        nJ = mp.norm(J) * mp.norm(Bv)
        vals = [mp.norm(Y) / nJ, abs(J[0, 0] + J[1, 1] + J[2, 2]) / mp.norm(J), abs(dYB), abs(dYK)]
        worst = [max(a_, b_) for a_, b_ in zip(worst, vals)]
        print(f'3. engine 3 at tau = {tau}, phi = {phi}: |Y|/(|Dv||B|) = {mp.nstr(vals[0], 4)}, |div v|/|Dv| = '
              f'{mp.nstr(vals[1], 4)}, |d_n(Y.B)| = {mp.nstr(vals[2], 4)}, |d_n(Y.K)| = {mp.nstr(vals[3], 4)}'
              f'  (|Dv| = {mp.nstr(mp.norm(J), 4)})')
    # save the kernel (Fourier coefficients of f and g in tau), 30 digits
    out = {'k': kv, 'c': str(c), 's': mp.nstr(s, 45), 'NF': NF,
           'note': 'v = e^{ik phi}(f_R, f_P, f_Z)(tau), g = grad psi . grad v on Gamma; trig coefficients c_n, '
                   'tau = ellipse angle: R^2 = 1 + sqrt(s) cos tau, R z = sqrt(s/c) sin tau; normalised max|f| = 1',
           'f': [{str(n): [mp.nstr(mp.re(v), 45), mp.nstr(mp.im(v), 45)] for n, v in co.items()} for co in cf],
           'g': [{str(n): [mp.nstr(mp.re(v), 45), mp.nstr(mp.im(v), 45)] for n, v in co.items()} for co in cg],
           'engine1_residuals': [mp.nstr(r / sz, 5) for r, sz in zip(res, size)],
           'engine3_worst': [mp.nstr(x_, 5) for x_ in worst]}
    outp = path.replace('root_', 'kernel_')
    json.dump(out, open(outp, 'w'), indent=0)
    print('saved', outp)


if __name__ == '__main__':
    path = sys.argv[1]
    NF = int(sys.argv[2]) if len(sys.argv) > 2 else 121
    Nc = int(sys.argv[3]) if len(sys.argv) > 3 else 16
    prec = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    main(path, NF, Nc, prec)
