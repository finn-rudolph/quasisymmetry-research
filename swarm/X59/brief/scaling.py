"""Scaling check: weights w:2, m:2, aF:-2, aG:-4, al0:-4, dFG:-4, dGG:-6, eta:4, aFF:2, aFFF:0; curve variables 0.
Each of E1, E2, E3, M3 must be homogeneous. Also arclength scaling: k, l_j, t_j have length-weights.
Run: swarm/sw run X59 swarm/X59/brief/scaling.py"""
import os, sys, pickle
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
G = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'limit_system_log.pkl'), 'rb')).items()}
wt = {'w': 2, 'm': 2, 'aF': -2, 'aG': -4, 'al0': -4, 'dFG': -4, 'dGG': -6, 'eta': 4, 'aFF': 2, 'aFFF': 0}
for nm, p in G.items():
    ws = set(sum(wt.get(v, 0) * e for v, e in mono) for mono in p.d)
    print(nm, "G-scaling weights:", sorted(ws))
# arclength scaling s -> s/lam: k, l_j, t_j get 1, j+1, j+1 (inverse length). Constants: find weights making it homogeneous
import itertools
def lw(mono, cw):
    tot = 0
    for v, e in mono:
        if v == 'k': tot += e
        elif v == 'ki': tot -= e
        elif v[0] in 'lt' and v[1:].isdigit(): tot += (int(v[1:]) + 1) * e
        else: tot += cw.get(v, 0) * e
    return tot
# guess: w (=Im(conj K G)) ~ G K ~ ? ; try a small search over integer weights
names = ['w', 'm', 'aF', 'aG', 'al0', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF']
import random
def ok(cw):
    for nm, p in G.items():
        if len(set(lw(mono, cw) for mono in p.d)) != 1: return False
    return True
# linear solve: homogeneity means differences of weights vanish; do least squares over rationals via brute-force small range
from fractions import Fraction as Fr
rows = []
for nm, p in G.items():
    monos = list(p.d)
    base = monos[0]
    for mono in monos[1:]:
        r = [0] * len(names); const = 0
        for (mm, sgn) in ((mono, 1), (base, -1)):
            for v, e in mm:
                if v in names: r[names.index(v)] += sgn * e
                elif v == 'k': const += sgn * e
                elif v == 'ki': const -= sgn * e
                elif v[0] in 'lt' and v[1:].isdigit(): const += sgn * (int(v[1:]) + 1) * e
        rows.append((r, -const))
# Gaussian elimination over Fractions, allowing a per-polynomial free total weight handled by differences above
A = [[Fr(x) for x in r] + [Fr(b)] for r, b in rows]
ncol = len(names); piv = []; rk = 0
for col in range(ncol):
    pr = next((i for i in range(rk, len(A)) if A[i][col] != 0), None)
    if pr is None: continue
    A[rk], A[pr] = A[pr], A[rk]
    pv = A[rk][col]; A[rk] = [x / pv for x in A[rk]]
    for i in range(len(A)):
        if i != rk and A[i][col] != 0:
            f = A[i][col]; A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
    piv.append(col); rk += 1
incons = any(all(x == 0 for x in r[:-1]) and r[-1] != 0 for r in A)
print("arclength scaling: consistent =", not incons, "; rank", rk, "of", ncol)
for i, col in enumerate(piv):
    free = {names[j]: -A[i][j] for j in range(ncol) if j not in piv and A[i][j] != 0}
    print("  weight(%s) = %s %s" % (names[col], A[i][-1], ' + '.join('%s*weight(%s)' % (v, k) for k, v in free.items())))
