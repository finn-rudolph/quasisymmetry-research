"""M94: the odd linearised system of M40's model at an (AX0) stage-9 jet y0 + t SB_7^c (g = 0), as t -> infinity.

Why do arcs of E_T(R) end at (AX0) stage-9 jets?  E_T = {v(y) in Pi(y)}, Pi(y) = {(a, b): C w + a c_P + b c_u = 0}.
With K = an orthonormal basis of the left kernel of the (row- and column-scaled) C (28 x 30, rank 26), put
   S = K^T [c_P | c_u]  (2 x 2; M56's Schur complement up to scaling; det S = 0 is the non-rigid surface H),
   e = S v             (2-vector; e = 0 is E_T),
   K4 = K^T restricted to the stage-9 rows (1,0,4), (1,1,3), (1,2,2), (3,1,1) with weights 5, 4, 3, 2 (M96's identity:
        S v = K4 (F1, F2, F3, F4) up to M96's normalisation of F3, F4).
Printed for t = e7_1 = 0, 1, 10, ..., 1e6: the singular values of C (26th, 27th), of S, |e| / (|S| |v|), singular
values of K4.  Float64.  usage: ax0_odd.py INDEX:DIRECTION:STEPS
"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import pickle
import arcs
from ref_et56 import Model56
from ax0test import newton_ax0, evF

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')


def odd_data(M, y, h, g, s, rows4):
    x = M.xfull(y, h, g, s)
    Mo = M.oddM(x).real
    q = 2 * M.ev_q(x).real
    v = np.array([q + 4 * h * s, -q + (g - 4 * h) * s])
    C = Mo[:, :30]
    rs = np.maximum(np.abs(Mo).max(axis=1), 1e-300)
    Cs = C / rs[:, None]
    cs = np.maximum(np.abs(Cs).max(axis=0), 1e-300)
    Cs = Cs / cs[None, :]
    Uu, sv, Vt = np.linalg.svd(Cs)
    K = Uu[:, 26:]                                   # left kernel of the scaled C (rows scaled by rs)
    cPu = Mo[:, 30:] / rs[:, None]
    S = K.T @ cPu
    e = S @ v
    sS = np.linalg.svd(S, compute_uv=False)
    K4 = (K.T / rs[None, :])[:, rows4] * np.array([5.0, 4.0, 3.0, 2.0])[None, :]
    s4 = np.linalg.svd(K4, compute_uv=False)
    return sv[25] / sv[0], sv[26] / sv[0], sS, np.linalg.norm(e) / (sS[0] * np.linalg.norm(v) + 1e-300), s4, v


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
    ol = [tuple(l) for l in Q['odd_labels']]
    rows4 = [ol.index((9, m)) for m in ((1, 0, 4), (1, 1, 3), (1, 2, 2), (3, 1, 1))]
    U = [M.names[i] for i in M.U]
    i71 = U.index('e7_1'); i83 = U.index('e8_3')
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        gs = np.array([abs(Y[9]) for _, Y in col]); kmin = int(np.argmin(gs))
        print('# arc %d %s' % (idx, dn))
        print('# (a) along the arc: g, g*e7_1 | sv26/sv1, sv27/sv1 of C | sing. values of S | |S v|/(|S||v|) | sing. values of K4 (ratio)')
        last = None
        for e in (-2.0, -2.5, -3.0, -3.5, -4.0, -4.5, -5.0):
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
            except Exception:
                continue
            a, b, sS, er, s4, v = odd_data(M, z[:28], h, z[54].real, z[55].real, rows4)
            print('   g %+.2e ge71 %+.3e | %.1e %.1e | %.2e %.2e | %.1e | %.2e %.2e (%.1e) | v (%+.3e, %+.3e)' %
                  (z[54].real, z[54].real * z[i71].real, a, b, sS[0], sS[1], er, s4[0], s4[1], s4[1] / s4[0], v[0], v[1]))
            last = (z, h)
        if last is None:
            continue
        z, h = last
        y0 = z[:28].copy(); y0[i71] = 0; y0[i83] = 0
        y1, s1, r1, its, first = newton_ax0(M, y0, h, z[55], i71)
        print('# (b) at the (AX0) jet next to the last point (Newton residual %.1e), y = y0 + t SB_7^c at g = 0:' % r1)
        if not (r1 < 1e-11):
            continue
        keep = [i for i in range(28) if i != i71]
        for t in (0.0, 1.0, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6):
            y = y1.copy(); y[i71] = t
            for _ in range(3):                         # re-solve the other coordinates (affine in levels >= 6)
                Fv, dF, sc = evF(M, y, h, 0.0, s1)
                J = dF[:, [M.U[i] for i in keep]]
                d, *_ = np.linalg.lstsq(J / sc[:, None], -Fv / sc, rcond=None)
                y[keep] = y[keep] + d
            Fv, dF, sc = evF(M, y, h, 0.0, s1)
            a, b, sS, er, s4, v = odd_data(M, y, h, 0.0, s1.real, rows4)
            print('   t %.0e (F res %.0e) | %.1e %.1e | %.2e %.2e | %.1e | %.2e %.2e (%.1e)' %
                  (t, np.max(np.abs(Fv) / sc), a, b, sS[0], sS[1], er, s4[0], s4[1], s4[1] / s4[0]))


if __name__ == '__main__':
    main()
