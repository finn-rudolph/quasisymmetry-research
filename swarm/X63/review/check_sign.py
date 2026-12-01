"""Referee numerical tests of X63's sign criterion (10)-(13), with examples.

A. Random closed metric curves zeta(s) (trigonometric), random c = omega_0 != 0 and h = h_F: build the level-2 data
   (X63 (1)-(2)), check D^2 k = h k, the D-holonomy trace, the loop identity (11), the developed curvature (12) by an
   explicit development Z(s) = Phi_{-s}(zeta(s)) under the Moebius flow of K, and for h < 0 the comparison (13).
B. Statistics: for h < 0 every sample must violate |k_g(Z)| <= 1; for h > 0 how often (10) holds.
C. Helical Killing data: h = r^2 - tau^2 exactly, so (10) is sharp there.
D. Spherical-type Frenet data (mean(y tau) = 0, X60's class: h > 0 for all level-2 data by (LM)): how often (10) holds.
E. The criterion without quasisymmetry: xi' = M xi for an arbitrary periodic symmetric trace-free M (any closed field
   line of any vacuum field): |rotation rate of the principal axes| <= |M| everywhere => monodromy not elliptic.

Run from the repository root (about a minute):
    taskset -c 16-19 ~/Code/lanes/.venv/bin/python -B swarm/X63/review/check_sign.py
"""
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(20261201)
L = 2 * np.pi


class Trig:
    """f(s) = a0 + sum_k (a_k cos ks + b_k sin ks) with exact derivatives."""

    def __init__(self, a0, a, b):
        self.a0, self.a, self.b = a0, np.asarray(a, float), np.asarray(b, float)
        self.k = np.arange(1, len(self.a) + 1)

    def __call__(self, s, der=0):
        s = np.atleast_1d(s)[:, None]
        ks = self.k[None, :] * s
        c, sn = np.cos(ks), np.sin(ks)
        kp = self.k[None, :] ** der
        # derivative of cos/sin of order der
        phase = [(c, sn), (-sn, c), (-c, -sn), (sn, -c), (c, sn)][der % 4]
        val = (self.a * kp * phase[0] + self.b * kp * phase[1]).sum(1)
        return val + (self.a0 if der == 0 else 0.0)


def random_curve(nmodes=3, amp=0.6):
    m = Trig(rng.normal(0, 0.5), rng.normal(0, amp, nmodes) / np.arange(1, nmodes + 1),
             rng.normal(0, amp, nmodes) / np.arange(1, nmodes + 1))
    lu = Trig(np.log(rng.uniform(0.3, 2.0)), rng.normal(0, amp / 2, nmodes) / np.arange(1, nmodes + 1),
              rng.normal(0, amp / 2, nmodes) / np.arange(1, nmodes + 1))
    return m, lu


def zeta_jet(m, lu, s):
    """zeta, zeta', zeta'' with zeta = m + i exp(lu)."""
    u = np.exp(lu(s))
    l1, l2 = lu(s, 1), lu(s, 2)
    z0 = m(s) + 1j * u
    z1 = m(s, 1) + 1j * u * l1
    z2 = m(s, 2) + 1j * u * (l2 + l1**2)
    return z0, z1, z2


def level2(m, lu, c, h, s):
    """Frenet data from the metric curve, X63 (1)-(2)."""
    z0, z1, z2 = zeta_jet(m, lu, s)
    u, u1 = z0.imag, z1.imag
    Kz = h / c - c * z0**2
    dK = -2 * c * z0 * z1
    b = z1 - Kz                      # velocity relative to the Killing drift
    sig = -1j * b / (2 * u)
    sig1 = -1j * ((z2 - dK) / (2 * u) - b * u1 / (2 * u**2))
    p, q = c * z0.real, c * u
    ell, n = sig.real, sig.imag
    tau = q - n
    kap = u ** -0.5
    R = np.abs(sig) ** 2
    th1 = (np.conj(sig) * sig1).imag / R       # theta'
    return dict(z0=z0, z1=z1, b=b, sig=sig, sig1=sig1, p=p, q=q, ell=ell, n=n, tau=tau, kap=kap, R=R, r=np.sqrt(R),
                th1=th1, x=p - ell)


