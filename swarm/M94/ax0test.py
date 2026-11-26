"""M94: is the g -> 0 end of an E_T(R) half-arc an (AX0) stage-9 jet?

(AX0) stage-9 jets in M40's model (M56's Q-model, the five free coordinates 0): zeros of the 28 even conditions
F(y; h, g = 0, s).  At g = 0 the coordinate e7_1 enters no z-type condition (sbchain.py), so e7_1 := 0 is a sixth
normalisation and F = 0 is 28 equations in the 27 other coordinates: with s as an unknown at fixed h the system is
square.  For each half-arc: re-track to the end, lift and polish the last points with 1e-5 < |g| < 1e-3 (as
jetorders.py), then run Newton on  F(y27, s; h, g = 0) = 0  from (y with e7_1 = e8_3 = 0, s).  An end that is the
limit of an (AX0) stage-9 jet gives a zero at distance O(|g|) from the start, with distance falling like |g| over the
points; no nearby zero otherwise.  Numerical (float64).  usage: ax0test.py INDEX:DIRECTION:STEPS [...]
"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import arcs
from ref_et56 import Model56, cbin

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')


def evF(M, y, h, g, s):
    nv = M.nv
    x = M.xfull(y, h, g, s)
    P = M.ptab(x)
    mon, dmon = M.F.ev(P, grad=True)
    Fv = cbin(M.F.tg, mon, 28)
    dF = cbin((M.F.tg[:, None] * (nv + 1) + M.F.var).ravel(), dmon.ravel(), 28 * (nv + 1)).reshape(28, nv + 1)
    sc = np.bincount(M.F.tg, weights=np.abs(mon), minlength=28)
    return Fv, dF, sc


def newton_ax0(M, y, h, s, i71, its=30):
    """Newton on F(y27, s; h, 0) = 0 (e7_1 fixed at 0); returns y, s, relative residual, iterations, first step"""
    y = y.copy(); y[i71] = 0.0
    keep = [i for i in range(28) if i != i71]
    first = None
    for it in range(its):
        Fv, dF, sc = evF(M, y, h, 0.0, s)
        J = np.zeros((28, 28), dtype=complex)
        J[:, :27] = dF[:, [M.U[i] for i in keep]]
        J[:, 27] = dF[:, M.is_]
        z = np.concatenate([y[keep], [s]])
        cs = np.maximum(np.abs(z), 1.0)
        A = (J * cs[None, :]) / sc[:, None]
        try:
            d = np.linalg.solve(A, -Fv / sc)
        except np.linalg.LinAlgError:
            return y, s, np.inf, it, first
        st = float(np.max(np.abs(d)))
        if first is None:
            first = st
        if st > 1e6 or not np.isfinite(st):
            return y, s, np.inf, it, first
        lam = 1.0 if st < 0.5 else 0.5 / st
        z = z + lam * d * cs
        y[keep] = z[:27]; s = z[27]
        if st < 1e-13:
            break
    Fv, dF, sc = evF(M, y, h, 0.0, s)
    return y, s, float(np.max(np.abs(Fv) / sc)), it + 1, first


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    i71 = U.index('e7_1'); i83 = U.index('e8_3')
    lo = [i for i, n in enumerate(U) if int(n[1]) <= 5]
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        print('# arc %d %s: re-tracked %d points, end %s' % (idx, dn, len(col), out.get('end')))
        gs = np.array([abs(Y[9]) for _, Y in col])
        done = set()
        for e in (-2.0, -2.5, -3.0, -3.5, -4.0, -4.5, -5.0):
            k = int(np.argmin(np.abs(np.log10(gs + 1e-300) - e)))
            if k in done or abs(math.log10(gs[k] + 1e-300) - e) > 0.25:
                continue
            done.add(k)
            step, Y = col[k]
            h = float(Y[11]); X = Y[:11].astype(complex); g, s = X[9], X[10]
            try:
                y = M.lift(X, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, last, cond = M.newton64(z, h, I, its=12)
            except Exception as ex:
                print('   step %d failed: %s' % (step, ex)); continue
            y = z[:28].copy(); g = z[54].real; s = z[55]
            e71 = y[i71].real
            y0 = y.copy(); y0[i71] = 0; y0[i83] = 0
            y1, s1, r1, its, first = newton_ax0(M, y0, h, s, i71)
            dlo = float(np.max(np.abs(y1[lo] - y[lo]))) if np.isfinite(r1) else float('nan')
            print('   g %+.3e h %.6f s %+.6f | e7_1 %+.2e g*e7_1 %+.3e | (AX0) Newton: res %.1e its %d first step %.1e | '
                  'max |d y_lo| %.2e, ds %+.2e, Im %.1e' % (g, h, s.real, e71, g * e71, r1, its, first or 0, dlo,
                                                   (s1 - s).real, float(np.max(np.abs(y1.imag)))), flush=True)


if __name__ == '__main__':
    main()
