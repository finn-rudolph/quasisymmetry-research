"""M44 corner, order 5: numerical search for solutions of the order-3 ODE on which the order-5 relation R vanishes
identically (for some order-5 constants a2, c2, P2).  Arb series at 256 bits, Newton in float64 on midpoints.

Unknowns: x = (f2, f3, a1, c1, P1) at a base point normalised to f0 = 1, f1 = 1 (f' != 0 there), and o5 = (a2, c2, P2).
Equations: Taylor coefficients R^(k) = M[k] . (1, a2, c2, P2) = 0 for k = 0..KN (KN = 7: square), checked on k <= KC.
usage: ord5_search.py power | multi <nstart> <seed>
"""
import sys, random
import numpy as np
from flint import arb, ctx
import ord5_num as O

O.BACK['mode'] = 'arb'
ctx.prec = 256


def M_float(pt, K):
    M = O.matrix(pt, K)
    return np.array([[float(c.mid()) for c in row] for row in M])


def scaled(M):
    """row scaling: Taylor coefficient k by the row norm (keeps the rank)."""
    n = np.linalg.norm(M, axis=1, keepdims=True)
    n[n == 0] = 1.0
    return M / n


def report(pt, K=11):
    M = scaled(M_float(pt, K))
    s4 = np.linalg.svd(M, compute_uv=False)
    s3 = np.linalg.svd(M[:, 1:], compute_uv=False)
    return s4, s3


if __name__ == '__main__' and sys.argv[1] == 'power':
    # power-law solution g = z^m of the order-3 system: 8 m^3 - 13 m^2 + 8 m - 2 = 0, P1 = 0, kappa = mu/(1-m)
    import mpmath as mp
    mp.mp.dps = 60
    m = mp.findroot(lambda t: 8 * t ** 3 - 13 * t ** 2 + 8 * t - 2, 0.7)
    print('m =', mp.nstr(m, 30))
    ma = arb(mp.nstr(m, 60))
    f0, f1, f2, f3 = arb(1), -ma, ma * (ma + 1), -ma * (ma + 1) * (ma + 2)
    for mu in (0.0, 0.3, -1.0, 2.5):
        mua = arb(mu)
        kap = mua / (1 - ma)
        a1 = (3 * mua - 2 * kap) / 2
        c1 = (16 * kap - 2 * a1) / 3
        pt = (f0, f1, f2, f3, a1, c1, arb(0))
        # check the ODE: f'''' = Phi
        ctx.cap = 12
        fs_ = O.solve_f(*pt, 8)
        f4_true = ma * (ma + 1) * (ma + 2) * (ma + 3)
        print(f'mu={mu}: f_4 from the ODE {float((fs_[4] * 24).mid()):.12f}  power law {float(f4_true.mid()):.12f}')
        s4, s3 = report(pt)
        print('   singular values of [R0|Ra2|Rc2|RP2] (12 rows, rows normalised):', np.array2string(s4, precision=3),
              ' of [Ra2|Rc2|RP2]:', np.array2string(s3, precision=3))
    sys.exit(0)

if __name__ == '__main__' and sys.argv[1] == 'multi':
    nstart, seed = int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    KN, KC = 7, 11
    found = []

    def Fx(x):
        pt = (1.0, 1.0, x[0], x[1], x[2], x[3], x[4])
        M = M_float(pt, KN)
        return M

    for st in range(nstart):
        x = np.array([rng.uniform(-3, 3) for _ in range(5)])
        o5 = None
        ok = False
        try:
            for it in range(40):
                M = Fx(x)
                rs = np.linalg.norm(M, axis=1)
                Ms = M / rs[:, None]
                if o5 is None:
                    o5 = np.linalg.lstsq(Ms[:, 1:], -Ms[:, 0], rcond=None)[0]
                F = Ms @ np.concatenate([[1.0], o5])
                nF = np.linalg.norm(F)
                if nF < 1e-11:
                    ok = True
                    break
                Jx = np.zeros((KN + 1, 5))
                h = 1e-7
                for j in range(5):
                    xp = x.copy(); xp[j] += h
                    Mp = Fx(xp) / rs[:, None]
                    Jx[:, j] = (Mp @ np.concatenate([[1.0], o5]) - F) / h
                Jf = np.concatenate([Jx, Ms[:, 1:]], axis=1)
                step = np.linalg.lstsq(Jf, -F, rcond=None)[0]
                t = 1.0
                while t > 1e-4:
                    xn = x + t * step[:5]; on = o5 + t * step[5:]
                    try:
                        Mn = Fx(xn) / rs[:, None]
                        if np.linalg.norm(Mn @ np.concatenate([[1.0], on])) < nF:
                            break
                    except Exception:
                        pass
                    t *= 0.5
                x, o5 = xn, on
                if not np.all(np.isfinite(x)) or np.max(np.abs(x)) > 1e4:
                    break
        except Exception as e:
            print(f'start {st}: exception {type(e).__name__}', flush=True)
            continue
        if ok:
            pt = (1.0, 1.0, *x)
            s4, s3 = report(pt, KC)
            q = x[0] - 2.0          # f f'' - 2 f'^2 at the point
            print(f'start {st}: root of rows 0..{KN}: x={np.array2string(x, precision=6)} o5={np.array2string(o5, precision=4)} '
                  f'q={q:.3e}; rows 0..{KC}: s4={s4[-1] / s4[0]:.2e} s3={s3[-1] / s3[0]:.2e}', flush=True)
            found.append((x, o5, s4[-1] / s4[0]))
        else:
            print(f'start {st}: no convergence (|F|={nF:.2e})', flush=True)
    print('roots of the square system:', len(found), '; of these with rank drop on rows 0..11 (s4 < 1e-8):',
          sum(1 for a in found if a[2] < 1e-8))