def check_level2(m, lu, c, h):
    """D^2 k = h k pointwise (D v = v' + i tau v + sigma conj v in the Frenet frame) and holonomy trace."""
    s = np.linspace(0, L, 41)
    d = level2(m, lu, c, h, s)
    # k = kappa (real), Dk = kappa(p + i q); check Dk directly and D(Dk) = h k by exact derivatives
    eps = 1e-5
    def Dk(t):
        e = level2(m, lu, c, h, np.atleast_1d(t))
        return e["kap"] * (e["p"] + 1j * e["q"])
    kap1 = d["kap"] * d["x"]
    Dk_direct = kap1 + 1j * d["tau"] * d["kap"] + d["sig"] * d["kap"]
    err1 = np.max(np.abs(Dk_direct - Dk(s)))
    g = Dk(s)
    g1 = (-Dk(s + 2 * eps) + 8 * Dk(s + eps) - 8 * Dk(s - eps) + Dk(s - 2 * eps)) / (12 * eps)
    D2k = g1 + 1j * d["tau"] * g + d["sig"] * np.conj(g)
    err2 = np.max(np.abs(D2k - h * d["kap"]))
    # holonomy of D-parallel transport: v' = -i tau v - sigma conj(v)
    def rhs(t, y):
        e = level2(m, lu, c, h, np.array([t]))
        out = []
        for j in range(2):
            v = y[2 * j] + 1j * y[2 * j + 1]
            dv = -1j * e["tau"][0] * v - e["sig"][0] * np.conj(v)
            out += [dv.real, dv.imag]
        return out
    sol = solve_ivp(rhs, (0, L), [1, 0, 0, 1], rtol=1e-11, atol=1e-12)
    Y = sol.y[:, -1]
    tr = Y[0] + Y[3]
    sq = np.sqrt(complex(h))
    expect = (2 * np.cosh(L * sq)).real
    return err1, err2, tr, expect


def moebius_flow(t, c, h, w):
    """Phi_t(w), the flow of K(w) = h/c - c w^2 (generator [[0, h/c], [c, 0]], X^2 = h Id)."""
    if h > 0:
        a, sh = np.cosh(t * np.sqrt(h)), np.sinh(t * np.sqrt(h)) / np.sqrt(h)
    elif h < 0:
        a, sh = np.cos(t * np.sqrt(-h)), np.sin(t * np.sqrt(-h)) / np.sqrt(-h)
    else:
        a, sh = np.ones_like(t), t
    A, B, C, D = a, sh * h / c, sh * c, a
    return (A * w + B) / (C * w + D)


def developed_kg(m, lu, c, h, s, eps=2e-3):
    """Hyperbolic geodesic curvature of Z(t) = Phi_{-t}(zeta(t)) at the points s, by 6th-order differences.

    k_g is invariant under the isometry Phi_s, so at s we differentiate W(t) = Phi_s(Z(s + t)) = Phi_{-t}(zeta(s + t))
    at t = 0; this avoids the exponential growth of Phi_{-s} for a hyperbolic drift."""
    def Z(t):
        return moebius_flow(-t, c, h, zeta_jet(m, lu, s + t)[0])
    st = [-3, -2, -1, 1, 2, 3]
    w1 = np.array([-1, 9, -45, 45, -9, 1]) / 60
    w2 = np.array([2, -27, 270, 270, -27, 2]) / 180
    Z0 = Z(0.0 * s)
    Zs = [Z(k * eps + 0.0 * s) for k in st]
    Z1 = sum(w * z for w, z in zip(w1, Zs)) / eps
    Z2 = (sum(w * z for w, z in zip(w2, Zs)) - 490 / 180 * Z0) / eps**2
    x1, y1, x2, y2 = Z1.real, Z1.imag, Z2.real, Z2.imag
    sp = np.abs(Z1)
    kg = Z0.imag * (x1 * y2 - y1 * x2) / sp**3 + x1 / sp
    speed = sp / Z0.imag
    return kg, speed


def loop_identity(d, h):
    """h oint <C k, k> = oint <C g, g>, C = 2r - nabla S; in the Frenet frame nabla S v = i(theta'+2 tau) e^{i theta} conj v."""
    eith = d["sig"] / d["r"]
    rot = d["th1"] + 2 * d["tau"]
    def Cq(v):
        return 2 * d["r"] * np.abs(v) ** 2 - np.real(np.conj(v) * 1j * rot * eith * np.conj(v))
    k = d["kap"].astype(complex)
    g = d["kap"] * (d["p"] + 1j * d["q"])
    return h * Cq(k).mean(), Cq(g).mean()


