"""Fully random line B0 + lam*B1 (B1 of all degrees 0..7) in B-jet space: content F of the 472-minors of A_8
(gcd of two random compressions).  F constant <=> {rank A_8 < 472} has no hypersurface component (M8).
usage: zline_full.py seed"""
import sys, time
import numpy as np
from sympy.polys.galoistools import gf_gcd, gf_sqf_list, gf_degree
from sympy.polys.domains import ZZ
from zj import build, Layout, rank, P, S3
from seeds import random_field
from zline import det_mod, interp, compress, roots_Fp

L = 8
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(100 + seed)
lay = Layout(L)
B0 = random_field(L, rng, deg=L - 1)
B1 = random_field(L, rng, deg=L - 1)
M0, _ = build(B0, L, lay)
MD, _ = build([S3.const(0, L) for _ in range(3)], L, lay)
MB1, _ = build(B1, L, lay)
M1 = (MB1 - MD) % P
r, r1 = rank(M0), rank(M1)
npts = min(r, r1) + 3
t0 = time.time()
polys = []
for c in range(2):
    R = rng.integers(0, P, size=(r, M0.shape[0])).astype(np.int64)
    C = rng.integers(0, P, size=(M0.shape[1], r)).astype(np.int64)
    Y0, Y1 = compress(R, M0, C), compress(R, M1, C)
    xs = list(range(1, npts + 1))
    ys = [det_mod((Y0 + x * Y1) % P) for x in xs]
    f = interp(xs, ys)
    polys.append(f)
    print(f'compression {c}: degree {len(f)-1} (bound {min(r, r1)})  ({time.time()-t0:.0f}s)', flush=True)
F = gf_gcd(polys[0], polys[1], P, ZZ)
import json
from sympy.polys.galoistools import gf_factor, gf_rem
json.dump({'F': [int(c) for c in F], 'p': P}, open(f'swarm/M8/zline_full_F{seed}.json', 'w'))
print(f'seed {seed}: rank A0={r}, rank A1={r1}; deg F = {len(F)-1}; factors (deg, mult):',
      [(gf_degree(a), m) for a, m in gf_factor(F, P, ZZ)[1]], flush=True)
# compare with |B(0)(lam)|^2 = (b0 + lam b1).(b0 + lam b1)
b0 = [int(b.a[0, 0, 0]) for b in B0]
b1 = [int(b.a[0, 0, 0]) for b in B1]
q2 = [sum(x * x for x in b1) % P, 2 * sum(x * y for x, y in zip(b0, b1)) % P, sum(x * x for x in b0) % P]
print('  |B(0)|^2 as a polynomial in lam divides F:', gf_rem(F, q2, P, ZZ) in ([], [0]))
