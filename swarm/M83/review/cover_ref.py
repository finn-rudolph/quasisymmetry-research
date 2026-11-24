# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee of M83: the case analysis of theorem.md Sec. 9.2 run on valuation vectors, checked against the chart
formulas of swarm/M83/work/units.sh (sourced into the environment). For each nu = -(valuations of a2v,a3v,s1v,nr2,nr3)
with max > 0: follow steps 1-5 of 9.2, name the unit, and verify from the chart spec (x_i = prod V_j^A_ij, so
-nu = A v) that every chart coordinate has v >= 0 and that the reduction lies where the unit's (T1) was shown
(theta and the localising functions have v > 0). Exact rational arithmetic. Integer box plus random rationals."""
import os, sys, itertools, random
from fractions import Fraction as F
JET = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
def spec(name):
    d = dict(x.split('=', 1) for x in os.environ['U_' + name].split(';'))
    V = d['vars'].split(','); A = []
    for n in JET:
        e = [0] * len(V)
        for f in d[n].split('*'):
            b, _, a = f.partition('^'); e[V.index(b)] += int(a) if a else 1
        A.append(e)
    return V, A, d['bd'].split(',')
def solve(A, b):
    n = len(A); M = [[F(x) for x in A[i]] + [F(b[i])] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]
SP = {u: spec(u) for u in ['a3vwt', 'nr2wt', 'a2vwt', 'nr3wt', 'Bs', 'utT', 'vtT', 'rtT', 'qtT', 'Bn', 'Z2', 'Z3', 'ZN']}
def vals(u, nu):
    V, A, bd = SP[u]; v = solve(A, [-x for x in nu]); return dict(zip(V, v)), bd
def check(u, nu, pos):
    """integral point of chart u; the variables in pos have v > 0"""
    v, bd = vals(u, nu)
    ok = all(x >= 0 for x in v.values()) and all(v[p] > 0 for p in pos)
    return ok, v
wt = (2, 4, 1, 1, 2)
def classify(nu):
    mu = max(F(nu[i], wt[i]) for i in range(5))
    att = [JET[i] for i in range(5) if F(nu[i], wt[i]) == mu]
    if 'a3v' in att: return 'a3vwt', ['tau']
    if 'nr2' in att: return 'nr2wt', ['tau']
    if 'a2v' in att: return 'a2vwt', ['tau', 'yn2']
    if 'nr3' in att: return 'nr3wt', ['tau', 'y2', 'y3', 'yn2']
    # origin of the wt-chart s1v: tau = 1/s1v, y2 = a2v tau^2, y3 = a3v tau^4, yn2 = nr2 tau, yn3 = nr3 tau^2
    tau = F(nu[2]); vy = {'tau': tau, 'y2': -nu[0] + 2 * tau, 'y3': -nu[1] + 4 * tau, 'yn2': -nu[3] + tau, 'yn3': -nu[4] + 2 * tau}
    assert all(x > 0 for x in vy.values()), (nu, vy)
    om = {'tau': 1, 'y2': 2, 'y3': 4, 'yn2': 2, 'yn3': 1}
    rho = min(vy[k] / om[k] for k in om); a2 = [k for k in om if vy[k] / om[k] == rho]
    if 'tau' in a2: return 'Bs', ['n']
    if 'y2' in a2: return 'utT', ['T', 'U']
    if 'y3' in a2: return 'vtT', ['T', 'W']
    if 'yn2' in a2: return 'rtT', ['T', 'Z']
    # origin of q~: check, then (T; Up, Vp, R) with weights (1; 2, 4, 3)
    ok, v = check('qtT', nu, ['T', 'Y', 'Up', 'Vp', 'R']); assert ok, ('not at the origin of q~', nu, v)
    om3 = {'T': 1, 'Up': 2, 'Vp': 4, 'R': 3}
    rho = min(v[k] / om3[k] for k in om3); a3 = [k for k in om3 if v[k] / om3[k] == rho]
    if 'T' in a3: return 'Bn', ['n']
    if 'Up' in a3: return 'Z2', ['T', 'U', 'Y']
    if 'Vp' in a3: return 'Z3', ['T', 'U', 'Y', 'W']     # W = Up/U^2 -> 0 here: the empty part of the Z3 corner
    return 'ZN', ['T', 'U', 'Y']                          # empty corner
import collections
cnt = collections.Counter(); bad = []
def run(nu):
    if max(nu) <= 0: return
    u, pos = classify(nu)
    ok, v = check(u, nu, pos)
    cnt[u] += 1
    if not ok: bad.append((nu, u, v))
B = int(sys.argv[1]); random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
for nu in itertools.product(range(-B, B + 1), repeat=5): run(nu)
for _ in range(int(sys.argv[2])):
    run(tuple(F(random.randint(-60, 60), random.randint(1, 12)) for _ in range(5)))
print('cover_ref: box %d + %s random rationals: %d vectors with max > 0; units: %s; failures %d' % (B, sys.argv[2], sum(cnt.values()), dict(cnt), len(bad)))
for b in bad[:10]: print('  FAIL', b)
