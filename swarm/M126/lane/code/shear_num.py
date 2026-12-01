"""
Floating-point validation of Proposition 7.15(c) and of Step 3 of Theorem 9'' (result.md, Section 7f); not part of a proof.

The exact polynomials C3, w11, e03, e12 are evaluated directly, with the ORIGINAL constants computed from the sheared
ones by the formulas of Proposition 7.15, on the sheared first-order ansatz
    K = k0 + e K1,   G = gamma + e conj(gamma) K1/k0,   g = c1 K + s^2 G,   Q = (g - K')/(2 conj K),
    s^2 = e^q (the scale of W),   c1 = chat e^p (real),   p < q,   so that c1/s^2 is large,
    K1 = A exp(i n s) + B exp(-i n s) with (A, conj B) in the kernel of the C3-row,
with large constants eta v added as in code/thin_tube4_num.py.  The combinations X1, X2 of Proposition 7.12 are formed
numerically.  Their Fourier coefficients at the frequency n, divided by e, are compared with the symbolic first-order
values of E1, E2 (file $TMPDIR/tt4_val.pkl, written by code/thin_tube4.py):
  * raw: they differ (by the large factor c1/s^2 times first-order terms);
  * after subtraction of the singular terms  (c1/s^2)(Lam_j Ih + M_j al0)  of Proposition 7.15(c) and of  eta c_j Jt,
    evaluated numerically on the same ansatz, they agree up to relative differences that decrease with e.
(e is not taken below 10^-2: single monomials of the raw polynomials are of size e^(2p-3q), and the differences are
formed in double precision.)
Run: python3 code/thin_tube4.py && python3 code/shear_num.py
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


def run(p, q, aG, etahat, chat, label):
    al0 = (2 * aF * aG * gr * k0 + aG ** 2 * abs(gam) ** 2) / k0 ** 2
    penv = dict(I=1j, k0=k0, k0i=1 / k0, nu=nu, Gm=Gm, gr=gr, aF=aF, aG=aG, dFG=dFG, dGG=dGG, eta=eta, aFF=aFF, aFFF=aFFF)
    b = aF * k0 + aG * gr
    cA = -2 * Gm * b * k0 * nu + 2j * Gm ** 2 * aG * k0 * nu - 0.5 * k0 ** 3 * nu ** 2
    cB = 2 * Gm * b * k0 * nu + 2j * Gm ** 2 * aG * k0 * nu - 0.5 * k0 ** 3 * nu ** 2
    t = 0.03 * np.exp(0.7j)
    A, Bb = t * cB, -t * cA
    B = np.conj(Bb)
    pred = {k: complex(v.ev(penv)) * t for k, v in val.items()}
    print(label)
    out = []
    for e in (4e-2, 2e-2, 1e-2):
        s2, c1 = e ** q, chat * e ** p
        big = etahat * e ** 2 / s2
        eta_, aFF_, aFFF_ = eta + big, aFF + 2 * aF * big, aFFF + 3 * al0 * big
        # original constants from the sheared ones (Proposition 7.15)
        omG = aG / s2 ** 2
        omF = aF / s2 - c1 * omG
        bFF, bFG, bGG = al0 - aF ** 2, -2 * aF * aG + s2 * dFG, -2 * aG ** 2 + s2 * dGG
        lGG = bGG / s2 ** 4
        lFG = bFG / s2 ** 3 - c1 * lGG
        lFF = bFF / s2 ** 2 - 2 * c1 * bFG / s2 ** 3 + c1 ** 2 * lGG
        hF = c1 ** 2 + s2 ** 2 * eta_
        hFF = s2 * aFF_ - 2 * c1 * hF * omG - c1 ** 2 * omF
        hFFF = aFFF_ - 3 * c1 * (hFF * omG + 2 * hF * lFG) - 3 * c1 ** 2 * (lFF + hF * omG ** 2 + hF * lGG) - c1 ** 3 * (2 * lFG + omF * omG)
        K1 = A * np.exp(1j * nu * sgrid) + B * np.exp(-1j * nu * sgrid)
        K = k0 + e * K1
        G = gam + e * np.conj(gam) * K1 / k0
        g = c1 * K + s2 * G
        Q = (g - ddx(K)) / (2 * np.conj(K))
        env = {'I': 1j, 'K0': K, 'Kb0': np.conj(K), 'u0': 1 / K, 'ub0': 1 / np.conj(K), 'g0': g, 'gb0': np.conj(g),
               'hF': hF, 'hFF': hFF, 'hFFF': hFFF, 'omF': omF, 'omG': omG, 'lFF': lFF, 'lFG': lFG, 'lGG': lGG}
        for j in range(6):
            qj = ddx(Q, j) if j else Q
            env[f'Q{j}'] = qj
            env[f'Qb{j}'] = np.conj(qj)
        v = {nm: pl.ev(env) for nm, pl in polys.items()}
        Kb, Gb, Qb = np.conj(K), np.conj(G), np.conj(Q)
        d = G * Kb - Gb * K
        pK = abs(K) ** 2
        m0 = (K ** 3 * Qb / Kb ** 2 - 2 * K * Q) / 3
        X1 = 2j * K * Kb ** 2 * v['e12'] - Qb * K ** 2 * v['w11']
        X2 = v['e03'] - aG * d * K ** 2 / (6 * Kb * pK ** 2) * v['C3'] / s2 - m0 * v['w11'] / (2j * pK)
        I3 = 4 * ddx(abs(Q) ** 2).real / pK - (Kb ** 2 * Q).real / pK - aF * (G / K).real - 0.5 * aG * abs(G / K) ** 2
        Ih = I3 - 2 * c1 * abs(Q) ** 2 / pK + 1.5 * c1
        Jt = 2 * aG * Ih + al0
        two = 2 * G * Kb + Gb * K
        Lam1, M1 = 2j * pK ** 2 * two * aG - 6j * pK ** 3 * aF, -2j * pK ** 2 * two
        Lam2, M2 = K ** 2 / (3 * Kb) * two * aG - K ** 3 * aF, -K ** 2 / (3 * Kb) * two
        X1c = X1 - (c1 / s2) * (Lam1 * Ih + M1 * al0) - big * (-3j * pK ** 3 * Jt)
        X2c = X2 - (c1 / s2) * (Lam2 * Ih + M2 * al0) - big * (-0.5 * K ** 3 * Jt)
        line, rels, relc = [], [], []
        for nm, x, xc in (('E1', X1, X1c), ('E2', X2, X2c)):
            f, fc = np.fft.fft(x) / N, np.fft.fft(xc) / N
            r0 = abs(f[n] / e - pred[nm]) / abs(pred[nm])
            r1 = abs(fc[n] / e - pred[nm]) / abs(pred[nm])
            rels.append(r0)
            relc.append(r1)
            line.append("%s: raw %.1e, after subtraction %.1e" % (nm, r0, r1))
        print("   e=%.0e  c1/s^2=%.0e   mode n, relative difference:  %s" % (e, c1 / s2, ";   ".join(line)))
        out.append((max(rels), max(relc)))
    return out


for (p_, q_, aG_, eh, ch) in ((3, 4, 0.6, 0.0, 0.8), (3, 4, 0.6, 0.7, 0.8), (2, 3, 0.6, 0.7, -0.5), (3, 4, 0.0, 0.7, 0.8)):
    r = run(p_, q_, aG_, eh, ch, "g = c1 K + s^2 G with c1 = %.1f e^%d, s^2 = e^%d, aG = %.1f, etahat = %.1f" % (ch, p_, q_, aG_, eh))
    assert r[-1][1] < 3e-2 and r[-1][1] < r[0][1] / 5, r
    assert r[-1][0] > 1.0, r                # the raw values are dominated by the singular terms
print("CHECKS PASSED")
