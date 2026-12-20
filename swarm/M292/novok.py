"""M292 check 14 (numerical, float64): Novokshenov's connection formulae for the radial sine-Gordon equation,
translated to the conic orbits, against the integrated orbits. Amplitude and phase.

Source of the formulae: Its and Prokhorov, arXiv:1506.07485, equations (1), (4)-(9) (they attribute (7) to
V. Yu. Novokshenov, 1985):
    u_xx + u_x/x + sin u = 0,   u = alpha ln x + beta + ... (x -> 0, |Im alpha| < 2),
    u = b_+ e^{ix} x^{i nu - 1/2} + b_- e^{-ix} x^{-i nu - 1/2} + ... (x -> infinity),   nu = -b_+ b_-/4,
    e^{pi nu} = sin(2 pi eta)/sin(2 pi sigma),
    b_+- = -e^{pi nu/2 -+ i pi/4} 2^{1 +- 2 i nu} (2 pi)^{-1/2} Gamma(1 -+ i nu) sin(2 pi (sigma -+ eta))/sin(2 pi eta),
    sigma = 1/4 + i alpha/8,
    eta = 1/4 + (beta + alpha ln 8)/(4 pi) + (i/(2 pi)) ln[Gamma(1/2 - i alpha/4)/Gamma(1/2 + i alpha/4)].
Translation (structure.md section 6): u = i U, alpha = -2 i r0, beta = i c0. Then
    2 pi sigma = pi (1 + r0)/2 = Theta,     2 pi eta = pi/2 + i c0'/2,     nu = c^2/16,
    U = 2 Re( B e^{i(x + nu ln x)} ) x^{-1/2} + ...,   B = -i b_+.
Test: B_num(x) = (U - i U_x) sqrt(x) e^{-i(x + nu ln x)}/2 from the integrated orbit (U_x = -2 r/x) against B:
the largest |B_num - B| over the windows x in [2700, 3000] and [10800, 12000] (2001 points each; the correction
oscillates, so a window is used). The difference should fall like 1/x, a factor 4 between the windows.
"""
import sys
import numpy as np
from scipy.special import gamma, gammaln

sys.path.insert(0, 'swarm/M292')
from p3 import forward


def predict(r0, c0):
    c0p = c0 - 6*r0*np.log(2) + 2*(gammaln((1 - r0)/2) - gammaln((1 + r0)/2))
    two_pi_sigma = np.pi*(1 + r0)/2
    two_pi_eta = np.pi/2 + 0.5j*c0p
    nu = np.log(np.sin(two_pi_eta)/np.sin(two_pi_sigma)).real/np.pi
    bp = (-np.exp(np.pi*nu/2 - 0.25j*np.pi)*2**(1 + 2j*nu)/np.sqrt(2*np.pi)*gamma(1 - 1j*nu)
          * np.sin(two_pi_sigma - two_pi_eta)/np.sin(two_pi_eta))
    bm = (-np.exp(np.pi*nu/2 + 0.25j*np.pi)*2**(1 - 2j*nu)/np.sqrt(2*np.pi)*gamma(1 + 1j*nu)
          * np.sin(two_pi_sigma + two_pi_eta)/np.sin(two_pi_eta))
    return nu, bp, bm, c0p


def main():
    print("r0, c0, c0', nu (formula), |nu + b+ b-/4|, |b- + conj(b+)|, B = -i b+ (formula), "
          "max |B_num - B| on [2700, 3000], on [10800, 12000], ratio, the second relative to |B|")
    worst_ratio = []
    for r0, c0 in [(0.0, 0.5), (0.3, 0.3), (-0.4, -1.0), (0.6, 1.5), (-0.7, 0.2), (0.2, -2.0), (0.85, 0.4),
                   (-0.5, 3.0)]:
        nu, bp, bm, c0p = predict(r0, c0)
        B = -1j*bp
        sol = forward(r0, c0, 12000.0)
        d = []
        for X in (3000.0, 12000.0):
            xs = np.linspace(0.9*X, X, 2001)
            U, r = sol.sol(np.log(xs))[:2]
            Ux = -2*r/xs
            Bn = (U - 1j*Ux)*np.sqrt(xs)*np.exp(-1j*(xs + nu*np.log(xs)))/2
            d.append(float(np.max(np.abs(Bn - B))))
        worst_ratio.append(d[0]/d[1])
        print(f"  {r0:+.2f} {c0:+.2f} {c0p:+.5f}  nu={nu:.8f}  {abs(nu + (bp*bm).real/4):.1e}  {abs(bm + np.conj(bp)):.1e}  "
              f"B={B.real:+.6f}{B.imag:+.6f}i  {d[0]:.2e}  {d[1]:.2e}  {d[0]/d[1]:.2f}  {d[1]/abs(B):.1e}")
    print(f"ratios between {min(worst_ratio):.2f} and {max(worst_ratio):.2f} (4.00 = error falling like 1/X)")


if __name__ == '__main__':
    main()
