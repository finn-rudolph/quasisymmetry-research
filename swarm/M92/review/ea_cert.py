"""M92 review (referee of the prior-art check): rerun of the real E_A point and its Krawczyk certificate at s = 0.

Mode `track`: the steps of swarm/M92/prior/ea_real.py for one arc (M81's start INDEX, DIR), unchanged code path
(M81's arcs.track, M79's referee's Model56 polish in 'ET', ea_newton0.newton at s = 0); prints ea_real.py's line and
stores the float64 zero (z = (y0[28], w[26], h, g), e7_0, I) in ea_real_point.json.
Mode `cert`: E_A's square system at s = 0 in python-flint balls, written here (class AcbS0; the term lists are M56's
Q-model as ea_newton0.py loads them: e8_* = 0, e7_0 held at the stored float64 value, an exact rational): a
directional check of the ball Jacobian against central differences (K24), Newton at 256 and PREC bits, complex
Krawczyk on a box of relative radius 2^-RHO around a real midpoint (conjugation-symmetric box: the unique zero in it
is real), and on the box: g, q excluded from 0, the sign of g (g - 4h), a 26 x 26 minor of C excluded from 0
(rank C >= 26; rank C <= 26 is bcdabf6c).
usage: ea_cert.py track INDEX:DIR  |  ea_cert.py cert [PREC RHO]
"""
import sys, os, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M92', 'prior'))
import ea_newton0 as E0                       # also puts swarm/M79/review and swarm/M79 on sys.path
from ref_et56 import Model56, Acb56
PT = os.path.join(HERE, 'ea_real_point.json')


