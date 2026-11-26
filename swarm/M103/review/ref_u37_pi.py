"""Referee of M103 (short referee of the prior-art check): U37's two kinds of class-1 ends, by a basis-free observable
the prior check did not print. Pi(y) = {(a, b) : a c_P + b c_u in col C(y)} is the right kernel of S (any basis of
the left kernel of C). Along an E_T(R) arc (g != 0) the arc lies in E_T, so Pi(arc) is spanned by v(arc). The claim
"S along the arc tends to S(y0 + t k1), t = -30 c'/kappa_6" (PRIOR_ART Answer 3) predicts, at each arc point with its
(AX0) jet y1 nearby:
  - S_inf := S(y1 + t_pred k1) at g = 0 is (nearly) singular, its right null vector n_inf close to n_arc = v/|v|;
  - first kind: n_inf ~ (1, -1)/sqrt 2 (w(y0) != 0); V-end: w(y1) -> 0 like g and n_inf ~ lim v/|v| = (w', s - w')
    normalised, w' = lim w/g, which is NOT (1, -1) (the V-end condition S_inf (w', s - w')^T = 0, untested by the
    prior check).
Same tools as prior/u37_k1.py (M94's arc re-tracking, newton_ax0, Model56; M81's tracker), read-only; the S, its
right null vector and the comparisons are written here. Float64, numerical.
usage: swarm/sw run M103 swarm/M103/review/ref_u37_pi.py INDEX:DIRECTION:STEPS [...]   (e.g. 73837:minus:200)
Written 2026-11-26 by the short referee of M103 (Claude Opus 5.5).
"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.getcwd()
for d in (('swarm', 'M94'), ('swarm', 'M81'), ('swarm', 'M79', 'review')):
    sys.path.insert(0, os.path.join(ROOT, *d))
import arcs
from ref_et56 import Model56
from ax0test import newton_ax0
from ax0_odd import TMP


def S_of(M, y, h, g, s):
    """S (2 x 2, rows: a basis of the left kernel of the row-scaled C), its singular values, its right null vector,
    and v = (q + 4hs, -q + (g - 4h)s) at the jet y"""
    x = M.xfull(y, h, g, s)
    Mo = M.oddM(x).real
    q = 2 * M.ev_q(x).real
    v = np.array([q + 4 * h * s, -q + (g - 4 * h) * s])
    rs = np.maximum(np.abs(Mo).max(axis=1), 1e-300)
    U_, sv, _ = np.linalg.svd(Mo[:, :30] / rs[:, None])
    K = U_[:, 26:]
    S = K.T @ (Mo[:, 30:] / rs[:, None])
    _, sS, Vt = np.linalg.svd(S)
    n = Vt[-1]
    return S, sS, n / np.linalg.norm(n), v


def ang(a, b):
    """angle between two lines in R^2 (degrees)"""
    c = abs(float(np.dot(a, b))) / (np.linalg.norm(a) * np.linalg.norm(b))
    return math.degrees(math.acos(min(1.0, c)))


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    ix = {n: U.index(n) for n in ('e7_1', 'e8_3', 'e6_2', 'e7_2', 'e3_0', 'e3_2', 'e3_3')}
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    m11 = np.array([1.0, -1.0]) / math.sqrt(2)
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        X0 = np.array([float(t) for t in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(t) for t in st['x25']], collect=col)
        gs = np.array([abs(Y[9]) for _, Y in col]); kmin = int(np.argmin(gs))
        print('# arc %d %s: %d tracked points, min |g| = %.2e' % (idx, dn, len(col), gs[kmin]))
        print('#  g | v/g (arc) | n_arc vs v: angle | w(y1) | t_pred | sing. values of S_inf | angle(n_inf, n_arc) | '
              'angle(n_inf, (1,-1)) | angle(n_arc, (1,-1))', flush=True)
        for e in (-3.0, -3.5, -4.0, -4.5, -5.0):
            cand = [k for k in range(kmin + 1) if abs(math.log10(gs[k] + 1e-300) - e) < 0.25]
            if not cand:
                continue
            k = min(cand, key=lambda k: abs(math.log10(gs[k] + 1e-300) - e))
            _, Y = col[k]
            h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
            try:
                y = M.lift(Xk, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                z = np.concatenate([y, M.init_w(y, h, g, s, I), [g, s]])
                z, res, lst, cond = M.newton64(z, h, I, its=12)
            except Exception as ex:                                        # noqa: BLE001
                print('   lift failed at |g| ~ 1e%.1f: %s' % (e, str(ex)[:60])); continue
            ga, sa = z[54].real, z[55].real
            _, _, n_arc, v_arc = S_of(M, z[:28], h, ga, sa)
            cprime = (z[54] * z[ix['e7_1']]).real
            y0 = z[:28].copy(); y0[ix['e7_1']] = 0; y0[ix['e8_3']] = 0
            y1, s1, r1, its, first = newton_ax0(M, y0, h, z[55], ix['e7_1'])
            if not r1 < 1e-11:
                print('   (AX0) Newton failed (%.1e)' % r1); continue
            y1 = y1.real.astype(complex); sr = complex(s1.real).real
            e30, e32, e33 = (y1[ix[n]].real for n in ('e3_0', 'e3_2', 'e3_3'))
            kap6 = -120 * (3 * e30 - e32 + 2 * (h - sr) * e33 + h * h * (h - sr))
            tpred = -30 * cprime / kap6
            yi = y1.copy()
            yi[ix['e6_2']] += tpred
            yi[ix['e7_2']] += tpred * (-2.5 * (2 * e33 + h * h))
            _, sSi, n_inf, _ = S_of(M, yi, h, 0.0, sr)
            print('  %+.2e | (%+.4f, %+.4f) | %.1e | %+.2e | %+.4f | %.2e %.2e | %.2e | %6.2f | %6.2f'
                  % (ga, v_arc[0] / ga, v_arc[1] / ga, ang(n_arc, v_arc), -2 * e33, tpred, sSi[0], sSi[1],
                     ang(n_inf, n_arc), ang(n_inf, m11), ang(n_arc, m11)), flush=True)


if __name__ == '__main__':
    main()
