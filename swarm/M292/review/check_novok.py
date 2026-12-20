"""Referee check of M292 result 9 (Novokshenov's connection formula, translated), with my own integrator.

Source formulas (Its-Prokhorov, arXiv:1506.07485v4, eqs (4)-(9), read from the PDF): for u'' + u'/x + sin u = 0,
u = alpha ln x + beta + O(x^{2-|Im alpha|}) at 0, |Im alpha| < 2, and in the open set (9) (which contains all pure
imaginary pairs with |alpha| < 2):
   u = b+ e^{ix} x^{i nu - 1/2} + b- e^{-ix} x^{-i nu - 1/2} + ...,   nu = -b+ b-/4,
   e^{pi nu} = sin(2 pi eta)/sin(2 pi sigma),
   b+- = -e^{pi nu/2 -+ i pi/4} 2^{1 +- 2 i nu} Gamma(1 -+ i nu)/sqrt(2 pi) * sin 2pi(sigma -+ eta)/sin(2 pi eta),
   sigma = 1/4 + i alpha/8,  eta = 1/4 + (beta + alpha ln 8)/(4 pi) + (i/(2 pi)) ln[Gamma(1/2 - i alpha/4)/Gamma(1/2 + i alpha/4)].
Here u = i U, alpha = -2 i r0, beta = i c0.  So U = -i u ~ 2 Re(B e^{i(x + nu ln x)})/sqrt(x), B = -i b+.
Test: integrate U'' + U'/x + sinh U = 0 from the data (r0, c0) and compare
   B_num(x) = (1/2)(U - i U_x) sqrt(x) e^{-i(x + nu ln x)}   with B, at x ~ 1000, 4000, 16000;
and the lane's real form sin Theta = cosh(c0'/2) e^{-pi c^2/16}, c^2 = 16 nu.
"""
import sys
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
sys.path.insert(0, 'swarm/M292/review')
from engine import orbit_from_data, _flow

mp.mp.dps = 30


def predicted(r0, c0):
    al = -2j*r0; be = 1j*c0
    sig = mp.mpf(1)/4 + 1j*al/8
    eta = mp.mpf(1)/4 + (be + al*mp.log(8))/(4*mp.pi) + 1j/(2*mp.pi)*mp.log(mp.gamma(0.5 - 1j*al/4)/mp.gamma(0.5 + 1j*al/4))
    nu = mp.log(mp.sin(2*mp.pi*eta)/mp.sin(2*mp.pi*sig))/mp.pi
    bp = -mp.exp(mp.pi*nu/2 - 1j*mp.pi/4)*mp.power(2, 1 + 2j*nu)*mp.gamma(1 - 1j*nu)/mp.sqrt(2*mp.pi) \
        * mp.sin(2*mp.pi*(sig - eta))/mp.sin(2*mp.pi*eta)
    bm = -mp.exp(mp.pi*nu/2 + 1j*mp.pi/4)*mp.power(2, 1 - 2j*nu)*mp.gamma(1 + 1j*nu)/mp.sqrt(2*mp.pi) \
        * mp.sin(2*mp.pi*(sig + eta))/mp.sin(2*mp.pi*eta)
    # lane's real form
    c0p = c0 - 6*r0*mp.log(2) + 2*mp.log(mp.gamma((1 - r0)/2)/mp.gamma((1 + r0)/2))
    lane = mp.cosh(c0p/2)/mp.sin(mp.pi*(1 + r0)/2)
    return complex(nu), complex(bp), complex(bm), complex(sig), complex(eta), float(c0p), float(lane)


def integrate(r0, c0, xs):
    y = solve_ivp(_flow, (-60.0, 0.0), orbit_from_data(r0, c0), method='DOP853', rtol=1e-13, atol=1e-15).y[:, -1]
    U0 = y[0] - y[1]; Ux0 = -2*y[2]          # at x = 1: U_x = U_s/x = -2 r
    sol = solve_ivp(lambda x, z: [z[1], -z[1]/x - np.sinh(z[0])], (1.0, xs[-1]), [U0, Ux0], method='DOP853',
                    rtol=1e-12, atol=1e-14, dense_output=True)
    return sol


print('orbit (r0, c0) | nu  | Im(nu)  | |b- + conj(b+)| | lane: e^{pi nu} vs cosh(c0p/2)/sin Theta | '
      'max_window |B_num - B|/|B| at x ~ 1e3, 4e3, 1.6e4 (ratios)')
for (r0, c0) in [(0.0, 0.5), (0.3, -1.0), (-0.5, 0.8), (0.7, 0.0), (-0.85, -0.6), (0.2, 3.0)]:
    nu, bp, bm, sig, eta, c0p, lane = predicted(r0, c0)
    B = -1j*bp
    X = [1000.0, 4000.0, 16000.0]
    sol = integrate(r0, c0, [X[-1] + 20])
    errs = []
    for x0 in X:
        xx = np.linspace(x0, x0 + 4*np.pi, 400)
        U, Ux = sol.sol(xx)
        Bn = 0.5*(U - 1j*Ux)*np.sqrt(xx)*np.exp(-1j*(xx + nu.real*np.log(xx)))
        errs.append(np.max(abs(Bn - B))/abs(B))
    print(f'({r0:+.2f},{c0:+.2f}) | {nu.real:.10f} | {nu.imag:.0e} | {abs(bm + np.conj(bp)):.0e} | '
          f'{np.exp(np.pi*nu.real):.12f} vs {lane:.12f} | '
          + ' '.join(f'{e:.2e}' for e in errs) + f'  ({errs[0]/errs[1]:.2f}, {errs[1]/errs[2]:.2f})')
