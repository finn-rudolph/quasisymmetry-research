"""M45: for every sign change of rho_k in the scan files, refine the root (brentq, float64 monodromy) and run the
second-order extension test. Output: one line per exceptional torus.

Usage:  swarm/sw run M45 swarm/M45/batch2.py [skip] > swarm/M45/runs/batch2.txt    (skip: number of jobs to skip)
"""
import re
import sys
import glob
import numpy as np
import sympy as sp
from scipy.optimize import brentq
sys.path.insert(0, 'swarm/M45')
import scan as sc
import secondorder as so

jobs = []
for path in sorted(glob.glob('swarm/M45/runs/scan2_k*.txt')):
    m = re.search(r'scan2_k(\d+)(?:_c(\w+))?\.txt', path)
    kv = int(m.group(1))
    c = (m.group(2) or '2').replace('o', '/')
    if kv == 1:
        continue
    prev = None
    for line in open(path):
        mm = re.match(r's = ([\d.]+) .* rho = ([-+\d.e]+)', line)
        if not mm:
            continue
        s, rho = float(mm.group(1)), float(mm.group(2))
        if prev is not None and prev[1] * rho < 0:
            jobs.append((kv, c, prev[0], s))
        prev = (s, rho)

print(f'{len(jobs)} sign changes; columns: k, c, s*, k q, smallest singular values of the first-order collocation, '
      f'obstruction |r|_max / largest term, L2(r), smallest singular value of the h-system')
skip = int(sys.argv[1]) if len(sys.argv) > 1 else 0
for kv, c, sa, sb in jobs[skip:]:
    cf = float(sp.Rational(c))
    try:
        root = brentq(lambda s: sc.rho((s, kv, cf))[2].imag, sa, sb, xtol=1e-14, rtol=1e-14)
    except Exception as e:
        print(f'k = {kv} c = {c} bracket ({sa}, {sb}): root finding failed: {e}', flush=True)
        continue
    q = sc.rho((root, kv, cf))[1]
    N = 81 if root < 0.5 else (141 if root < 0.72 else 181)
    kers, S = so.kernel_first_order(root, kv, N, c)
    if not kers:
        print(f'k = {kv} c = {c} s* = {root:.12f} kq = {kv * q:.5f}: no numerical kernel at N = {N} '
              f'(smallest singular values {S[0]:.2e} {S[1]:.2e})', flush=True)
        continue
    f, g, sval = kers[0]
    h, r, size, first, smin, smax, pts = so.extend(root, kv, N, c, f, g)
    print(f'k = {kv} c = {c} s* = {root:.12f} kq = {kv * q:.5f} N = {N}: sv {S[0]:.1e} {S[1]:.1e} | '
          f'obstruction {np.max(np.abs(r)) / size:.3e}  L2(r) = {np.sqrt(np.mean(np.abs(r) ** 2)):.4e}  '
          f'h-system smin {smin:.1e} | first-order residual {max(first):.1e}', flush=True)
