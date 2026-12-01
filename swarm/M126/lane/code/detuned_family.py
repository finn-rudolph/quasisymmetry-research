"""
The detuned-rotation family (result.md, Section 8b): an exact family of level-2 data,
    Q = i beta e^{2 i tau s},   lambda = -r0 m0 e^{i(tau+dnu)s},   mu = m0 e^{i(tau-dnu)s},   K = lambda+mu, g = -i Om (lambda-mu),
    nu0 = sqrt(tau^2 - 4 beta^2),  dnu = nu0 - Om,  r0 = 2 beta/(tau+nu0)        (units: any; hF = -Om^2).
dnu = 0 is the helical (Killing) solution; for dnu != 0 the quadrupole rotates rigidly, detuned from the Frenet frame:
the point varsigma = conj(lambda)/conj(mu) = -r0 e^{-2 i dnu s} moves uniformly on a circle of the disc.
All invariants are trigonometric polynomials in theta = 2 dnu s.  Here: how well can levels 3 and 4 be satisfied?
C3 is affine in (hFF, omF, omG); it has Fourier modes 0, 1, 2 in theta.  We fit the constants by least squares over
one period and report the relative residual; then w11, e03, e12 with (hFFF, lFF, lFG, lGG).
Run: python3 code/detuned_family.py
"""
import numpy as np
import level4
from level4 import compute

d = compute(3, verbose=False)


def data(s, Om, tau, beta, m0):
    nu0 = np.sqrt(tau ** 2 - 4 * beta ** 2); dnu = nu0 - Om; r0 = 2 * beta / (tau + nu0)
    lam = -r0 * m0 * np.exp(1j * (tau + dnu) * s); mu = m0 * np.exp(1j * (tau - dnu) * s)
    K = lam + mu; g = -1j * Om * (lam - mu); Q = 1j * beta * np.exp(2j * tau * s)
    env = {'K0': K, 'Kb0': np.conj(K), 'g0': g, 'gb0': np.conj(g), 'u0': 1 / K, 'ub0': 1 / np.conj(K), 'hF': -Om ** 2}
    for j in range(6):
        env[f'Q{j}'] = (2j * tau) ** j * Q; env[f'Qb{j}'] = np.conj(env[f'Q{j}'])
    return env, dnu


def fit(polys, unknowns, envs):
    rows, rhs = [], []
    for env in envs:
        for p in polys:
            p0 = p; a = []
            for nm in unknowns:
                a.append(p.coeff(nm, 1).ev(env)); p0 = p0.coeff(nm, 0)
            b0 = -p0.ev(env)
            rows += [[x.real for x in a], [x.imag for x in a]]; rhs += [b0.real, b0.imag]
    A, b = np.array(rows), np.array(rhs)
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    return x, np.linalg.norm(A @ x - b) / max(np.linalg.norm(b), 1e-300)


def check_L2(Om, tau, beta, m0):
    # (L2): K' = g - 2 Kb Q, g' = hF K - 2 gb Q  (finite differences)
    h = 1e-5; s = 0.37
    e0, _ = data(s, Om, tau, beta, m0); ep, _ = data(s + h, Om, tau, beta, m0); em, _ = data(s - h, Om, tau, beta, m0)
    dK = (ep['K0'] - em['K0']) / (2 * h); dg = (ep['g0'] - em['g0']) / (2 * h)
    return abs(dK - (e0['g0'] - 2 * e0['Kb0'] * e0['Q0'])), abs(dg - (e0['hF'] * e0['K0'] - 2 * e0['gb0'] * e0['Q0']))


print("level 2 residuals (finite differences):", check_L2(1.0, 1.3, 0.2, 0.8))
print("\n  Om   tau   beta   m0    dnu    | level 3: rel. residual of C3 after fitting (hFF, omF, omG) | level 4 after fitting 4 more constants")
for (Om, tau, beta, m0) in [(1.0, np.sqrt(1 + 4 * 0.04), 0.2, 0.8), (1.0, 1.10, 0.2, 0.8), (1.0, 1.30, 0.2, 0.8), (1.0, 1.30, 0.2, 1.6),
                            (1.0, 1.30, 0.4, 0.8), (1.0, 2.0, 0.5, 0.5), (1.0, 1.02, 0.1, 0.8), (1.0, 1.021, 0.1, 0.8)]:
    _, dnu = data(0.0, Om, tau, beta, m0)
    per = np.pi / abs(dnu) if abs(dnu) > 1e-9 else 1.0
    ss = np.linspace(0, per, 41)[:-1]
    envs = [data(s, Om, tau, beta, m0)[0] for s in ss]
    x3, r3 = fit([d['C3']], ['hFF', 'omF', 'omG'], envs)
    for e in envs:
        e.update(hFF=x3[0], omF=x3[1], omG=x3[2])
    x4, r4 = fit([d['w11'], d['e03'], d['e12']], ['hFFF', 'lFF', 'lFG', 'lGG'], envs)
    print("  %.1f  %.4f  %.2f  %.2f  %+.4f |  %.3e   (hFF, omF, omG) = (%.4f, %.4f, %.1e)        |  %.3e" % (
        Om, tau, beta, m0, dnu, r3, x3[0], x3[1], x3[2], r4))
