"""Referee check of M292 Theorems 2, 3, 4 with the independent engine (review/engine.py).

(a) Theorem 3: folded Frenet angle  vs  fold(pi/2 (1 + r0)),  r0 from the backward flow.
(b) Theorem 4: Frenet |pitch| (length)  vs  pi |J| / w,  and J vs the finite difference d r0 / d r at fixed (p, q).
(c) Theorem 2: Frenet angle along the flow written in the brief's variables
        rho_s = 2 r sinh rho,  (log w)_s = r cosh rho - 1,  r_s = 1/w^2   (derived in lax_ref.py from V).
(d) Corollary 5 (Sturm): first zeros of J against Bessel zeros j_{0,m} on a few orbits.
"""
import sys
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jn_zeros
sys.path.insert(0, 'swarm/M292/review')
from engine import theta_fold_frenet, pqr, exponent, jacobi

rng = np.random.default_rng(20261220)
fold = lambda th: min(th % np.pi, np.pi - th % np.pi)
t0 = time.time()

print('(a,b) random points (A, w, alpha): A in (1.05, 12), w in (0.2, 2), alpha/w in (-1.5, 1.5)')
print(f'{"A":>9} {"w":>7} {"alpha":>8} | {"r0":>11} {"Th_fold/pi Frenet":>18} {"fold(pi(1+r0)/2)/pi":>20} {"diff":>8} |'
      f' {"|pitch|":>11} {"pi|J|/w":>11} {"rel":>8} | {"J":>10} {"dr0/dr":>10}')
worst_a = worst_b = worst_c = 0.0
pts = []
for i in range(24):
    A = float(np.exp(rng.uniform(np.log(1.05), np.log(12))))
    w = float(rng.uniform(0.2, 2.0))
    alpha = float(rng.uniform(-1.5, 1.5))*w
    pts.append((A, w, alpha))
for (A, w, alpha) in pts:
    thf, pitch, R, t = theta_fold_frenet(A, w, alpha)
    p, q, r = pqr(A, w, alpha)
    r0, _, _ = exponent(p, q, r)
    thp = fold(np.pi/2*(1 + r0))
    sol, _ = jacobi(p, q, r)
    J = sol.y[3, -1]
    h = 1e-6
    d = (exponent(p, q, r + h)[0] - exponent(p, q, r - h)[0])/(2*h)
    da = abs(thf - thp)/np.pi
    db = abs(pitch - np.pi*abs(J)/w)/max(1e-300, np.pi*abs(J)/w)
    dc = abs(J - d)
    worst_a = max(worst_a, da); worst_b = max(worst_b, db if abs(J) > 1e-3 else 0); worst_c = max(worst_c, dc)
    print(f'{A:9.5f} {w:7.4f} {alpha:+8.4f} | {r0:+.8f} {thf/np.pi:18.12f} {thp/np.pi:20.12f} {da:8.1e} |'
          f' {pitch:11.6e} {np.pi*abs(J)/w:11.6e} {db:8.1e} | {J:+10.6f} {d:+10.6f}')
print(f'max |angle diff|/pi = {worst_a:.1e};  max rel pitch diff (|J|>1e-3) = {worst_b:.1e};  '
      f'max |J - dr0/dr| = {worst_c:.1e}   [{time.time()-t0:.0f} s]')

print('\n(c) Frenet angle along the flow, (i) in (log p, log q, r), (ii) in the brief chart (rho, log w, r)')
from engine import to_Awalpha, _flow


def flow(s, y):
    rho, lw, r = y
    w = np.exp(lw)
    return [2*r*np.sinh(rho), r*np.cosh(rho) - 1, 1/w**2]


for (A, w, alpha) in [(1.9206, 0.8136, 0.3840), (5.3, 0.2, -0.7), (1.3, 1.1, -0.4), (3.0, 0.6, 0.55)]:
    p, q, r = pqr(A, w, alpha)
    y0 = [np.log(p), np.log(q), r]
    vals = []
    for s1 in [-3.0, -2.0, -1.0, -0.5, 0.0, 0.3, 0.6, 1.0]:
        if s1 == 0.0:
            y = y0
        else:
            y = solve_ivp(_flow, (0, s1), y0, method='DOP853', rtol=1e-13, atol=1e-14).y[:, -1]
        pp, qq, rr = np.exp(y[0]), np.exp(y[1]), y[2]
        if pp <= qq:
            continue                      # mirror family (U < 0): not in the brief's chart
        Ai, wi, ai = to_Awalpha(pp, qq, rr)
        thf, pitch, _, _ = theta_fold_frenet(Ai, wi, ai)
        vals.append((s1, Ai, wi, rr, thf, pitch))
    ths = np.array([v[4] for v in vals])
    # (ii) brief chart, short times only (it leaves the chart where U crosses 0)
    sol = solve_ivp(flow, (0, -0.25), [np.arccosh(A), np.log(w), alpha/w], method='DOP853', rtol=1e-13, atol=1e-14)
    rho, lw, rr = sol.y[:, -1]
    th2, _, _, _ = theta_fold_frenet(np.cosh(rho), np.exp(lw), rr*np.exp(lw))
    print(f'  start (A,w,alpha)=({A},{w},{alpha}): {len(vals)} points, s in [{vals[0][0]},{vals[-1][0]}]; '
          f'spread of folded angle/pi = {np.ptp(ths)/np.pi:.1e}; '
          f'A in {min(v[1] for v in vals):.4f}..{max(v[1] for v in vals):.4f}; '
          f'|pitch| in {min(v[5] for v in vals):.3e}..{max(v[5] for v in vals):.3e};  '
          + (f'brief chart at s=-0.25: diff {abs(th2-ths[0+[v[0] for v in vals].index(0.0)])/np.pi:.1e}' if sol.status == 0 and np.isfinite(rho) and rho < 30 else f'brief chart left before s=-0.25 (solver status {sol.status}, rho={rho:.3g} at s={sol.t[-1]:.4f})'))

print('\n(d) Sturm: zeros x_m of J on orbits vs Bessel zeros j_{0,m}')
j0 = jn_zeros(0, 8)
for (A, w, alpha) in pts[:6]:
    p, q, r = pqr(A, w, alpha)
    sol, r0 = jacobi(p, q, r, s_end=np.log(j0[-1]) + 0.05, dense=True)
    ss = np.linspace(sol.t[0], sol.t[-1], 400000)
    Js = sol.sol(ss)[3]
    idx = np.where(np.sign(Js[1:]) != np.sign(Js[:-1]))[0]
    xs = np.exp(ss[idx])
    print(f'  r0={r0:+.4f}: x_m = ' + ' '.join(f'{v:.4f}' for v in xs[:8]) + '\n            j0m = '
          + ' '.join(f'{v:.4f}' for v in j0[:len(xs[:8])]) + f'   all x_m < j0m: {bool(np.all(xs[:8] < j0[:len(xs[:8])]))}')
print(f'done [{time.time()-t0:.0f} s]')
