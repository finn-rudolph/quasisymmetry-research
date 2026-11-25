"""M92 prior-art check: real points of E_A at the ends of M81's real arcs of E_T(R).

m81_s0_ends.py lists real arcs of E_T(R) (M81's cluster run ARCS, M81_STOPDELL=0, MAXSTEPS 20000) that end by step
failure at small |s| with q = -2 e3_3 - 4hs clearly non-zero: M70's kernel form degenerates there (its pivots carry
powers of s). For each (start index, direction) given, this script re-tracks the arc with M81's own tracker
(swarm/M81/arcs.py: track(), CORE10 rows only at the first step), takes the last accepted point, lifts it to M56's
raw Q-model and polishes it in M65's system 'ET' at fixed h (Model56, M79's referee), and then solves the E_A system
at s = 0 in the free set of s = 0 (ea_newton0.py: z = (y0[28], w[26], h, g), e7_0 held, e8_* = 0) by Newton from that
real start. Printed: the arc's last point, the s = 0 zero (h, g), q, the largest imaginary part, Newton's residual and
scaled condition number, rank information of C, and g (g - 4h) (> 0: D_ell,0). Numerical (float64), not certified.
usage: ea_real.py INDEX:DIR [INDEX:DIR ...]       (DIR = plus | minus)
"""
import sys, os, json
import numpy as np
os.environ.setdefault('M81_ROWEVERY', '100000000')
os.environ.setdefault('M81_STOPDELL', '0')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, HERE)
import arcs
import ea_newton0 as E0
from ref_et56 import Model56

arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
M56 = Model56(evencore=os.path.join(E0.TMP, 'evencore_q.pkl'))
st = {o['index']: o for o in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
for spec in sys.argv[1:]:
    idx, dname = spec.split(':'); idx = int(idx); dirn = 1 if dname == 'plus' else -1
    o = st[idx]
    X = np.array([float(v) for v in o['X']])
    Y0 = np.concatenate([X, [1.0]])
    Y0c, _, _ = arcs.TR.polish(Y0.astype(complex), arcs.plane(11, 1.0))
    Y0 = Y0c.real
    col = []
    out = arcs.track(Y0, dirn, 20000, [float(v) for v in o['x25']], collect=col)
    if not col:
        print('%d %s: no steps' % (idx, dname)); continue
    nstep, Y = col[-1]
    h = Y[11]; Xe = Y[:11]; g, s = Xe[9], Xe[10]
    q_arc = -2 * Xe[2] - 4 * h * s
    y = M56.lift(Xe.astype(complex), complex(h))
    I, _, _ = M56.choose_I(y, h, g, s)
    w = M56.init_w(y, h, g, s, I)
    z56, res56, _, cond56 = M56.newton64(np.concatenate([y, w, [g, s]]).astype(complex), complex(h), I, its=12)
    x = M56.xfull(z56[:28], h, z56[54], z56[55])
    e70 = x[E0.i70]; y0 = x[E0.U0]
    P = E0.ptab(E0.full(y0, e70, h, z56[54]))
    Mst = E0.cbin(E0.O0.tg, E0.O0.ev(P), 28 * 32).reshape(28, 32)
    import scipy.linalg as sl
    C = Mst[:, :30]
    _, _, piv = sl.qr(C / np.maximum(np.abs(C).max(axis=0), 1e-300), pivoting=True)
    I0 = sorted(piv[:26].tolist())
    w0, *_ = np.linalg.lstsq(Mst[:, I0], -(Mst[:, 30] - Mst[:, 31]), rcond=None)
    zs = np.concatenate([y0, w0, [h, z56[54]]]).astype(complex)
    zz, res, last, cond, Mf = E0.newton(zs, e70, I0)
    hh, gg = zz[54], zz[55]
    q = np.sum(E0.q0.ev(E0.ptab(E0.full(zz[:28], e70, hh, gg))))
    Cf = Mf[:, :30]
    sC = np.linalg.svd(Cf / np.maximum(np.abs(Cf).max(axis=0), 1e-300), compute_uv=False)
    im = float(np.max(np.abs(zz.imag)))
    print('%6d %-5s arc: %s after %d steps at (h, g, s) = (%.6f, %.6f, %.2e), q %.4e, ET polish res %.1e | s = 0 Newton: '
          'res %.1e step %.1e cond %.1e  (h, g) = (%.8f, %.8f)  q = %.6e  max|Im| %.1e  |y0| %.2e  C sv26/sv1 %.1e '
          'sv27/sv1 %.1e  g(g-4h) = %+.4f' % (
              idx, dname, out.get('end'), nstep, h, g, s, q_arc, res56, res, last, cond, hh.real, gg.real, q.real, im,
              float(np.max(np.abs(zz[:28]))), sC[25] / sC[0], sC[26] / sC[0], (gg * (gg - 4 * hh)).real), flush=True)