def partA_B(nsamp=300):
    print("A/B. random closed metric curves")
    s = np.linspace(0, L, 20001)[:-1]
    worst = dict(dk=0, d2k=0, tr=0, kg=0, speed=0, loop=0)
    neg_ok = neg_n = pos_n = pos_crit = 0
    coth_ok = 0
    bound_ok = bound_n = 0
    for i in range(nsamp):
        m, lu = random_curve()
        c = rng.choice([-1, 1]) * rng.uniform(0.2, 2.0)
        h = rng.normal(0, 1.5)
        d = level2(m, lu, c, h, s)
        if d["R"].min() < 1e-8:
            continue
        kg_formula = (d["th1"] + 2 * d["tau"]) / (2 * d["r"])
        if i < 12:
            e1, e2, tr, ex = check_level2(m, lu, c, h)
            worst["dk"] = max(worst["dk"], e1)
            worst["d2k"] = max(worst["d2k"], e2)
            worst["tr"] = max(worst["tr"], abs(tr - ex) / max(1, abs(ex)))
            ss = s[::500]
            kgZ, spZ = developed_kg(m, lu, c, h, ss)
            worst["kg"] = max(worst["kg"], np.max(np.abs(kgZ - kg_formula[::500])))
            worst["speed"] = max(worst["speed"], np.max(np.abs(spZ - 2 * d["r"][::500])))
        a, b_ = loop_identity(d, h)
        worst["loop"] = max(worst["loop"], abs(a - b_) / (abs(a) + abs(b_)))
        mx = np.max(np.abs(kg_formula))
        if h < 0:
            neg_n += 1
            neg_ok += mx > 1
            o = 1j * np.sqrt(-h) / abs(c)
            z0 = d["z0"]
            dist = np.arccosh(1 + np.abs(z0 - o) ** 2 / (2 * z0.imag * o.imag))
            j = np.argmax(dist)
            coth_ok += abs(kg_formula[j]) >= 1 / np.tanh(dist[j]) - 1e-6
        else:
            pos_n += 1
            pos_crit += mx <= 1
            if mx <= 1:
                # quantitative form: h >= c^2 oint (2r - |nabla S|)/kappa^2 / oint (2r + |nabla S|) kappa^2
                nS = np.abs(d["th1"] + 2 * d["tau"])
                bound = c**2 * ((2 * d["r"] - nS) / d["kap"] ** 2).mean() / ((2 * d["r"] + nS) * d["kap"] ** 2).mean()
                bound_ok += h >= bound - 1e-12
                bound_n += 1
    print(f"  max |Dk - kappa(p+iq)| = {worst['dk']:.1e}, max |D^2k - h k| = {worst['d2k']:.1e}, "
          f"holonomy trace rel. error = {worst['tr']:.1e}")
    print(f"  (12) developed curve: max |k_g(Z) - (theta'+2tau)/(2r)| = {worst['kg']:.1e}, "
          f"max |speed - 2r| = {worst['speed']:.1e}")
    print(f"  (11) loop identity: max relative defect = {worst['loop']:.1e}")
    print(f"  h < 0: {neg_ok}/{neg_n} samples have max|k_g(Z)| > 1; (13) at the farthest point holds in "
          f"{coth_ok}/{neg_n}")
    print(f"  h >= 0: (10) holds in {pos_crit}/{pos_n} samples; the quantitative lower bound for h holds in "
          f"{bound_ok}/{bound_n} of these")
    assert neg_ok == neg_n and coth_ok == neg_n and bound_ok == bound_n
    assert worst["kg"] < 1e-6 and worst["loop"] < 1e-9 and worst["d2k"] < 1e-6


def partC():
    print("C. helical Killing data (zeta constant): h = r^2 - tau^2")
    worst = 0
    for _ in range(200):
        c = rng.uniform(0.2, 2) * rng.choice([-1, 1])
        h = rng.normal(0, 2)
        z0 = rng.normal() + 1j * rng.uniform(0.2, 2)
        sig = -1j * (0 - (h / c - c * z0**2)) / (2 * z0.imag)
        q = c * z0.imag
        tau = q - sig.imag
        worst = max(worst, abs(abs(sig) ** 2 - tau**2 - h))
    print(f"  max |r^2 - tau^2 - h| = {worst:.1e} (theta' = 0, |nabla S| = 2|tau|: (10) <=> h >= 0, sharp)")
    assert worst < 1e-10


