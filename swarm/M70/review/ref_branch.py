"""Referee of M70: an independent evaluation of the Newton branch of E_T (et_newton.py's pickle) to t-adic order K.

et_newton.py checks its residual with its own truncated-series evaluator. Here the eleven equations (EC9, and
N [w; v] = 0 with v = (-2 e3_3, 2 e3_3 + g s)) are composed with the branch by python-flint's nmod_mpoly.compose
(no truncation, a different code path), and the coefficients of t^0 .. t^(K-1) must vanish. A control: the same with
one coefficient of the branch changed must fail. Also the Jacobian of the eleven equations in (5 core unknowns, w,
g, s) at the start point (t = 0), by flint's derivatives: rank 11 means a smooth point, transversal to h = const.
usage: ref_branch.py PICKLE K
"""
import sys, os, pickle
from flint import nmod_mpoly_ctx, Ordering

TMP = os.environ['M70_TMP']
JET = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
B = pickle.load(open(sys.argv[1], 'rb'))
K = int(sys.argv[2])
p = B['p']; h0 = B['P0'][0]
E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
NC = pickle.load(open(os.path.join(TMP, 'Ncore_q.pkl'), 'rb'))
names = E['names']
V = JET + ['w0', 'w1', 'w2', 'w3', 'ph', 'pg', 'ps']
ctx = nmod_mpoly_ctx.get(tuple(V), p, Ordering.degrevlex)
G = dict(zip(V, ctx.gens()))
idx = {n: names.index(n) for n in JET + ['ph', 'pg', 'ps']}


def conv(d):
    out = {}
    for m, c in d.items():
        key = [0] * len(V)
        for n, i in idx.items():
            key[V.index(n)] = m[i]
        assert all(m[i] == 0 for i in range(len(names)) if i not in idx.values())
        out[tuple(key)] = (out.get(tuple(key), 0) + int(c)) % p
    return ctx.from_dict({k: v for k, v in out.items() if v})


eqs = [conv(d) for d in E['core']]
N = [[conv(d) for d in r] for r in NC['N']]
vP = -2 * G['e3_3']; vu = 2 * G['e3_3'] + G['pg'] * G['ps']
for i in range(6):
    eqs.append(sum((N[i][j] * G['w%d' % j] for j in range(4)), ctx.from_dict({})) + vP * N[i][4] + vu * N[i][5])
cT = nmod_mpoly_ctx.get(('t',), p, Ordering.lex)


def ser(coeffs):
    return cT.from_dict({(k,): int(c) % p for k, c in enumerate(coeffs[:K]) if int(c) % p})


def check(Xs):
    subs = [ser(Xs[n]) for n in JET + ['w0', 'w1', 'w2', 'w3']] + [cT.from_dict({(0,): h0 % p, (1,): 1})] + \
           [ser(Xs['g']), ser(Xs['s'])]
    bad = []
    for k, f in enumerate(eqs):
        r = f.compose(*subs, ctx=cT)
        low = [e for e in r.monoms() if e[0] < K]
        if low:
            bad.append((k, min(e[0] for e in low)))
    return bad


from flint import nmod_mat
X0 = {n: int(B['X'][n][0]) % p for n in JET + ['w0', 'w1', 'w2', 'w3', 'g', 's']}
pt = [X0[n] for n in JET + ['w0', 'w1', 'w2', 'w3']] + [h0 % p, X0['g'], X0['s']]
unk = JET + ['w0', 'w1', 'w2', 'w3', 'pg', 'ps']
Jac = [[int(f.derivative(V.index(n))(*pt)) for n in unk] for f in eqs]
print('Jacobian of the eleven equations in %s at the start point %s: rank %d; equations at the point: %s'
      % (unk, pt, nmod_mat(Jac, p).rank(), [int(f(*pt)) for f in eqs]), flush=True)
print('branch mod %d through %s, stored precision %d; checking orders < %d' % (p, B['P0'], B['K'], K), flush=True)
print('eleven equations composed with the branch: orders < K not zero in equations %s' % (check(B['X']) or 'none'))
X2 = dict(B['X']); g2 = list(X2['g']); g2[K // 2] = (g2[K // 2] + 1) % p; X2['g'] = g2
print('control (coefficient t^%d of g changed by 1): first non-zero orders (equation, order) %s' % (K // 2, check(X2)))
