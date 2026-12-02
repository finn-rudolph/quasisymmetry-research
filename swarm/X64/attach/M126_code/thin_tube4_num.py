"""
Floating-point validation of the linearisation in Proposition 7.12 and of the bookkeeping in Theorem 9' (result.md,
Section 7f); not part of a proof.

For case-II constants with a_G != 0 (and arbitrary correction constants dFG, dGG, eta, aFF, aFFF) the exact polynomials
C3, w11, e03, e12 are evaluated directly on the first-order ansatz
    K = k0 + e K1,   g = s^2 (gamma + e conj(gamma) K1/k0),   Q = (g - K')/(2 conj K),     s^2 = e^p  (the scale of W),
    K1 = A exp(i n s) + B exp(-i n s) with (A, conj B) in the kernel of the C3-row,
with the constants scaled by s, and the combinations
    X1 = 2i K Kb^2 e12 - Qb K^2 w11,   X2 = e03 - s^-2 aG d K^2/(6 Kb |K|^4) C3 - m0 w11/(2i |K|^2)
are formed numerically.  Their Fourier coefficients at the frequency n, divided by e, are compared with the first-order
values computed symbolically by code/thin_tube4.py (file $TMPDIR/tt4_val.pkl).

 p = 2 (Proposition 7.12):  the relative difference is O(e^2).
 p >= 3 (Theorem 9'):  h_F is then of order e^(p+2), i.e. eta = hF/s^4 = etahat e^(2-p) is large, and with it aFF and
        aFFF, along the direction v = (aFFF, aFF, eta) = (3 al0, 2 aF, 1).  By code/thin_tube7.py the large part enters X1, X2
        only as  eta * (-3i |K|^6 J)  and  eta * (-(1/2) K^3 J),  J = 2 aG I3 + al0.  On the ansatz (which is not a solution:
        J is of second order there, whereas J = O(s^2) on solutions) the raw first-order parts are changed for p >= 4,
        and after subtraction of these two terms (J evaluated numerically) they agree again with the symbolic values.
 p = 1 (Theorem 10):  W-scale e, larger than the squared deviation; Q has a constant part of order e.  The first-order
        parts still agree with the symbolic values, with relative differences proportional to e.
Run: python3 code/thin_tube4.py && python3 code/thin_tube4_num.py
"""
import os
import pickle
import numpy as np
import dalg
from dalg import P
import level4

d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e12': d4['e12']}
dalg.INV_PAIRS[:] = [('k0', 'k0i')]
dd = pickle.load(open(os.path.join(os.environ.get('TMPDIR', '.'), 'tt4_val.pkl'), 'rb'))
val = {k: P(v) for k, v in dd['val'].items()}
dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]

n, k0, Gm, gr, aF = 3, 1.3, 0.8, -0.45, 0.9
dFG, dGG, eta, aFF, aFFF = 0.35, -0.7, 0.4, -0.25, 1.1
nu = n * k0
gam = gr + 1j * Gm
N = 64
sgrid = np.arange(N) * (2 * np.pi / k0) / N
kk = np.fft.fftfreq(N, d=1.0 / N) * k0


def ddx(f, j=1):
    return np.fft.ifft((1j * kk) ** j * np.fft.fft(f))


def run(p, aG, etahat, label):
    al0 = (2 * aF * aG * gr * k0 + aG ** 2 * abs(gam) ** 2) / k0 ** 2
    penv = dict(I=1j, k0=k0, k0i=1 / k0, nu=nu, Gm=Gm, gr=gr, aF=aF, aG=aG, dFG=dFG, dGG=dGG, eta=eta, aFF=aFF, aFFF=aFFF)
    b = aF * k0 + aG * gr
    cA = -2 * Gm * b * k0 * nu + 2j * Gm ** 2 * aG * k0 * nu - 0.5 * k0 ** 3 * nu ** 2
    cB = 2 * Gm * b * k0 * nu + 2j * Gm ** 2 * aG * k0 * nu - 0.5 * k0 ** 3 * nu ** 2
    t = 0.03 * np.exp(0.7j)
    A, Bb = t * cB, -t * cA                      # amplitudes of K1 and conj(K1) at exp(i n s)
    B = np.conj(Bb)
    pred = {k: complex(v.ev(penv)) * t for k, v in val.items()}
    print(label)
    out = []
    for e in (3e-2, 1e-2, 3e-3):
        s2 = e ** p
        big = etahat * e ** 2 / s2               # large part of eta = hF/s^4 when hF = etahat e^(p+2)
        K1 = A * np.exp(1j * nu * sgrid) + B * np.exp(-1j * nu * sgrid)
        K = k0 + e * K1
        G = gam + e * np.conj(gam) * K1 / k0
        g = s2 * G
        Q = (g - ddx(K)) / (2 * np.conj(K))
        env = {'I': 1j, 'K0': K, 'Kb0': np.conj(K), 'u0': 1 / K, 'ub0': 1 / np.conj(K), 'g0': g, 'gb0': np.conj(g),
               'hF': s2 ** 2 * (eta + big), 'hFF': s2 * (aFF + 2 * aF * big), 'hFFF': aFFF + 3 * al0 * big,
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
        pK = abs(K) ** 2
        I3 = 4 * ddx(abs(Q) ** 2).real / pK - (Kb ** 2 * Q).real / pK - aF * (G / K).real - 0.5 * aG * abs(G / K) ** 2
        J = 2 * aG * I3 + al0
        X1c = X1 - big * (-3j * pK ** 3 * J)
        X2c = X2 - big * (-0.5 * K ** 3 * J)
        line, rels, relc = [], [], []
        for nm, x, xc in (('E1', X1, X1c), ('E2', X2, X2c)):
            f, fc = np.fft.fft(x) / N, np.fft.fft(xc) / N
            r0 = abs(f[n] / e - pred[nm]) / abs(pred[nm])
            r1 = abs(fc[n] / e - pred[nm]) / abs(pred[nm])
            rels.append(r0)
            relc.append(r1)
            line.append("%s: raw %.1e, after subtracting eta c_j J %.1e" % (nm, r0, r1))
        print("   e=%.0e   mode n, relative difference:  %s" % (e, ";   ".join(line)))
        out.append((max(rels), max(relc)))
    return out


r = run(2, 0.6, 0.0, "p = 2, aG = 0.6 (Proposition 7.12)")
assert r[-1][0] < 5e-3
for p_ in (3, 4, 5):
    r = run(p_, 0.6, 0.7, "p = %d, aG = 0.6, large constants along v with etahat = 0.7 (Theorem 9')" % p_)
    assert r[-1][1] < 5e-3 and r[-1][1] < r[0][1] / 10
    if p_ >= 4:
        assert r[-1][0] > 5e-2            # the raw values are changed: the ansatz is not a solution
r = run(4, 0.0, 0.7, "p = 4, aG = 0, large constants along v with etahat = 0.7")
assert r[-1][0] < 5e-3
# Theorem 10: W-scale LARGER than the squared deviation (s^2 = e, deviation e): the first-order parts are still those
# of E1, E2, now with relative corrections of the order of s^2 = e (Q then has a constant part of the order of e)
for aG_ in (0.6, 0.0):
    r = run(1, aG_, 0.0, "p = 1 (W-scale e, deviation e), aG = %.1f (Theorem 10)" % aG_)
    assert r[-1][0] < 5e-2 and r[-1][0] < r[0][0] / 5
print("CHECKS PASSED")
