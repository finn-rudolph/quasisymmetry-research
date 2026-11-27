# Last updated 2026-11-27 13:52 by the referee of X48 (Claude Opus 5.5)
"""Referee's independent order-two slice check for X48's I105 (Z2PLANE semantics).

At random F_p points of the exact graph F (lane's graph formulas, re-verified here on all 34 rows of S0), solve the
slice x = F + g y1 + g^2 y2 of X45's two-link system S directly (own Jacobian, own Taylor expansion by composition
into F_p[t]), with the 26 solved rows = the lane's 23 unit pivots + rows (8, 24, 27), and compare the order-two
residuals of the other rows with the lane's N_i / (Delta R^2) (i105_order2_norm.pkl, i105_normal.pkl).
Also: rank of J (26 normal columns) and the first-order consistency in all 34 rows.
Usage: swarm/sw run X48 ref_slice_order2.py <lane scratch dir> [npoints] [seed]"""
import sys, pickle, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'X45'))
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, nmod_mat, Ordering
from audit import load, PIVOTS

P = 65521
scr = Path(sys.argv[1]); npts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
names, _, _, _ = load()
lows = [n for n in names if n.startswith('e') and int(n[1]) <= 5]
X = ['ph', 'pg', 'ps'] + lows + [n for _, n in PIVOTS] + ['V', 'U', 'T']
cq = fmpq_mpoly_ctx.get(X, Ordering.degrevlex)
cp = nmod_mpoly_ctx.get(X, P, Ordering.degrevlex)
ct = nmod_mpoly_ctx.get(('t',), P, Ordering.degrevlex)
(T,) = ct.gens()
def red(d):
    return cp.from_dict({e: int(c.p) * pow(int(c.q), -1, P) % P for e, c in d.items()})
S = [red(d) for d in pickle.load(open(scr / 'i105_S.pkl', 'rb'))]
ns, graph, normal, matrix, pivots, active, cols, delta, ynum, final = pickle.load(open(scr / 'i105_normal.pkl', 'rb'))
assert ns == X
LN = ('ph', 'ps', 'ih', 'is', 'e3_1', 'e5_1', 'e6_4')
cl = fmpq_mpoly_ctx.get(LN, Ordering.degrevlex)
def ev(d, vals):
    f = cl.from_dict(d)
    tot = 0
    for e, c in f.to_dict().items():
        m = int(c.p) * pow(int(c.q), -1, P)
        for a, x in zip(e, vals):
            m = m * pow(x, a, P)
        tot += m
    return tot % P
norm = dict(pickle.load(open(scr / 'i105_order2_norm.pkl', 'rb')))
cm = nmod_mpoly_ctx.get(LN, P, Ordering.degrevlex)
def evm(d, vals):
    tot = 0
    for e, c in d.items():
        m = int(c)
        for a, x in zip(e, vals):
            m = m * pow(x, a, P)
        tot += m
    return tot % P
sel = [i for i, _ in pivots] + list(final)
assert len(sel) == 26 and len(set(sel)) == 26
rest = [i for i in range(34) if i not in sel]
nidx = [X.index(n) for n in normal]
# R: the 25-term factor; recompute from delta and the normalized tangent is not needed: use Delta R^2 via n* scale.
for k in range(npts):
    h, s, a, b, c = (random.randrange(1, P) for _ in range(5))
    vals = (h, s, pow(h, -1, P), pow(s, -1, P), a, b, c)
    pt = [ev(d, vals) for d in graph]                     # values of all X at the graph point (pg = 0)
    pt[X.index('pg')] = 0
    s0 = [f.compose(*[ct.constant(v) for v in pt], ctx=ct) for f in S]
    assert all(not f for f in s0), 'graph point not on V(S0)'
    # Taylor of S along x = pt + t*dx, g = t (dx a direction in the normal coordinates)
    def taylor(dx, order):
        sub = [ct.constant(v) + (T * dx[i] if dx[i] else 0) for i, v in enumerate(pt)]
        sub[X.index('pg')] = T
        out = []
        for f in S:
            q = f.compose(*sub, ctx=ct)
            out.append([int(q.coefficient(q.ctx.from_dict({(j,): 1}).monoms()[0]) if False else 0) for j in range(order + 1)])
            dd = q.to_dict()
            out[-1] = [int(dd.get((j,), 0)) for j in range(order + 1)]
        return out
    # Jacobian of S0 in the 26 normal coordinates, and S1, by unit directions (order 1 coefficients with g = 0)
    J = [[0] * 26 for _ in range(34)]
    for jj, xi in enumerate(nidx):
        sub = [ct.constant(v) for v in pt]
        sub[xi] = ct.constant(pt[xi]) + T
        for r, f in enumerate(S):
            q = f.compose(*sub, ctx=ct).to_dict()
            J[r][jj] = int(q.get((1,), 0))
    S1 = [int(f.compose(*[ct.constant(v) if i != X.index('pg') else T for i, v in enumerate(pt)], ctx=ct).to_dict().get((1,), 0)) for f in S]
    Jm = nmod_mat(J, P)
    rankJ = Jm.rank()
    Js = nmod_mat([J[i] for i in sel], P)
    y1 = Js.solve(nmod_mat([[(-S1[i]) % P] for i in sel], P))
    y1 = [int(y1[j, 0]) for j in range(26)]
    lin = [(sum(J[r][j] * y1[j] for j in range(26)) + S1[r]) % P for r in range(34)]
    dx = [0] * len(X)
    for jj, xi in enumerate(nidx):
        dx[xi] = y1[jj]
    t2 = taylor(dx, 2)
    assert all(t2[r][0] == 0 for r in range(34)) and all(t2[r][1] == 0 for r in range(34))
    c2 = [t2[r][2] for r in range(34)]
    y2 = Js.solve(nmod_mat([[(-c2[i]) % P] for i in sel], P))
    y2 = [int(y2[j, 0]) for j in range(26)]
    res = {r: (c2[r] + sum(J[r][j] * y2[j] for j in range(26))) % P for r in rest}
    D = ev(delta, vals)
    lane = {r: evm(norm[r], vals) if r in norm else None for r in rest}
    # N_i / (Delta R^2): R is the 25-term divisor = Delta / (A1 A2 * unit); get the scale from the g-component of the
    # normalized tangent: y1 = n*/R, so compare ratios res_r / N_r, which must be one constant 1/(Delta R^2).
    ratios = {r: (res[r] * pow(lane[r], -1, P)) % P for r in rest if lane.get(r)}
    print('point', (h, s, a, b, c), 'rank J', rankJ, 'first-order residual zero in all 34 rows', not any(lin),
          'Delta', D, flush=True)
    print('  order-2 residuals', res, flush=True)
    print('  lane N_i', lane, flush=True)
    print('  ratio res/N_i (must be one common value 1/(Delta R^2))', sorted(set(ratios.values())),
          'zero pattern equal', all((res[r] == 0) == (not lane[r]) for r in rest if lane[r] is not None), flush=True)
