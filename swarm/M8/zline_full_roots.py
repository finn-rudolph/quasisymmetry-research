"""Ranks at the F_p-roots of the full-line content F (zline_full.py seed 0): is the extra kernel strain-carrying?"""
import json
import numpy as np
from zj import build, Layout, rank, split_strain, P
from seeds import random_field
from zline import roots_Fp
L = 8
seed = 0
rng = np.random.default_rng(100 + seed)
lay = Layout(L)
B0 = random_field(L, rng, deg=L - 1)
B1 = random_field(L, rng, deg=L - 1)
F = json.load(open(f'swarm/M8/zline_full_F{seed}.json'))['F']
for lam in roots_Fp(F):
    B = [b0 + b1 * lam for b0, b1 in zip(B0, B1)]
    M, _ = build(B, L, lay)
    b0 = [int(b.a[0, 0, 0]) for b in B]
    q = sum(x * x for x in b0) % P
    A2, As, _ = split_strain(M, lay, b0)
    rM, rA2 = rank(M), rank(A2)
    print(f'lam={lam}: |B(0)|^2={q}, rank A_8={rM}, rank A_8\'\'={rA2}, rank O_2={rM - rA2}', flush=True)
