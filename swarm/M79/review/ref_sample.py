"""Referee of M79: high-precision check of a random sample of M79's union points in M56's raw Q-model.

For each sampled point X (M79's 11 coordinates at h = 1): starting point of the 56 x 56 system 'ET' (ref_et56.py) by
M70's back-substitution and least squares for w; Newton in float64, then in acb at 256 and PREC bits; complex
Krawczyk on a box of relative radius 2^-RHO at PREC bits.  PASS means: exactly one zero of 'ET' (h = 1) in the box,
the box excludes g = 0 and s = 0 (so the zero is a point of E_T, exact relative to M56's Q-model), and the zero's
(e3_1, e3_2, e3_3, e4_2, e4_4, g, s) agree with M79's stored X to the stated scaled distance.  Also: rank C = 26 at
the zero (a 26 x 26 minor C_{J,I} whose determinant, enclosed on the box, excludes 0; rank C <= 26 is bcdabf6c).

Sample: SEED's random points of the union, plus edge cases (smallest |s|, smallest |g|, largest max |X|, the closest
pairs, points that failed M79's last-update test, real points in D_ell).
usage: ref_sample.py UNION.npy NRANDOM SEED [PREC RHO] > log
"""
import sys, os, time, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ref_et56 import Model56, Acb56
import flint
from flint import acb, arb, acb_mat

CORE_IDX = [0, 1, 2, 3, 4, 9, 10]


def closest_pairs(U, k):
    """the k closest pairs in the scaled max-norm, found among pairs with nearby (g, s) (cKDTree on (g, s))"""
    from scipy.spatial import cKDTree
    gs = U[:, 9:11]
    sc = np.maximum(np.abs(gs), 1.0)
    pts = np.column_stack([gs.real / sc, gs.imag / sc])
    T = cKDTree(pts)
    pairs = T.query_pairs(r=1e-2, output_type='ndarray')
    d = np.max(np.abs(U[pairs[:, 0]] - U[pairs[:, 1]]) / np.maximum(np.abs(U[pairs[:, 0]]), 1.0), axis=1)
    o = np.argsort(d)[:k]
    return [(int(pairs[i, 0]), int(pairs[i, 1]), float(d[i])) for i in o]


def check_point(M, A, X, prec, rho, tag):
    t0 = time.time()
    out = dict(tag=tag)
    y = M.lift(X, 1.0)
    g, s = X[9], X[10]
    try:
        with np.errstate(over='raise', invalid='raise'):
            I, r25, r26 = M.choose_I(y, 1.0, g, s)
            w = M.init_w(y, 1.0, g, s, I)
            z = np.concatenate([y, w, [g, s]])
            z, res, last, cond = M.newton64(z, 1.0, I, its=6)
        if not (np.all(np.isfinite(z)) and res < 1e-6):
            raise ValueError('float64 Newton did not converge')
        z = list(z)
    except (FloatingPointError, ValueError, np.linalg.LinAlgError):
        # the jet overflows float64: start in acb
        I, w = A.init_w_acb(y, 1.0, g, s)
        z = [complex(v) for v in y] + w + [complex(g), complex(s)]
        res = last = cond = float('nan')
        out['float64_overflow'] = True
    out.update(res64=res, step64=last, cond64=cond)
    zz, st1 = A.newton(z, 1, I, prec=256, its=12, tol_bits=200)
    zz, st2 = A.newton(zz, 1, I, prec=prec, its=4, tol_bits=prec - 40)
    out.update(step256=st1, steplast=st2)
    ok, marg, Xb, MX = A.krawczyk(zz, 1, I, rho_bits=rho, prec=prec)
    out.update(krawczyk=bool(ok), margin=marg)
    gb, sb = Xb[54], Xb[55]
    out['g_excl0'] = bool(not gb.contains(0)); out['s_excl0'] = bool(not sb.contains(0))
    zm = np.array([complex(x.mid()) for x in zz])   # (may overflow to inf only for |y| > 1e308)
    # compare with M79's X: core coordinates (y positions of e3_1.. e4_4) and g, s
    ycore = [M.U.index(i) for i in M.core]
    mine = np.array([zm[k] for k in ycore] + [zm[54], zm[55]])
    theirs = X[CORE_IDX]
    out['dist_to_M79'] = float(np.max(np.abs(mine - theirs) / np.maximum(np.abs(theirs), 1.0)))
    out['g'] = complex(zm[54]); out['s'] = complex(zm[55])
    out['abs_g_lower'] = float(abs(gb).lower()); out['abs_s_lower'] = float(abs(sb).lower())
    out['maxabs'] = float(np.max(np.abs(zm[:28])))
    # rank C = 26: a 26 x 26 minor of C (columns I, rows by pivoted QR of C_I^T) on the box
    import scipy.linalg as sl
    import math
    def l2(x):
        a = arb(abs(x).upper())
        v = float(a.log() / arb(2).log()) if not (a == 0) else float('nan')
        return math.floor(v) if v == v else -10000
    ce = [max(l2(MX[r][c]) for r in range(28)) for c in I]
    Cs = np.array([[complex((MX[r][c] * arb(2) ** (-e - 1)).mid()) for c, e in zip(I, ce)] for r in range(28)])
    _, R, piv = sl.qr(Cs.T, pivoting=True)
    Jr = sorted(piv[:26].tolist())
    flint.ctx.prec = prec
    D = acb_mat([[MX[r][c] for c in I] for r in Jr]).det()
    out['detCJI_excl0'] = bool(not D.contains(0))
    out['I'] = I; out['J'] = Jr
    out['pass'] = bool(ok and out['g_excl0'] and out['s_excl0'] and out['dist_to_M79'] < 1e-6)
    out['time'] = time.time() - t0
    out['g40'] = gb.str(40, radius=False); out['s40'] = sb.str(40, radius=False)
    # real zero: midpoint exactly real and the box conjugation-symmetric, so the unique zero in it is real
    out['mid_real'] = bool(all(x.imag == 0 for x in zz))
    if out['mid_real']:
        dv = gb.real * (gb.real - 4 + 4 * sb.real)       # D_ell at h = 1: g (g - 4h + 4s) > 0
        out['dell'] = '+' if dv > 0 else ('-' if dv < 0 else '?')
    return out


