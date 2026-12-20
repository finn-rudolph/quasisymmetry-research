"""Referee check of M292 Lemma 3'' (exact tail at the edge) on the near-parallel recorded meetings, and of the
sawtooth limit at the helix face.  Engine: review/engine.py (my implementation of the tail)."""
import re
import sys
import numpy as np
sys.path.insert(0, 'swarm/M292/review')
from engine import pqr, exponent_edge, theta_fold_frenet

src = []
for path in ('swarm/M185/brief/scan.txt', 'swarm/M185/brief/scan2.txt'):
    for line in open(path):
        m_ = re.search(r"coplanar: A=([-+\d.e]+) r=([-+\d.e]+) x=([-+\d.e]+)", line)
        if m_:
            A_, r_, x_ = (float(t) for t in m_.groups()); src.append((A_, np.sqrt(x_), r_))
print('(a) recorded meetings with 1.015 < A < 1.06 (M185 scans): 1-|r0| by the exact tail vs the Frenet angle')
print(f'{"A":>10} {"omega":>9} {"r":>10} | {"1-|r0| tail":>12} {"kappa":>9} | {"2*fold/pi Frenet":>16} {"|pitch|":>9} | '
      f'{"1-|r0| dr":>10}')
for (A, w, r) in sorted(src):
    if not (1.015 < A < 1.06):
        continue
    p, q, rr = pqr(A, w, r*w)
    r0, kap, s_end, st = exponent_edge(p, q, rr)
    thf, pitch, _, _ = theta_fold_frenet(A, w, r*w)
    h = 1e-7
    J = (exponent_edge(p, q, rr + h)[0] - exponent_edge(p, q, rr - h)[0])/(2*h)
    print(f'{A:10.6f} {w:9.6f} {r:+10.5f} | {1-abs(r0):12.6e} {kap:9.6f} | {2*thf/np.pi:16.6e} {pitch:9.1e} | '
          f'pi*J/w={np.pi*J/w:+.1e} (status {st}, s_end={s_end:.0f})')

print('\n(b) sawtooth at the face: q = 1e-6, kappa = sqrt((1-r)^2+p^2); r0 vs (-1)^n (1+2n-kappa), n = floor(kappa/2)')
for (p, r) in [(0.3, 0.2), (0.9, -0.4), (2.0, -1.3), (1.2, -4.1), (6.0, 0.0), (0.5, 0.9)]:
    q = 1e-6
    kap = np.sqrt((1 - r)**2 + p*p); n = int(np.floor(kap/2))
    pred = (-1)**n*(1 + 2*n - kap)
    r0, _, _, st = exponent_edge(p, q, r)
    print(f'  p={p} r={r:+.2f} kappa={kap:.6f}: r0 = {r0:+.8f}, sawtooth {pred:+.8f}, diff {abs(r0-pred):.1e} (status {st})')
