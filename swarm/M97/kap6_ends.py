"""M97 (brief item 4b): kappa_6 at M94's class-3 / "e5_1 escapes" ends and the small-sigma_13 ends (PRIOR_ART.md,
Soundness: the hypothesis that they are kappa_6 -> 0 ends).  M94's classify2.py machinery (M81's tracker, M79's
Model56 Newton, float64): along the final approach of each half-arc to g = 0, kappa_6 = -120 (3 e3_0 - e3_2 +
2 (h - s) e3_3 + h^2 (h - s)) (68342c39), |e5_1|, sigma_13/sigma_1 of A(g = 0), and kappa_6 extrapolated to g = 0 by a
least-squares line in g through the points with |g| < 2e-4 (the value AT the end, not at the last arc point: h and s
still move along the arc; K91, the orchestrator's note of 26 Nov).  Numerical (float64).
usage: swarm/sw run M97 swarm/M97/kap6_ends.py swarm/M97/runs/kap6_ends_list.txt
Last updated 2026-11-26 12:10 by M97 (Claude Opus 5.5)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94'))
import classify2 as C2
import numpy as np, json


def main():
    C2.arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = C2.Model56(evencore=os.path.join(C2.TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    ix = {n: U.index(n) for n in ('e3_0', 'e3_2', 'e3_3', 'e5_1')}
    hi = [i for i, n in enumerate(U) if int(n[1]) >= 6]
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for line in open(sys.argv[1]):
        if line.startswith('#') or not line.strip():
            continue
        idx, dn, K = line.split()[:3]
        idx, K = int(idx), int(K)
        X0 = np.array([float(v) for v in st_all[idx]['X']])
        try:
            Y0, res, nd = C2.arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), C2.arcs.plane(11, 1.0))
            col = []
            C2.arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st_all[idx]['x25']], collect=col)
        except Exception as ex:
            print('%6d %-5s | track failed: %s' % (idx, dn, ex), flush=True)
            continue
        gs = np.array([abs(Y[9]) for _, Y in col])
        kmin = int(np.argmin(gs))
        pts, k = [], kmin
        while k >= 0 and gs[k] < 2e-3:
            if gs[k] > 2e-6:
                pts.append(k)
            k -= 1
        rec = []
        for k in pts[::-1]:
            step, Y = col[k]
            h = float(Y[11]); X = Y[:11].astype(complex); g, s = X[9], X[10]
            try:
                y = M.lift(X, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, last, cond = M.newton64(z, h, I, its=12)
            except Exception:
                continue
            if not np.isfinite(res) or res > 1e-9:
                continue
            yy = z[:28].real
            gg, ss = z[54].real, z[55].real
            e30, e32, e33 = yy[ix['e3_0']], yy[ix['e3_2']], yy[ix['e3_3']]
            kap = -120 * (3 * e30 - e32 + 2 * (h - ss) * e33 + h * h * (h - ss))
            d, s1, s2 = C2.defect(M, yy.copy(), h, ss, hi)
            rec.append((gg, h, ss, kap, abs(yy[ix['e5_1']]), s2, abs(3 * e30 - e32) + abs(2 * (h - ss) * e33)
                        + abs(h * h * (h - ss))))
        uniq = {}
        for r in rec:                          # the tracker can repeat a point (it stalls): one record per g
            uniq.setdefault(round(r[0], 12), r)
        rec = sorted(uniq.values(), key=lambda r: -abs(r[0]))
        if len(rec) < 2:
            print('%6d %-5s | too few distinct polished points (%d)%s' % (idx, dn, len(rec), '' if not rec else
                  ': g %+.3e h %.6f s %+.6f kappa_6 %+.6e (term scale 120 x %.3e) |e5_1| %.3e sigma13/sigma1 %.1e'
                  % (rec[0][0], rec[0][1], rec[0][2], rec[0][3], rec[0][6], rec[0][4], rec[0][5])), flush=True)
            continue
        print('%6d %-5s | %d points, |g| %.1e..%.1e' % (idx, dn, len(rec), abs(rec[0][0]), abs(rec[-1][0])), flush=True)
        lg = np.log10([abs(r[0]) for r in rec])
        pick = sorted({int(np.argmin(np.abs(lg - t))) for t in np.linspace(lg[0], lg[-1], 6)})
        for k in pick:
            r = rec[k]
            print('     g %+.3e  h %.6f  s %+.6f  kappa_6 %+.6e  kappa_6/(120 x term scale) %+.2e  kappa_6/g %+.3e  '
                  '|e5_1| %.3e  sigma13/sigma1 %.1e' % (r[0], r[1], r[2], r[3], r[3] / (120 * r[6]), r[3] / r[0], r[4],
                                                      r[5]), flush=True)
        sel = [r for r in rec if abs(r[0]) < 2e-4]
        if len(sel) < 3:
            sel = rec[-3:]
        span = max(abs(r[0]) for r in sel) / min(abs(r[0]) for r in sel)
        dk = np.polyfit(np.log10([abs(r[0]) for r in rec[-min(len(rec), 8):]]),
                        np.log10([abs(r[3]) for r in rec[-min(len(rec), 8):]]), 1)[0] if len(rec) >= 3 else float('nan')
        print('     slope of log|kappa_6| against log|g| over the last points: %+.2f (1: kappa_6 ~ g; 0: kappa_6 -> const)'
              % dk, flush=True)
        if span < 3:
            print('     no extrapolation: the last points span |g| by a factor %.2f only (the tracker stalls)' % span,
                  flush=True)
        else:
            A = np.vstack([[r[0] for r in sel], np.ones(len(sel))]).T
            c = np.linalg.lstsq(A, np.array([r[3] for r in sel]), rcond=None)[0]
            ch = np.linalg.lstsq(A, np.array([r[1] for r in sel]), rcond=None)[0]
            cs_ = np.linalg.lstsq(A, np.array([r[2] for r in sel]), rcond=None)[0]
            print('     extrapolated to g = 0 (%d points): kappa_6 -> %+.5e at (h, s) -> (%.5f, %+.5f)'
                  % (len(sel), c[1], ch[1], cs_[1]), flush=True)


if __name__ == '__main__':
    main()
