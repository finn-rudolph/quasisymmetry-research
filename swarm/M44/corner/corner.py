"""M44 corner: first-order (W) bending of an axisymmetric closed-line mirror equilibrium (B_phi = 0), near-axis series.

Base: psi(r,z) = sum a_{2k}(z) r^{2k}, a_2 = f(z)^2/2 (B0 = f^2), Grad-Shafranov  Delta* psi = -r^2 p'(psi),
p'(psi) = P1 + P2 psi + P3 psi^2;  B_r = -psi_z/r, B_z = psi_r/r.
Perturbation: displacement xi = (Vr cos(phi), xiphi sin(phi), Vz cos(phi)), strain S = sym(grad xi):
    S.B0 = A(psi)/sqrt(psi) cos(phi) grad(psi) + sqrt(psi) C(psi) sin(phi) grad(phi),   div xi = 0
(equivalent to: delta g_thth = 0, d_th delta g_thz = 0, d_th delta g_rho,th = 0, delta Jac = 0 in closed-line
coordinates, i.e. MHS + (W) to first order; NOTES.md "New angle").
Components:
    (ir)   Vr_r Br + (Vr_z + Vz_r) Bz / 2 = A r Bz / sqrt(psi)
    (iz)   (Vr_z + Vz_r) Br / 2 + Vz_z Bz = -A r Br / sqrt(psi)
    (iphi) (xiphi_r - (xiphi + Vr)/r) Br + (xiphi_z - Vz/r) Bz = 2 sqrt(psi) C / r
    (ii)   xiphi = -(r Vr)_r - r Vz_z
Series: Vr = sum v_{2k}(z) r^{2k}, Vz = sum w_{2k+1}(z) r^{2k+1}; A = A0 + A1 psi + A2 psi^2, C = C0 + C1 psi + C2 psi^2.
Series in r are dicts {power: coefficient}, truncated at RMAX; every function of z is a jet (f, f_1, f_2, ...) with
total derivative D.
"""
import sympy as sp

NJ = 16
RMAX = 6


class Jets:
    def __init__(self):
        self.next = {}
        self.syms = {}

    def fun(self, name, n=NJ, **kw):
        s = [sp.Symbol(name if k == 0 else f'{name}_{k}', **kw) for k in range(n + 1)]
        for k in range(n):
            self.next[s[k]] = s[k + 1]
        self.syms[name] = s
        return s[0]

    def D(self, e, times=1):
        for _ in range(times):
            e = sp.expand(e)
            out = 0
            for s in e.free_symbols:
                if s in self.next:
                    out += sp.diff(e, s) * self.next[s]
            e = sp.expand(out)
        return e


def smul(a, b, rmax=RMAX):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if i + j <= rmax:
                out[i + j] = out.get(i + j, 0) + x * y
    return {k: sp.expand(v) for k, v in out.items()}


def sadd(*ss):
    out = {}
    for s in ss:
        for k, v in s.items():
            out[k] = out.get(k, 0) + v
    return {k: sp.expand(v) for k, v in out.items()}


def sscale(a, c):
    return {k: sp.expand(v * c) for k, v in a.items()}


def sshift(a, n):
    return {k + n: v for k, v in a.items()}


def sD(J, a, times=1):
    return {k: J.D(v, times) for k, v in a.items()}


def sdr(a):
    return {k - 1: k * v for k, v in a.items() if k != 0}


def build():
    J = Jets()
    f = J.fun('f', positive=True)
    P1, P2, P3 = sp.symbols('P1 P2 P3')
    A0, A1, A2, C0, C1, C2 = sp.symbols('A0 A1 A2 C0 C1 C2')
    v = {k: J.fun(f'v{k}') for k in (0, 2, 4)}
    w = {k: J.fun(f'w{k}') for k in (1, 3, 5)}
    D = J.D
    a2 = f ** 2 / 2
    a4 = sp.expand(-(D(a2, 2) + P1) / 8)
    a6 = sp.expand(-(D(a4, 2) + P2 * a2) / 24)
    a8 = sp.expand(-(D(a6, 2) + P2 * a4 + P3 * a2 ** 2) / 48)
    psi = {2: a2, 4: a4, 6: a6, 8: a8}
    Br = sscale(sshift(sD(J, psi), -1), -1)
    Bz = sshift(sdr(psi), -1)
    Vr = dict(v); Vz = dict(w)
    Vr_r, Vr_z = sdr(Vr), sD(J, Vr)
    Vz_r, Vz_z = sdr(Vz), sD(J, Vz)
    xiphi = sadd(sscale({k: (k + 1) * val for k, val in Vr.items()}, -1), sscale(sshift(Vz_z, 1), -1))
    xiphi_r, xiphi_z = sdr(xiphi), sD(J, xiphi)
    # u = psi/(a2 r^2) - 1
    u = {k - 2: sp.expand(val / a2) for k, val in psi.items() if k > 2}
    u2 = smul(u, u); u3 = smul(u2, u)
    one = {0: sp.Integer(1)}
    sq = sadd(one, sscale(u, sp.Rational(1, 2)), sscale(u2, -sp.Rational(1, 8)), sscale(u3, sp.Rational(1, 16)))
    isq = sadd(one, sscale(u, -sp.Rational(1, 2)), sscale(u2, sp.Rational(3, 8)), sscale(u3, -sp.Rational(5, 16)))
    s2 = sp.sqrt(2)
    sqrt_psi_over_r = sscale(sq, f / s2)
    r_over_sqrt_psi = sscale(isq, s2 / f)
    psi2 = smul(psi, psi)
    Apsi = sadd({0: A0}, sscale(psi, A1), sscale(psi2, A2))
    Cpsi = sadd({0: C0}, sscale(psi, C1), sscale(psi2, C2))
    shear = sadd(Vr_z, Vz_r)
    ARB = smul(Apsi, r_over_sqrt_psi)
    ir = sadd(smul(Vr_r, Br), sscale(smul(shear, Bz), sp.Rational(1, 2)), sscale(smul(ARB, Bz), -1))
    iz = sadd(sscale(smul(shear, Br), sp.Rational(1, 2)), smul(Vz_z, Bz), smul(ARB, Br))
    xpv = sshift(sadd(xiphi, Vr), -1)
    assert all(k >= 0 for k, val in xpv.items() if val != 0)
    iphi = sadd(smul(sadd(xiphi_r, sscale(xpv, -1)), Br), smul(sadd(xiphi_z, sscale(sshift(Vz, -1), -1)), Bz),
                sscale(smul(Cpsi, sqrt_psi_over_r), -2))
    eqs = {}
    for k in (0, 2, 4):
        eqs[f'ir{k}'] = ir.get(k, 0)
        eqs[f'ip{k}'] = iphi.get(k, 0)
    for k in (1, 3, 5):
        eqs[f'iz{k}'] = iz.get(k, 0)
    return J, eqs, dict(f=f, P=(P1, P2, P3), A=(A0, A1, A2), C=(C0, C1, C2), v=v, w=w, a=psi)


if __name__ == '__main__':
    import pickle, time
    t0 = time.time()
    J, eqs, S = build()
    print('built in', round(time.time() - t0, 1), 's')
    for k, e in eqs.items():
        print(k, 'terms', len(sp.Add.make_args(e)), 'symbols', ' '.join(sorted(str(s) for s in e.free_symbols)))
    print('ir0 =', eqs['ir0'])
    print('iz1 =', eqs['iz1'])
    print('ip0 =', eqs['ip0'])
    pickle.dump({k: sp.srepr(e) for k, e in eqs.items()}, open('swarm/M44/corner/eqs.pkl', 'wb'))
