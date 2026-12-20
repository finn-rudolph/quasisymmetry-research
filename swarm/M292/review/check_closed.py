"""Referee check of M292 Corollary 6 (closed curves <-> (p/q, c0, m)) with the independent engine.

For given r0 = 2p/q - 1 and c0: start the orbit at s = -60 from the asymptotic data, integrate forward with the
Jacobi field (J = 1, J_s = 0 at the start), stop at the m-th zero of J.  Convert (p, q, r) there to (A, w, alpha)
(or to the mirror family if p < q, reported and skipped), and integrate the Frenet equations over qd cells:
the curve closes iff g(qd*P) = 0 and F(qd*P) = I.  Also report the closure defect after fewer cells.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, 'swarm/M292/review')
from engine import orbit_from_data, to_Awalpha, frenet_cell
from fractions import Fraction


def rhs(s, y):
    P, Q, rr, J, Js = y
    p2, q2 = np.exp(2*P), np.exp(2*Q)
    return [1 - rr, 1 + rr, p2 - q2, Js, -2*(p2 + q2)*J]


def mth_zero(r0, c0, m, s_start=-60.0):
    ev = lambda s, y: y[3]
    ev.direction = 0
    sol = solve_ivp(rhs, (s_start, 8.0), orbit_from_data(r0, c0, s_start) + [1.0, 0.0], method='DOP853',
                    rtol=1e-13, atol=1e-15, events=ev)
    se, ye = sol.t_events[0], sol.y_events[0]
    if len(se) < m:
        return None
    return se[m - 1], ye[m - 1]


print(f'{"p/q":>5} {"c0":>6} {"m":>2} | {"x_m":>9} {"A":>10} {"w":>9} {"alpha":>10} | '
      f'{"|g(qP)|":>9} {"|F(qP)-I|":>9} | min over k<q of |F(kP)-I|')
worst = 0.0
for frac in [Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(1, 4), Fraction(3, 5), Fraction(2, 7)]:
    r0 = float(2*frac - 1)
    for c0 in [-1.0, 0.0, 0.7, 2.0]:
        for m in [1, 2, 3]:
            res = mth_zero(r0, c0, m)
            if res is None:
                print(f'{str(frac):>5} {c0:6.2f} {m:2d} | no zero found'); continue
            s, y = res
            p, q, rr = np.exp(y[0]), np.exp(y[1]), y[2]
            if p <= q:
                print(f'{str(frac):>5} {c0:6.2f} {m:2d} | x={np.exp(s):.5f}: mirror family (U<0), skipped')
                continue
            A, w, alpha = to_Awalpha(p, q, rr)
            qd = frac.denominator
            F, g = frenet_cell(A, w, alpha, ncell=qd)
            dg, dF = np.linalg.norm(g), np.linalg.norm(F - np.eye(3))
            mins = min(np.linalg.norm(frenet_cell(A, w, alpha, ncell=k)[0] - np.eye(3)) for k in range(1, qd))
            worst = max(worst, dg, dF)
            print(f'{str(frac):>5} {c0:6.2f} {m:2d} | {np.exp(s):9.5f} {A:10.6f} {w:9.6f} {alpha:+10.6f} | '
                  f'{dg:9.1e} {dF:9.1e} | {mins:.3f}')
print(f'worst closure defect {worst:.1e}')
