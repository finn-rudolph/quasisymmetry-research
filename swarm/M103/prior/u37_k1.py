"""M103 prior-art check (R11 U37): at a class-1 end of an E_T(R) half-arc (the jet escapes along k0 at order 1/g and
the low jet tends to an (AX0) stage-9 jet y0, 0d44ccda), what is the limit of M96's 2 x 2 matrix S along the arc?

Heuristic derivation (PRIOR_ART.md Sec. 4): y(g) = y0 + (c'/g) k(g) + O(g), k(g) = k0 - (30 g/kappa_6) k1 + 3 h g e8_3
+ O(g^2) (68342c39, 0d44ccda), so y(g) = y0 + (c'/g) k0 + t k1 + (e8_3 shift) + O(g) with t = -30 c'/kappa_6. M moves
along k0 only on row 500 (dM/de7_1, exact: g0_columns.txt (b)), which C contains, so S is blind to the k0 escape;
along k1 it moves outside Z (g0_columns.txt (f)). Prediction: S along the arc -> S(y0 + t k1) at g = 0, which is
singular with (1, -1) in its kernel when q + 4hs != 0 at y0 (the arc lies in E_T); S(y0) itself is regular there
(M94's ax0_odd.txt). Here k1's M-visible part is e6_2 - (5/2)(2 e3_3 + h^2) e7_2 (e8_3, e8_4 do not move M).

Uses M94's tools read-only (ax0_odd.py's arc re-tracking and odd_data, ax0test.newton_ax0; M81's tracker, M79's
Model56). For each arc: the last arc point (|g| ~ 1e-5), c' ~ g e7_1 there, the (AX0) jet y1 next to it (as
ax0_odd.py (b)), kappa_6(y1), t_pred; then at g = 0: S(y1 + t k1) for t = 0, t_pred and a scan; and the M-visible
coordinates of (last arc point - y1) against t_pred k1. Float64, numerical.
usage: swarm/sw run M103 swarm/M103/prior/u37_k1.py INDEX:DIRECTION:STEPS [...]   (e.g. 52560:minus:400)
Last updated 2026-11-26 14:18 by the prior-art checker of M103 (Claude Opus 5.5)
"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import pickle
import arcs
from ref_et56 import Model56
from ax0test import newton_ax0
from ax0_odd import odd_data, TMP


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
    ol = [tuple(l) for l in Q['odd_labels']]
    rows4 = [ol.index((9, m)) for m in ((1, 0, 4), (1, 1, 3), (1, 2, 2), (3, 1, 1))]
    U = [M.names[i] for i in M.U]
    ix = {n: U.index(n) for n in ('e7_1', 'e8_3', 'e6_2', 'e7_2', 'e3_0', 'e3_2', 'e3_3', 'e8_4')}
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        gs = np.array([abs(Y[9]) for _, Y in col]); kmin = int(np.argmin(gs))
        print('# arc %d %s: %d tracked points, min |g| = %.2e' % (idx, dn, len(col), gs[kmin]), flush=True)
        pts = []
        for e in (-3.0, -3.5, -4.0, -4.5, -5.0):
            cand = [k for k in range(kmin + 1) if abs(math.log10(gs[k] + 1e-300) - e) < 0.25]
            if not cand:
                continue
            k = min(cand, key=lambda k: abs(math.log10(gs[k] + 1e-300) - e))
            step, Y = col[k]
            h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
            try:
                y = M.lift(Xk, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, lst, cond = M.newton64(z, h, I, its=12)
            except Exception as ex:                                        # noqa: BLE001
                print('   lift failed at |g| ~ 1e%.1f: %s' % (e, str(ex)[:60])); continue
            a, b, sS, er, s4, v = odd_data(M, z[:28], h, z[54].real, z[55].real, rows4)
            print('   arc point g %+.2e  g e7_1 %+.5e  e6_2 %+.6e  e7_2 %+.6e | sing. values of S %.3e %.3e | '
                  '|S v|/(|S||v|) %.1e | v (%+.4e, %+.4e)' % (z[54].real, (z[54] * z[ix['e7_1']]).real,
                                                             z[ix['e6_2']].real, z[ix['e7_2']].real, sS[0], sS[1], er,
                                                             v[0], v[1]))
            pts.append((z, h))
        if not pts:
            continue
        for z, h in pts:
            analyse(M, z, h, ix, U, rows4)


def analyse(M, z, h, ix, U, rows4):
    if True:
            g_last = z[54].real
            cprime = (z[54] * z[ix['e7_1']]).real
            y0 = z[:28].copy(); y0[ix['e7_1']] = 0; y0[ix['e8_3']] = 0
            y1, s1, r1, its, first = newton_ax0(M, y0, h, z[55], ix['e7_1'])
            if not (r1 < 1e-11):
                print('   (AX0) Newton failed (residual %.1e)' % r1); return
            y1 = y1.real.astype(complex); s1 = complex(s1.real)
            e30, e32, e33 = (y1[ix[n]].real for n in ('e3_0', 'e3_2', 'e3_3'))
            sr = s1.real
            kap6 = -120 * (3 * e30 - e32 + 2 * (h - sr) * e33 + h * h * (h - sr))
            c72 = -2.5 * (2 * e33 + h * h)
            tpred = -30 * cprime / kap6
            print('# (AX0) jet y1 next to the last point: h %.8f s %.8f (residual %.1e); q + 4hs = %.4e; kappa_6 = %.6f; '
                  "c' ~ g e7_1 = %.5f; t_pred = -30 c'/kappa_6 = %.5f" % (h, sr, r1, -2 * e33, kap6, cprime, tpred))
            d = (z[:28] - y1).real
            print('   last arc point - y1: e6_2 %+.5f (t_pred: %+.5f), e7_2 %+.5f (t_pred * (-(5/2)(2 e3_3 + h^2)): %+.5f); '
                  'largest other change (levels <= 5): %.1e (g = %.1e)'
                  % (d[ix['e6_2']], tpred, d[ix['e7_2']], tpred * c72,
                     max(abs(d[i]) for i, n in enumerate(U) if int(n[1]) <= 5), g_last))
            print('# S at y1 + t k1 (M-visible part e6_2 + c72 e7_2), g = 0: t | sing. values of S | |S (1,-1)|/(|S| |(1,-1)|)')
            ts = sorted(set([0.0, tpred] + [tpred * f for f in (0.5, 0.9, 0.99, 1.01, 1.1, 1.5)]))
            best = None
            for t in ts:
                y = y1.copy()
                y[ix['e6_2']] += t
                y[ix['e7_2']] += t * c72
                a, b, sS, er, s4, v = odd_data(M, y, h, 0.0, sr, rows4)
                print('   t %+.5f%s | %.3e %.3e | %.2e' % (t, ' (t_pred)' if t == tpred else '', sS[0], sS[1], er))
                if best is None or er < best[1]:
                    best = (t, er)
            # minimise |S(1,-1)| over t by a golden-section search on [0.5, 1.5] t_pred
            lo, hi = 0.5 * tpred, 1.5 * tpred
            if lo > hi:
                lo, hi = hi, lo
            fun = lambda t: odd_data(M, (lambda yy: (yy.__setitem__(ix['e6_2'], yy[ix['e6_2']] + t),
                                                     yy.__setitem__(ix['e7_2'], yy[ix['e7_2']] + t * c72), yy)[2])(y1.copy()),
                                     h, 0.0, sr, rows4)[3]
            gr = (math.sqrt(5) - 1) / 2
            a_, b_ = lo, hi
            for _ in range(60):
                c_, d_ = b_ - gr * (b_ - a_), a_ + gr * (b_ - a_)
                if fun(c_) < fun(d_):
                    b_ = d_
                else:
                    a_ = c_
            tmin = (a_ + b_) / 2
            print('# argmin_t |S(y1 + t k1)(1,-1)|/(|S||(1,-1)|): t = %.5f (t_pred %.5f, ratio %.4f), value %.2e'
                  % (tmin, tpred, tmin / tpred, fun(tmin)), flush=True)


if __name__ == '__main__':
    main()
