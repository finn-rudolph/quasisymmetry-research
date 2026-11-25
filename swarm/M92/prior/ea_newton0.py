"""M92 prior-art check: Newton for E_A at s = 0 in M56's raw Q-model, in the free set of s = 0.

At s = 0 the free even coordinates of M40's model are {e7_0, e8_0, e8_2, e8_5, e8_6} (m40_red.reduce_even at s = 0),
not M56's {e7_4, e8_0, e8_2, e8_5, e8_6}: with e7_4 = 0 imposed, the 28 x 28 even Jacobian is singular at every point
of s = 0 (checked numerically). Here e7_0 is held at its value on the E_T branch (Pi does not depend on the free
coordinates at s = 0 on the slices tested: s0_free.py, CLAIM), e8_* = 0, and the square system in
z = (y0[28] (e7_4 included), w[26], h, g) is
    F(y0; h, g, 0) = 0,     M[:, I + (30, 31)] (w; 1, -1) = 0.
Start: the s -> 0 end of an E_T branch (ea_limits.py), re-tracked, lifted and polished in M65's raw system 'ET'
(ea_jetsize.py's steps). Printed: Newton's residual (relative to the term scale), its last step, the scaled condition
number, (h, g), q = 2 u2_200, |y0|, the distance to the start. Numerical (float64); not certified.
usage: ea_newton0.py JSONL index [index ...]
"""
import sys, os, json, pickle
from fractions import Fraction
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79'))
from ref_et56 import Model56, Family, cbin
from etfast import ETFast, PlaneSys
from trk import Tracker, ylift

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
Q = pickle.load(open(os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl'), 'rb'))
names = Q['names']; nv = len(names)
FREE0 = ('e7_0', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
zero_idx = [names.index(n) for n in ('e8_0', 'e8_2', 'e8_5', 'e8_6')]
i70 = names.index('e7_0')
U0 = [i for i, n in enumerate(names[:33]) if n not in FREE0]
ih, ig, is_ = names.index('ph'), names.index('pg'), names.index('ps')
F0 = Family([(r, Q['inv'][lab]) for r, lab in enumerate(Q['inv_labels'])], nv, zero_idx)
on = Q['onames']
ent = []
for r, (st, mon) in enumerate(Q['odd_labels']):
    for c, n in enumerate(on):
        if (st, mon, n) in Q['odd']:
            ent.append((32 * r + c, Q['odd'][(st, mon, n)]))
O0 = Family(ent, nv, zero_idx)
Ocol, Orow = O0.tg % 32, O0.tg // 32
q0 = Family([(0, {m: 2 * Fraction(c) for m, c in Q['ex']['u2_200'].items()})], nv, zero_idx)
MAXE = int(max(F0.ex.max(), O0.ex.max(), q0.ex.max())) + 1


def ptab(x):
    P = np.ones((nv + 1, MAXE), dtype=complex)
    for e in range(1, MAXE):
        P[:nv, e] = P[:nv, e - 1] * x
    return P


def full(y0, e70, h, g):
    x = np.zeros(nv, dtype=complex); x[U0] = y0; x[i70] = e70; x[ih] = h; x[ig] = g; x[is_] = 0.0
    return x


def system(z, e70, I):
    y0, w, h, g = z[:28], z[28:54], z[54], z[55]
    P = ptab(full(y0, e70, h, g))
    mon, dmon = F0.ev(P, grad=True)
    Fv = cbin(F0.tg, mon, 28)
    dF = cbin((F0.tg[:, None] * (nv + 1) + F0.var).ravel(), dmon.ravel(), 28 * (nv + 1)).reshape(28, nv + 1)
    n32 = np.zeros(32, dtype=complex); n32[I] = w; n32[30] = 1.0; n32[31] = -1.0
    om, od = O0.ev(P, grad=True)
    M = cbin(O0.tg, om, 28 * 32).reshape(28, 32)
    G = cbin((Orow[:, None] * (nv + 1) + O0.var).ravel(), (od * n32[Ocol][:, None]).ravel(),
             28 * (nv + 1)).reshape(28, nv + 1)
    R = np.concatenate([Fv, M @ n32])
    J = np.zeros((56, 56), dtype=complex)
    J[:28, :28] = dF[:, U0]; J[:28, 54] = dF[:, ih]; J[:28, 55] = dF[:, ig]
    J[28:, :28] = G[:, U0]; J[28:, 28:54] = M[:, I]; J[28:, 54] = G[:, ih]; J[28:, 55] = G[:, ig]
    sc = np.empty(56)
    sc[:28] = np.bincount(F0.tg, weights=np.abs(mon), minlength=28)
    Ma = np.bincount(O0.tg, weights=np.abs(om), minlength=28 * 32).reshape(28, 32)
    sc[28:] = Ma @ np.abs(n32)
    return R, J, np.maximum(sc, 1e-300), M


def newton(z, e70, I, its=40):
    last = np.inf
    for it in range(its):
        R, J, sc, _ = system(z, e70, I)
        cs = np.maximum(np.abs(z), 1.0)
        A = (J * cs[None, :]) / sc[:, None]
        d = np.linalg.solve(A, -R / sc)
        lam = min(1.0, 0.3 / max(float(np.max(np.abs(d))), 1e-300))
        z = z + lam * d * cs
        last = float(np.max(np.abs(d)))
        if last < 1e-14:
            break
    R, J, sc, M = system(z, e70, I)
    cs = np.maximum(np.abs(z), 1.0)
    sv = np.linalg.svd((J * cs[None, :]) / sc[:, None], compute_uv=False)
    return z, float(np.max(np.abs(R) / sc)), last, float(sv[0] / sv[-1]), M


if __name__ == '__main__':
    src = sys.argv[1]; want = set(int(a) for a in sys.argv[2:])
    M56 = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    S = ETFast(TMP); PS = PlaneSys(S); T = Tracker(PS, maxsteps=6000)
    U = np.load(os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'union_final.npy'))
    for line in open(src):
        r = json.loads(line)
        if r['index'] not in want:
            continue
        gamma = complex(*r['gamma'])
        p0 = np.array([1, 0, 0, 1], dtype=complex); p1 = np.array([0, 0, gamma, 0], dtype=complex)
        Y = ylift(U[r['index']], 1.0); Y, _, _ = T.polish(Y, p0)
        t = 0.0
        for stg in r['stages']:
            Y1, _ = T.edge(Y, (1 - t) * p0 + t * p1, (1 - stg['t']) * p0 + stg['t'] * p1)
            if Y1 is None:
                break
            Y = Y1; t = stg['t']
        h = Y[11]; X = Y[:11]
        y = M56.lift(X, h)
        I, _, _ = M56.choose_I(y, h, X[9], X[10])
        w = M56.init_w(y, h, X[9], X[10], I)
        z56, res56, _, _ = M56.newton64(np.concatenate([y, w, [X[9], X[10]]]), h, I, its=12)
        x = M56.xfull(z56[:28], h, z56[54], z56[55])           # full even vector on the branch (e7_4 = 0)
        e70 = x[i70]
        y0 = x[U0]
        # w for (1, -1) at s = 0, columns from C at the start
        P = ptab(full(y0, e70, h, z56[54]))
        Mst = cbin(O0.tg, O0.ev(P), 28 * 32).reshape(28, 32)
        C = Mst[:, :30]
        import scipy.linalg as sl
        _, Rq, piv = sl.qr(C / np.maximum(np.abs(C).max(axis=0), 1e-300), pivoting=True)
        I0 = sorted(piv[:26].tolist())
        w0, *_ = np.linalg.lstsq(Mst[:, I0], -(Mst[:, 30] - Mst[:, 31]), rcond=None)
        zs = np.concatenate([y0, w0, [h, z56[54]]])
        z, res, last, cond, Mf = newton(zs, e70, I0)
        qv = np.sum(q0.ev(ptab(full(z[:28], e70, z[54], z[55]))))
        Cf = Mf[:, :30]
        sC = np.linalg.svd(Cf / np.maximum(np.abs(Cf).max(axis=0), 1e-300), compute_uv=False)
        dist = float(np.max(np.abs(z[:28] - y0) / np.maximum(np.abs(y0), 1)))
        print('%6d start s=%.1e (h, g)=(%s, %s) |y| %.2e -> s=0 Newton: res %.1e step %.1e cond %.1e (h, g)=(%s, %s) q=%s '
              '|y0| %.2e dist %.1e; C sv26/sv1 %.1e sv27/sv1 %.1e' % (
                  r['index'], abs(z56[55]), np.round(h, 5), np.round(z56[54], 5), float(np.max(np.abs(y))), res, last, cond,
                  np.round(z[54], 6), np.round(z[55], 6), np.round(qv, 6), float(np.max(np.abs(z[:28]))), dist,
                  sC[25] / sC[0], sC[26] / sC[0]), flush=True)
