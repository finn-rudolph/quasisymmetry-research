"""Referee spot check of M292 edge.txt (results 3, 11, 14) with the independent engine.

For every resolved row (no '*' or 'e' mark) of a sample, from (A, omega, r) recompute with review/engine.py:
r0 (sign, 1-|r0|), the sheet index m = 1 + number of zeros of J on the orbit before the point (J is ~0 at the
point itself), and the Frenet |pitch| and folded angle.  Print side by side with the lane's columns.
"""
import re
import sys
import numpy as np
sys.path.insert(0, 'swarm/M292/review')
from engine import pqr, exponent, jacobi, theta_fold_frenet

rows = []
fam = None
for line in open('swarm/M292/edge.txt'):
    if line.startswith('=='):
        fam = line[3:].split(':')[0]
        continue
    if line.startswith('   ') and line[3:4].isdigit():
        t = line.split()
        rows.append((fam, float(t[0]), float(t[1]), float(t[2]), float(t[3]), float(t[5]), t[6], int(t[9]), float(t[11])))
print(len(rows), 'resolved rows read')
# full-precision inputs from the sources (12 digits; edge.txt prints 6): my own parser of the same lines
src = []
for path in ('swarm/M185/brief/scan.txt', 'swarm/M185/brief/scan2.txt'):
    for line in open(path):
        m_ = re.search(r"coplanar: A=([-+\d.e]+) r=([-+\d.e]+) x=([-+\d.e]+)", line)
        if m_:
            A_, r_, x_ = (float(t) for t in m_.groups()); src.append((A_, np.sqrt(x_), r_))   # x = n^2 = omega^2
for line in open('swarm/M278/closure_scan2.txt'):
    m_ = re.search(r"MEET A=([-+\d.]+) v=([-+\d.]+) W=([-+\d.]+)", line)
    if m_:
        A_, v_, W_ = (float(t) for t in m_.groups()); src.append((A_, W_, v_))


def full(A, w, r):
    c = [t for t in src if abs(t[0] - A) < 1e-6 and abs(t[1] - w) < 1e-6 and abs(t[2] - r) < 1e-5]
    return c[0] if len(c) == 1 else None

sel = []
for f in ('Gamma_0', 'Gamma_1', 'Gamma_3 alpha', 'Gamma_3 beta'):
    R = [r for r in rows if r[0] == f]
    idx = np.unique(np.linspace(0, len(R) - 1, min(len(R), 8)).round().astype(int))
    sel += [R[i] for i in idx]
print(f'{"family":>14} {"A":>10} {"omega":>9} {"r":>9} | lane: {"1-|r0|":>11} {"sgn":>3} {"m":>4} | '
      f'ref: {"1-|r0|":>11} {"sgn":>3} {"m":>4} {"J(x)":>9} {"|pitch|":>9} {"fold/pi":>8} {"fold(r0)/pi":>11}')
bad = 0
for (f, A, w, r, x, om, sg, m, J) in sel:
    fu = full(A, w, r)
    if fu is None:
        print('no unique source row for', f, A, w, r); continue
    A, w, r = fu
    p, q, rr = pqr(A, w, r*w)
    r0, _, _ = exponent(p, q, rr)
    sol, _ = jacobi(p, q, rr, dense=True)
    ss = np.linspace(sol.t[0], sol.t[-1] - 1e-3, 2000000)
    Js = sol.sol(ss)[3]
    nz = int(np.sum(np.sign(Js[1:]) != np.sign(Js[:-1])))
    thf, pitch, _, _ = theta_fold_frenet(A, w, r*w)
    th0 = np.pi/2*(1 + r0); th0 = min(th0, np.pi - th0)
    ok = (nz + 1 == m) and (('+' if r0 > 0 else '-') == sg) and abs(1 - abs(r0) - om) < 1e-4*om
    bad += not ok
    print(f'{f:>14} {A:10.6f} {w:9.6f} {r:+9.5f} |       {om:11.6e} {sg:>3} {m:4d} | '
          f'     {1-abs(r0):11.6e} {"+" if r0 > 0 else "-":>3} {nz+1:4d} {sol.y[3,-1]:+9.1e} {pitch:9.1e} '
          f'{thf/np.pi:8.6f} {th0/np.pi:11.6f} {"" if ok else "  <-- MISMATCH"}')
print('mismatches:', bad, 'of', len(sel))