def partD(nsamp=60):
    print("D. spherical-type Frenet data (phi periodic, kappa = sec phi, tau = phi'): level-2 data have h > 0 (LM)")
    s = np.linspace(0, L, 4001)[:-1]
    ds = s[1] - s[0]
    held = total = 0
    ratios = []
    for _ in range(nsamp):
        a1, a2, b2 = rng.uniform(-0.9, 0.9), rng.uniform(-0.4, 0.4), rng.uniform(-0.4, 0.4)
        phi = Trig(0.0, [0.0, a2], [a1, b2])
        def frenet(t):
            ph, ph1, ph2 = phi(t), phi(t, 1), phi(t, 2)
            kap = 1 / np.cos(ph)
            return kap, np.tan(ph) * ph1, ph1, ph2  # kappa, kappa'/kappa, tau, tau'
        c = rng.uniform(0.1, 2.0) * rng.choice([-1, 1])
        def f(t):
            kap, x, tau, _ = frenet(t)
            q = c / kap**2
            return 2 * q * tau - q**2
        # principal periodic eigenvalue of -w'' + f w (Fourier-Galerkin)
        N = 64
        fs = f(s)
        fh = np.fft.fft(fs) / len(s)
        ks = np.arange(-N, N + 1)
        H = np.array([[fh[(i - j) % len(s)] for j in ks] for i in ks]) + np.diag(ks.astype(float) ** 2)
        lam0 = np.linalg.eigvalsh((H + H.conj().T) / 2)[0]
        h = -lam0 + rng.uniform(0.01, 2.0)
        # periodic Riccati solution p = w'/w from a positive Floquet solution of w'' = (h + f) w
        def rhs(t, y):
            return [y[1], (h + f(np.array([t]))[0]) * y[0], y[3], (h + f(np.array([t]))[0]) * y[2]]
        sol = solve_ivp(rhs, (0, L), [1, 0, 0, 1], rtol=1e-11, atol=1e-12)
        Mo = sol.y[:, -1].reshape(2, 2).T
        ev, evec = np.linalg.eig(Mo)
        j = np.argmax(np.abs(ev))
        v0 = np.real(evec[:, j])
        solp = solve_ivp(lambda t, y: [h + f(np.array([t]))[0] - y[0] ** 2], (0, L), [v0[1] / v0[0]],
                         t_eval=np.append(s, L), rtol=1e-11, atol=1e-12)
        if not solp.success or abs(solp.y[0][-1] - solp.y[0][0]) > 1e-6 * (1 + abs(solp.y[0][0])):
            continue
        p = solp.y[0][:-1]
        kap, x, tau, _ = frenet(s)
        q = c / kap**2
        sig = (p - x) + 1j * (q - tau)
        # theta' + 2 tau from the spectral derivative of sigma
        k = np.fft.fftfreq(len(s), d=ds) * 2 * np.pi
        sig1 = np.fft.ifft(1j * k * np.fft.fft(sig))
        R = np.abs(sig) ** 2
        rot = (np.conj(sig) * sig1).imag / R + 2 * tau
        ratio = np.max(np.abs(rot) / (2 * np.sqrt(R)))
        ratios.append(ratio)
        total += 1
        held += ratio <= 1
    ratios = np.array(ratios)
    print(f"  (10) holds in {held}/{total} samples; max|k_g(Z)| ranges over [{ratios.min():.2f}, {ratios.max():.2f}], "
          f"median {np.median(ratios):.2f}")


def partE(nsamp=400):
    print("E. no quasisymmetry: xi' = M xi, M = r [[cos 2a, sin 2a], [sin 2a, -cos 2a]], a, r periodic")
    held = held_ok = 0
    ell_viol = ell = 0
    for _ in range(nsamp):
        r = Trig(rng.uniform(0.5, 2), rng.normal(0, 0.3, 2), rng.normal(0, 0.3, 2))
        w = rng.uniform(0, 3)
        a = Trig(0.0, rng.normal(0, 0.4, 2), rng.normal(0, 0.4, 2))
        wind = rng.integers(-2, 3)
        def angle(t, der=0):
            return a(t, der) + (wind * t if der == 0 else (wind if der == 1 else 0.0))
        def rhs(t, y):
            rr, aa = r(np.array([t]))[0], angle(np.array([t]))[0]
            Mm = rr * np.array([[np.cos(2 * aa), np.sin(2 * aa)], [np.sin(2 * aa), -np.cos(2 * aa)]])
            Y = y.reshape(2, 2)
            return (Mm @ Y).ravel()
        sol = solve_ivp(rhs, (0, L), np.eye(2).ravel(), rtol=1e-10, atol=1e-12)
        tr = np.trace(sol.y[:, -1].reshape(2, 2))
        ss = np.linspace(0, L, 2000)
        ratio = np.max(np.abs(angle(ss, 1)) / r(ss))
        if ratio <= 1:
            held += 1
            held_ok += abs(tr) >= 2 - 1e-8
        else:
            ell += abs(tr) < 2
            ell_viol += 1
    print(f"  |a'| <= r everywhere: {held_ok}/{held} monodromies non-elliptic (|tr| >= 2); "
          f"otherwise {ell}/{ell_viol} elliptic")
    assert held_ok == held


if __name__ == "__main__":
    partA_B()
    partC()
    partD()
    partE()
    print("done")