def main():
    extra = None
    if '--idx' in sys.argv:
        k = sys.argv.index('--idx'); extra = [int(a) for a in sys.argv[k + 1].split(',')]; del sys.argv[k:k + 2]
    upath, nrand, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    prec = int(sys.argv[4]) if len(sys.argv) > 4 else 700
    rho = int(sys.argv[5]) if len(sys.argv) > 5 else 200
    U = np.load(upath)
    print('# ref_sample %s: %d points; random %d (seed %d); PREC %d, RHO %d; %s' % (
        upath, len(U), nrand, seed, prec, rho, time.strftime('%Y-%m-%d %H:%M')), flush=True)
    rng = np.random.default_rng(seed)
    picks = [(int(i), 'random') for i in rng.choice(len(U), nrand, replace=False)]
    ab = np.abs(U)
    for i in np.argsort(ab[:, 10])[:3]:
        picks.append((int(i), 'small |s|'))
    for i in np.argsort(ab[:, 9])[:3]:
        picks.append((int(i), 'small |g|'))
    for i in np.argsort(-ab.max(axis=1))[:3]:
        picks.append((int(i), 'large max|X|'))
    cp = closest_pairs(U, 3)
    for a, b, d in cp:
        picks.append((a, 'closest pair (%.2e)' % d)); picks.append((b, 'closest pair (%.2e)' % d))
    for i in (14, 201, 44528):          # failed M79's last-update test (verify_union_final.txt)
        picks.append((i, 'M79 verify fail'))
    nreal = np.max(np.abs(U.imag) / np.maximum(np.abs(U), 1.0), axis=1) < 1e-8
    g, s = U[:, 9].real, U[:, 10].real
    dell = np.where(nreal & (g * (g - 4 + 4 * s) > 0))[0]
    for i in rng.choice(dell, 3, replace=False):
        picks.append((int(i), 'real, D_ell'))
    if extra is not None:
        picks = [(i, 'listed') for i in extra]
    M = Model56(evencore=os.path.join('swarm', 'M79', 'scratch', 'tmp', 'evencore_q.pkl'))
    A = Acb56(M)
    res = []
    for i, tag in picks:
        X = U[i].copy()
        if tag == 'real, D_ell':
            X = X.real.astype(complex)
        try:
            o = check_point(M, A, X, prec, rho, tag)
        except Exception as e:
            o = dict(tag=tag, pass_=False, error=repr(e), **{'pass': False})
        o['index'] = i
        res.append(o)
        if 'error' in o:
            print('%6d %-22s ERROR %s' % (i, tag, o['error']), flush=True)
            continue
        print('%6d %-24s %s  Krawczyk %s margin %.1e | g, s excl. 0 %s %s | rank C = 26 %s | dist to M79 %.1e | '
              'float64 res %.1e cond %.1e | |g| %.2e |s| %.2e max|y| %.1e | g = %.6f%+.6fi s = %.6f%+.6fi | %.1fs' % (
                  i, tag, 'PASS' if o['pass'] else 'FAIL', o['krawczyk'], o['margin'], o['g_excl0'], o['s_excl0'],
                  o['detCJI_excl0'], o['dist_to_M79'], o['res64'], o['cond64'], abs(o['g']), abs(o['s']),
                  o['maxabs'], o['g'].real, o['g'].imag, o['s'].real, o['s'].imag, o['time']), flush=True)
    npass = sum(1 for o in res if o.get('pass'))
    nrank = sum(1 for o in res if o.get('detCJI_excl0'))
    nr = [o for o in res if o['tag'] == 'random']
    print('summary: %d of %d sampled points certified (Krawczyk PASS, g s != 0 on the box, within 1e-6 of M79); '
          'random: %d of %d; rank C = 26 certified at %d; largest distance to M79 %.1e; largest margin %.1e' % (
              npass, len(res), sum(1 for o in nr if o.get('pass')), len(nr), nrank,
              max(o.get('dist_to_M79', 0) for o in res), max(o.get('margin', 0) for o in res)), flush=True)
    # certified points are pairwise distinct (boxes of radius 2^-RHO relative; compare the midpoints)
    pts = [(o['index'], o['g'], o['s']) for o in res if o.get('pass')]
    dmin = min((max(abs(a[1] - b[1]) / max(abs(a[1]), 1), abs(a[2] - b[2]) / max(abs(a[2]), 1))
                for k, a in enumerate(pts) for b in pts[k + 1:] if a[0] != b[0]), default=float('nan'))
    print('smallest scaled (g, s) distance between distinct certified points: %.2e' % dmin)
    json.dump([{k: (str(v) if isinstance(v, complex) else v) for k, v in o.items()} for o in res],
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                'ref_sample.json' if extra is None else 'ref_sample_listed.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
