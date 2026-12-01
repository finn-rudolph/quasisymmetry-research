"""
Floating-point validation of the frequency bookkeeping in Theorem 10 (result.md, Section 7f); not part of a proof.

Claim tested: the parts of frequency +-2 nu and order e^2 of the level-4 equations with the first integral eliminated
(X1, X2 of Proposition 7.12) do not depend on the size of W|axis relative to the deformation of the circle.
The exact polynomials are evaluated on one and the same second-order ansatz
    K = k0 + e K1 + e^2 K2,   G = gamma + e G1 + e^2 G2   (G1, G2 from the limit relations),
with W-scales s^2 = e, e^2, e^3 (g = s^2 G, Q = (g - K')/(2 conj K), constants rescaled with s).  For s^2 = e the
quadrupole Q has a constant part of the same size as its oscillating part, and W|axis is much larger than the squared
deformation; for s^2 = e^3 it is much smaller.  The Fourier coefficients at +-2 nu, divided by e^2, are compared:
the differences to the case s^2 = e^3 are proportional to s^2 (relative size about e for s^2 = e, e^2 for s^2 = e^2).
Run: python3 code/thin_tube4.py && python3 code/thm10_num.py        (thin_tube4.py writes the file read by the common header)
"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thin_tube4_num.py')).read()
exec(src[:src.index('def run(')])          # common header: polynomials, parameters, grid, ddx

def second(p, aG, e):
    al0 = (2 * aF * aG * gr * k0 + aG ** 2 * abs(gam) ** 2) / k0 ** 2
    b = aF * k0 + aG * gr
    cA = -2 * Gm * b * k0 * nu + 2j * Gm ** 2 * aG * k0 * nu - 0.5 * k0 ** 3 * nu ** 2
    cB = 2 * Gm * b * k0 * nu + 2j * Gm ** 2 * aG * k0 * nu - 0.5 * k0 ** 3 * nu ** 2
    t = 0.03 * np.exp(0.7j)
    A, Bb = t * cB, -t * cA
    B = np.conj(Bb)
    A2, B2 = (0.4 - 0.3j) * abs(t * cB) ** 2, (-0.2 + 0.5j) * abs(t * cB) ** 2
    K1 = A * np.exp(1j * nu * sgrid) + B * np.exp(-1j * nu * sgrid)
    K2 = A2 * np.exp(2j * nu * sgrid) + B2 * np.exp(-2j * nu * sgrid)
    Q1 = -ddx(K1) / (2 * k0)
    Q2 = (-ddx(K2) - 2 * np.conj(K1) * Q1) / (2 * k0)
    G1 = np.conj(gam) * K1 / k0
    rhs = -2 * np.conj(gam) * Q2 - 2 * np.conj(G1) * Q1
    f = np.fft.fft(rhs)
    f[0] = 0
    kk2 = kk.copy(); kk2[0] = 1
    G2 = np.fft.ifft(f / (1j * kk2))
    s2 = e ** p
    K = k0 + e * K1 + e * e * K2
    G = gam + e * G1 + e * e * G2
    g = s2 * G
    Q = (g - ddx(K)) / (2 * np.conj(K))
    env = {'I': 1j, 'K0': K, 'Kb0': np.conj(K), 'u0': 1 / K, 'ub0': 1 / np.conj(K), 'g0': g, 'gb0': np.conj(g),
           'hF': s2 ** 2 * eta, 'hFF': s2 * aFF, 'hFFF': aFFF,
           'omF': aF / s2, 'omG': aG / s2 ** 2, 'lFF': (al0 - aF ** 2) / s2 ** 2,
           'lFG': -2 * aF * aG / s2 ** 3 + dFG / s2 ** 2, 'lGG': -2 * aG ** 2 / s2 ** 4 + dGG / s2 ** 3}
    for j in range(6):
        qj = ddx(Q, j) if j else Q
        env[f'Q{j}'] = qj
        env[f'Qb{j}'] = np.conj(qj)
    v = {nm: pl.ev(env) for nm, pl in polys.items()}
    Kb, Gb, Qb = np.conj(K), np.conj(G), np.conj(Q)
    d = G * Kb - Gb * K
    m0 = (K ** 3 * Qb / Kb ** 2 - 2 * K * Q) / 3
    X1 = 2j * K * Kb ** 2 * v['e12'] - Qb * K ** 2 * v['w11']
    X2 = v['e03'] - aG * d * K ** 2 / (6 * Kb * abs(K) ** 4) * v['C3'] / s2 - m0 * v['w11'] / (2j * abs(K) ** 2)
    out = []
    for x in (X1, X2):
        fx = np.fft.fft(x) / N
        out.append((fx[2 * n] / e ** 2, fx[-2 * n] / e ** 2))
    return out

for aG_ in (0.0, 0.6):
    print("aG =", aG_)
    worst1, worst2 = [], []
    for e in (4e-2, 2e-2, 1e-2):
        r1, r2, r3 = second(1, aG_, e), second(2, aG_, e), second(3, aG_, e)
        d1 = max(abs(r1[j][k] - r3[j][k]) / abs(r3[j][k]) for j in range(2) for k in range(2))
        d2 = max(abs(r2[j][k] - r3[j][k]) / abs(r3[j][k]) for j in range(2) for k in range(2))
        print("  e=%.0e   largest relative difference of the +-2nu parts of X1, X2:  s^2=e against s^2=e^3: %.1e;   s^2=e^2 against s^2=e^3: %.1e" % (e, d1, d2))
        worst1.append(d1)
        worst2.append(d2)
    assert worst1[-1] < 2e-2 and 3 < worst1[0] / worst1[-1] < 5          # proportional to e
    assert worst2[-1] < 3e-4 and 10 < worst2[0] / worst2[-1] < 20        # proportional to e^2
print("CHECKS PASSED")