def track(spec):
    os.environ.setdefault('M81_ROWEVERY', '100000000')
    os.environ.setdefault('M81_STOPDELL', '0')
    sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
    import arcs
    import scipy.linalg as sl
    t0 = time.time()
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M56 = Model56(evencore=os.path.join(E0.TMP, 'evencore_q.pkl'))
    st = {o['index']: o for o in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    idx, dname = spec.split(':'); idx = int(idx); dirn = 1 if dname == 'plus' else -1
    o = st[idx]
    X = np.array([float(v) for v in o['X']])
    Y0c, _, _ = arcs.TR.polish(np.concatenate([X, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    out = arcs.track(Y0c.real, dirn, 20000, [float(v) for v in o['x25']], collect=col)
    nstep, Y = col[-1]
    h = Y[11]; Xe = Y[:11]; g, s = Xe[9], Xe[10]
    q_arc = -2 * Xe[2] - 4 * h * s
    y = M56.lift(Xe.astype(complex), complex(h))
    I, _, _ = M56.choose_I(y, h, g, s)
    w = M56.init_w(y, h, g, s, I)
    z56, res56, _, _ = M56.newton64(np.concatenate([y, w, [g, s]]).astype(complex), complex(h), I, its=12)
    x = M56.xfull(z56[:28], h, z56[54], z56[55])
    e70 = x[E0.i70]; y0 = x[E0.U0]
    Mst = E0.cbin(E0.O0.tg, E0.O0.ev(E0.ptab(E0.full(y0, e70, h, z56[54]))), 28 * 32).reshape(28, 32)
    C = Mst[:, :30]
    _, _, piv = sl.qr(C / np.maximum(np.abs(C).max(axis=0), 1e-300), pivoting=True)
    I0 = sorted(piv[:26].tolist())
    w0, *_ = np.linalg.lstsq(Mst[:, I0], -(Mst[:, 30] - Mst[:, 31]), rcond=None)
    zs = np.concatenate([y0, w0, [h, z56[54]]]).astype(complex)
    zz, res, last, cond, Mf = E0.newton(zs, e70, I0)
    hh, gg = zz[54], zz[55]
    q = np.sum(E0.q0.ev(E0.ptab(E0.full(zz[:28], e70, hh, gg))))
    sC = np.linalg.svd(Mf[:, :30] / np.maximum(np.abs(Mf[:, :30]).max(axis=0), 1e-300), compute_uv=False)
    print('%6d %-5s arc: %s after %d steps at (h, g, s) = (%.6f, %.6f, %.2e), q %.4e, ET polish res %.1e | s = 0 Newton: '
          'res %.1e step %.1e cond %.1e  (h, g) = (%.8f, %.8f)  q = %.6e  max|Im| %.1e  |y0| %.2e  C sv26/sv1 %.1e '
          'sv27/sv1 %.1e  g(g-4h) = %+.4f  [%.0f s]' % (
              idx, dname, out.get('end'), nstep, h, g, s, q_arc, res56, res, last, cond, hh.real, gg.real, q.real,
              float(np.max(np.abs(zz.imag))), float(np.max(np.abs(zz[:28]))), sC[25] / sC[0], sC[26] / sC[0],
              (gg * (gg - 4 * hh)).real, time.time() - t0), flush=True)
    json.dump({'spec': spec, 'e70': float(np.real(e70)), 'e70_imag': float(np.imag(e70)), 'I': I0,
               'z': [float(v) for v in zz.real], 'z_imag_max': float(np.max(np.abs(zz.imag))),
               'res': res, 'cond': cond}, open(PT, 'w'), indent=0)


class _S0:
    F, O, q, nv = E0.F0, E0.O0, E0.q0, E0.nv


class AcbS0(Acb56):
    """E_A's square system at s = 0 in balls: z = (y0[28] on E0.U0, w[26], h, g), e7_0 = e70, e8_* = 0, s = 0;
    R = (F(y0; h, g, 0), M[:, I + (30, 31)] (w; 1, -1)), J = dR/dz."""
    def __init__(self):
        Acb56.__init__(self, _S0)

    def powers(self, z, e70):
        from flint import acb
        x = [acb(0)] * E0.nv
        for k, i in enumerate(E0.U0):
            x[i] = z[k]
        x[E0.i70] = e70; x[E0.ih] = z[54]; x[E0.ig] = z[55]; x[E0.is_] = acb(0)
        pw = []
        for i in range(E0.nv):
            t = [acb(1)]
            for _ in range(E0.MAXE - 1):
                t.append(t[-1] * x[i])
            pw.append(t)
        return pw

    def qval(self, z, e70):
        self._prep()
        v, _ = self._ev(self.qt, self.powers(z, e70), 1, False)
        return v[0]

    def system(self, z, e70, I):
        from flint import acb
        self._prep()
        pw = self.powers(z, e70)
        Fv, dF = self._ev(self.Ft, pw, 28, True)
        n32 = [acb(0)] * 32
        for k, c in enumerate(I):
            n32[c] = z[28 + k]
        n32[30] = acb(1); n32[31] = acb(-1)
        Mv, G = self._ev(self.Ot, pw, 28 * 32, True, weight=lambda t: n32[t % 32])
        z0 = acb(0)
        Mm = [[Mv.get(32 * r + c, z0) for c in range(32)] for r in range(28)]
        Gm = {}
        for (t, v), d in G.items():
            key = (t // 32, v)
            Gm[key] = Gm[key] + d if key in Gm else d
        R = [Fv.get(r, z0) for r in range(28)]
        R += [sum((Mm[r][c] * n32[c] for c in list(I) + [30, 31]), z0) for r in range(28)]
        ih, ig = E0.ih, E0.ig
        J = [[dF.get((r, i), z0) for i in E0.U0] + [z0] * 26 + [dF.get((r, ih), z0), dF.get((r, ig), z0)]
             for r in range(28)]
        J += [[Gm.get((r, i), z0) for i in E0.U0] + [Mm[r][c] for c in I] + [Gm.get((r, ih), z0), Gm.get((r, ig), z0)]
              for r in range(28)]
        return R, J, Mm


def cert(PREC, RHO):
    import flint, math
    import scipy.linalg as sl
    from flint import acb, arb, acb_mat, fmpq
    t0 = time.time()
    d = json.load(open(PT))
    print('# ea_cert cert: %s; point %s (float64 res %.1e, cond %.1e, max|Im| %.1e); PREC %d RHO %d' % (
        time.strftime('%Y-%m-%d %H:%M'), d['spec'], d['res'], d['cond'], d['z_imag_max'], PREC, RHO), flush=True)
    assert d['e70_imag'] == 0.0
    e70 = acb(d['e70'])                       # exact binary rational: the free coordinate e7_0 at s = 0
    I = d['I']
    A = AcbS0()
    # K24: the ball Jacobian against central differences, two random real directions
    flint.ctx.prec = 256
    z = [acb(v) for v in d['z']]
    rng = np.random.default_rng(92)
    _, J, _ = A.system(z, e70, I)
    for k in range(2):
        dv = [acb(float(rng.normal()) * max(abs(v), 1.0)) for v in d['z']]
        tt = arb(2) ** -50
        Rp, _, _ = A.system([a + tt * b for a, b in zip(z, dv)], e70, I)
        Rm, _, _ = A.system([a - tt * b for a, b in zip(z, dv)], e70, I)
        err = 0.0; scale = 0.0
        for r in range(56):
            fd = (Rp[r] - Rm[r]) / (2 * tt)
            jd = sum((J[r][c] * dv[c] for c in range(56)), acb(0))
            err = max(err, float(abs(fd - jd).mid())); scale = max(scale, float(abs(jd).mid()))
        print('  K24 direction %d: max |FD - J d| %.1e, max |J d| %.1e' % (k, err, scale), flush=True)
    zz, st1 = A.newton(z, e70, I, prec=256, its=12, tol_bits=200)
    zz, st2 = A.newton(zz, e70, I, prec=PREC, its=4, tol_bits=PREC - 40)
    zz = [acb(x.real.mid()) for x in zz]      # real midpoint
    print('  Newton: last relative step %.1e (256 bits), %.1e (%d bits); distance to float64 %.1e' % (
        st1, st2, PREC, max(abs(float(x.real.mid()) - v) / max(abs(v), 1.0) for x, v in zip(zz, d['z']))), flush=True)
    ok, marg, Xb, MX = A.krawczyk(zz, e70, I, rho_bits=RHO, prec=PREC)
    print('  Krawczyk (box relative radius 2^-%d, real midpoint, conjugation-symmetric): %s, max margin %.1e' % (
        RHO, ok, marg), flush=True)
    hb, gb = Xb[54], Xb[55]
    qb = A.qval(Xb, e70)
    D0 = gb * (gb - 4 * hb)
    print('  on the box: h in %s' % hb.real.str(25))
    print('              g in %s; excludes 0: %s' % (gb.real.str(25), not gb.contains(0)))
    print('              q in %s; excludes 0: %s' % (qb.real.str(25), not qb.contains(0)))
    print('              g (g - 4h): real part in %s; > 0: %s' % (D0.real.str(15), bool(D0.real > 0)))
    print('              |y0| max %.3e; e7_0 = %s (held)' % (max(abs(float(x.real.mid())) for x in zz[:28]), d['e70']))

    def l2(x):
        a = arb(abs(x).upper())
        v = float(a.log() / arb(2).log()) if not (a == 0) else float('nan')
        return math.floor(v) if v == v else -10000
    ce = [max(l2(MX[r][c]) for r in range(28)) for c in I]
    Cs = np.array([[complex((MX[r][c] * arb(2) ** (-e - 1)).mid()) for c, e in zip(I, ce)] for r in range(28)])
    _, _, piv = sl.qr(Cs.T, pivoting=True)
    Jr = sorted(piv[:26].tolist())
    Dm = acb_mat([[MX[r][c] for c in I] for r in Jr]).det()
    print('  rank C >= 26: det C_{J,I} on the box excludes 0: %s (I = %s, J = %s)' % (not Dm.contains(0), I, Jr))
    allok = bool(ok and not gb.contains(0) and not qb.contains(0) and D0.real > 0 and not Dm.contains(0))
    print('PASS' if allok else 'FAIL', '(%.0f s)' % (time.time() - t0), flush=True)
    sys.exit(0 if allok else 3)


if __name__ == '__main__':
    if sys.argv[1] == 'track':
        track(sys.argv[2])
    else:
        cert(int(sys.argv[2]) if len(sys.argv) > 2 else 512, int(sys.argv[3]) if len(sys.argv) > 3 else 120)
