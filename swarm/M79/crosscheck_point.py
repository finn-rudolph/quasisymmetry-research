"""M79: independent evaluation of fibre points of the kernel form in M56's raw Q-model (M40's model lifted to Q).

For a point X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0..w3, g, s) over h (complex): the 23 eliminated even coordinates by
M70's back-substitution (evencore_q.pkl 'elim': x_i = num_i / cf_i, in reverse order; the five free coordinates 0, as
in M65), then, in complex float64 directly from qmodel.pkl (not from M70's cores):
  - the 28 raw even invariant conditions (residual relative to the sum of |terms|);
  - the full linearised odd matrix M = [C | c_P | c_u] (28 x 32): singular values of C (rank C = 22 + rank C', 26 when
    rank C' = 4), and "v in Pi": the least-squares residual of C z = -(v_P c_P + v_u c_u) relative to |b|, with
    v = (q + 4hs, -q + (g - 4h)s), q = 2 u2_200(y) from the Q-model (M40 Lemma 1; M70: v = (-2 e3_3, 2 e3_3 + g s));
  - controls at the same point: v_u multiplied by 1.001 (must fail), and g moved by 1e-3 (even conditions fail).
usage: crosscheck_point.py TMP POINTS.npy idx [idx ...] [--h H]
"""
import sys, os, pickle, json
import numpy as np


class RawModel:
    def __init__(self, tmp):
        Q = pickle.load(open(os.path.join(tmp, 'qmodel.pkl'), 'rb'))
        E = pickle.load(open(os.path.join(tmp, 'evencore_q.pkl'), 'rb'))
        self.names = Q['names']; assert E['names'] == self.names
        self.nv = len(self.names)
        self.idx = {n: i for i, n in enumerate(self.names)}
        tl = lambda d: (np.array(list(d.keys()), dtype=np.int64).reshape(-1, self.nv),
                        np.array([float(c) for c in d.values()]))
        self.inv = [tl(Q['inv'][lab]) for lab in Q['inv_labels']]
        self.onames = Q['onames']
        self.olabels = Q['odd_labels']
        self.oddt = [[tl(Q['odd'][(st, mon, n)]) if (st, mon, n) in Q['odd'] else None for n in self.onames]
                     for (st, mon) in self.olabels]
        self.u2 = tl(Q['ex']['u2_200'])
        self.elim = [(v, tl(num), tl(cf)) for (v, num, cf) in E['elim']]
        self.free = E['free']

    def ev(self, t, x, absval=False):
        M, c = t
        if len(c) == 0:
            return 0.0
        vals = np.prod(np.where(M > 0, x[None, :] ** M, 1.0), axis=1)
        if absval:
            return np.sum(c * vals), np.sum(np.abs(c * vals))
        return np.sum(c * vals)

    def jet(self, X, h):
        x = np.zeros(self.nv, dtype=complex)
        for n, val in zip(['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4'], X[:5]):
            x[self.idx[n]] = val
        x[self.idx['ph']] = h; x[self.idx['pg']] = X[9]; x[self.idx['ps']] = X[10]
        for v, num, cf in reversed(self.elim):
            x[self.idx[v]] = self.ev(num, x) / self.ev(cf, x)
        return x

    def check(self, X, h, vscale=1.0, gshift=0.0):
        X = np.array(X, dtype=complex).copy()
        x = self.jet(X, h)
        if gshift:
            x[self.idx['pg']] += gshift
        res = []
        for t in self.inv:
            v, a = self.ev(t, x, absval=True)
            res.append(abs(v) / max(a, 1e-300))
        M = np.array([[self.ev(t, x) if t is not None else 0.0 for t in row] for row in self.oddt])
        C = M[:, :30]; cP = M[:, 30]; cu = M[:, 31]
        hh, g, s = x[self.idx['ph']], x[self.idx['pg']], x[self.idx['ps']]
        q = 2 * self.ev(self.u2, x)
        vP = q + 4 * hh * s; vu = (-q + (g - 4 * hh) * s) * vscale
        b = -(vP * cP + vu * cu)
        # column scaling of C for the rank decision
        cs = np.maximum(np.max(np.abs(C), axis=0), 1e-300)
        Cs = C / cs[None, :]
        sv = np.linalg.svd(Cs, compute_uv=False)
        z, *_ = np.linalg.lstsq(Cs, b, rcond=None)
        rel = np.linalg.norm(Cs @ z - b) / np.linalg.norm(b)
        return dict(even_res=float(max(res)), sv=sv, vin=float(rel),
                    v_m70=(complex(-2 * X[2]), complex(2 * X[2] + X[9] * X[10])), v_q=(complex(vP), complex(vu / vscale)))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    h = 1.0
    if '--h' in sys.argv:
        h = complex(sys.argv[sys.argv.index('--h') + 1]); args.remove(sys.argv[sys.argv.index('--h') + 1])
    tmp, pts = args[0], np.load(args[1])
    R = RawModel(tmp)
    for i in [int(a) for a in args[2:]]:
        X = pts[i]
        out = R.check(X, h)
        sv = out['sv']
        print('point %d: (g, s) = (%.5f%+.5fj, %.5f%+.5fj)' % (i, X[9].real, X[9].imag, X[10].real, X[10].imag))
        print('  raw even conditions: max |F_i| / sum |terms| = %.1e' % out['even_res'])
        print('  C (28 x 30, columns scaled): singular values 26, 27: %.1e, %.1e (ratio sv27/sv26 %.1e); numerical rank '
              'at 1e-10: %d' % (sv[25], sv[26], sv[26] / sv[25], int(np.sum(sv > 1e-10 * sv[0]))))
        print('  v from q (Q-model) %s vs M70 form %s' % (np.round(out['v_q'], 10), np.round(out['v_m70'], 10)))
        print('  v in Pi: least-squares residual |C z - b| / |b| = %.1e' % out['vin'])
        c1 = R.check(X, h, vscale=1.001)
        c2 = R.check(X, h, gshift=1e-3)
        print('  controls: v_u x 1.001 -> residual %.1e; g + 1e-3 -> even residual %.1e' % (c1['vin'], c2['even_res']))


if __name__ == '__main__':
    main()
