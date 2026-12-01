"""
Floating-point validation of Proposition 7.13 (result.md, Section 7f); not part of a proof.

At an exceptional point (aG = 0, Qnu(Gm^2 aF^2) = 0, constants of Proposition 7.11) the exact polynomials
C3, w11, e03, e12 are evaluated directly on the second-order ansatz
    K = k0 + e K1 + e^2 K2,   g = e^2 (gamma + e conj(gamma) K1/k0 + e^2 g4),   Q = (g - K')/(2 conj K)   [exact (L2)],
    K1 = A exp(i n s) + B exp(-i n s) in the kernel of the C3 row,  K2 = A2 exp(2 i n s) + B2 exp(-2 i n s)  (A2, B2 arbitrary),
on a grid in s; the Fourier coefficient at frequency 2n, divided by e^2, is compared with the prediction
    rowA(2n) A2 + rowB(2n) conj(B2) + S        of code/thin_tube5.py (file $TMPDIR/tt5_mat.pkl).
The difference must be O(e).  Also printed: the first-order parts (frequency n, divided by e), which must be O(e).
Run: python3 code/thin_tube5.py && python3 code/thin_tube5_num.py
"""
import os
import pickle
import numpy as np
import dalg
from dalg import P
import level4
from level4 import cj

d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e03c': cj(d4['e03']), 'e12': d4['e12'], 'e12c': cj(d4['e12'])}
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui')]
mat = {nm: tuple(P(d) for d in v) for nm, v in pickle.load(open(os.path.join(os.environ.get('TMPDIR', '.'), 'tt5_mat.pkl'), 'rb')).items()}
dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]

n, k0, Gm, gr, aG2, sign = 4, 1.0, 0.8, 0.35, 0.6, +1
nu = n * k0
disc = (64 * k0 ** 2 * nu ** 2 - 16 * nu ** 4) ** 2 - 4 * 384 * k0 ** 2 * nu ** 6
y = (-(64 * k0 ** 2 * nu ** 2 - 16 * nu ** 4) + sign * np.sqrt(disc)) / 768
aF = np.sqrt(y) / Gm
D = -1.5 * aF * nu ** 2 + k0 ** 2 * nu ** 4 / (32 * Gm ** 2 * aF)
U = 6 * aF * k0 ** 2 - D
dGG = D / Gm ** 2
dFG = -(2 * aF * aG2 * k0 + dGG * gr) / k0
dFF = (U - 2 * dFG * gr * k0 - dGG * gr ** 2 - 2 * aF * aG2 * gr * k0) / k0 ** 2
aFFF = 3 * aF ** 2 * (gr ** 2 + Gm ** 2) / k0 ** 2
eta, aFF = -0.3, 0.45
gam = gr + 1j * Gm
t = 0.02 * np.exp(0.4j)
A, Bb = t * (2 * Gm * aF - k0 * nu / 2), t * (2 * Gm * aF + k0 * nu / 2)      # amplitudes of K1, conj(K1) at exp(i n s)
B = np.conj(Bb)
A2, Bb2 = 0.013 - 0.004j, -0.007 + 0.011j                                      # arbitrary second-order amplitudes
B2 = np.conj(Bb2)
penv = dict(I=1j, k0=k0, k0i=1 / k0, nu=nu, nui=1 / nu, Gm=Gm, gr=gr, aF=aF, aG2=aG2, dFF=dFF, dFG=dFG, dGG=dGG, aFFF=aFFF)
pred = {nm: complex(v[0].ev(penv)) * A2 + complex(v[1].ev(penv)) * Bb2 + complex(v[2].ev(penv)) * t * t for nm, v in mat.items()}

N = 96
s = np.arange(N) * (2 * np.pi / k0) / N
kk = np.fft.fftfreq(N, d=1.0 / N) * k0                # angular frequencies


def ddx(f, j=1):
    return np.fft.ifft((1j * kk) ** j * np.fft.fft(f))


def coeff(f, m):
    return np.fft.fft(f)[m] / N


print("exceptional point: n=%d, Gm=%.2f, gr=%.2f, aG2=%.2f, aF=%.5f" % (n, Gm, gr, aG2, aF))
for e in (1e-1, 3e-2, 1e-2):
    K1 = A * np.exp(1j * nu * s) + B * np.exp(-1j * nu * s)
    K2 = A2 * np.exp(2j * nu * s) + B2 * np.exp(-2j * nu * s)
    K = k0 + e * K1 + e * e * K2
    # g4 at frequency +-2n from (L2): g4' = -2 conj(gamma) Q2 - 2 conj(g3) Q1 (the mean part is omitted: it does not affect 2n)
    Q1 = -ddx(K1) / (2 * k0)
    Q2 = (gam - ddx(K2) - 2 * np.conj(K1) * Q1) / (2 * k0)
    rhs = -2 * np.conj(gam) * Q2 - 2 * np.conj(np.conj(gam) * K1 / k0) * Q1
    rh = np.fft.fft(rhs)
    g4h = np.zeros(N, dtype=complex)
    for m in (2 * n, N - 2 * n):
        g4h[m] = rh[m] / (1j * kk[m])
    g4 = np.fft.ifft(g4h)
    g = e * e * (gam + e * np.conj(gam) * K1 / k0 + e * e * g4)
    Q = (g - ddx(K)) / (2 * np.conj(K))
    env = {'I': 1j, 'K0': K, 'Kb0': np.conj(K), 'u0': 1 / K, 'ub0': 1 / np.conj(K), 'g0': g, 'gb0': np.conj(g),
           'hF': e ** 4 * eta, 'hFF': e ** 2 * aFF, 'hFFF': aFFF, 'omF': aF / e ** 2, 'omG': aG2 / e ** 2,
           'lFF': (-aF ** 2 + e ** 2 * dFF) / e ** 4, 'lFG': dFG / e ** 4, 'lGG': dGG / e ** 6}
    for j in range(6):
        qj = ddx(Q, j) if j else Q
        env[f'Q{j}'] = qj
        env[f'Qb{j}'] = np.conj(qj)
    line1, line2 = [], []
    for nm, p in polys.items():
        val = p.ev(env)
        c1 = coeff(val, n) / e
        c2 = coeff(val, 2 * n) / (e * e)
        line1.append("%s %.1e" % (nm, abs(c1)))
        line2.append("%s %.2e" % (nm, abs(c2 - pred[nm]) / abs(pred[nm])))
    print("e=%.0e  first order (freq n)/e:  %s" % (e, "  ".join(line1)))
    print("         second harmonic: relative difference from the prediction:  %s" % "  ".join(line2))
print("predicted second-harmonic coefficients:", {k: "%.3e" % abs(v) for k, v in pred.items()})
