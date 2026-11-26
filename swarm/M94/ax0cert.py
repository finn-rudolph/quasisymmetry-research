"""M94: a certified real (AX0) stage-9 jet with s != 0 at the g -> 0 end of an E_T(R) half-arc.

System (M56's Q-model of M40's stage-9 model, swarm/M56/runs/qmodel.pkl): the 28 even invariant conditions
F(y; h, g, s) at g = 0, the five free coordinates and e7_1 set to 0 (at g = 0 the coordinate e7_1 enters only the
z-free row x^4 y, sbchain.py), unknowns (y27, s) at a fixed dyadic h = H: a square 28 x 28 polynomial system over Q.
A real zero is a real invariant stage-9 jet over (H, 0, s): an (AX0) jet.
Steps: re-track the half-arc (M81's tracker), lift the last point with |g| > GSTART, Newton in arb at g = 0 (PREC
bits), Krawczyk test on the box m +- |m| 2^-RHO (interval Jacobian on the box, midpoint inverse): PASS proves exactly
one zero in the box.  Then, numerically (midpoints): the jet as Taylor coefficients (M40's X0, level 9 solved), the
residual of ALL equations of qslib's JetSys(9), its second jet, and M63's F1..F5 at the jet.
usage: ax0cert.py INDEX:DIRECTION:STEPS [PREC RHO]
"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import flint
from flint import arb, arb_mat
import arcs
from ref_et56 import Model56
from jetF import QModel, Jet9
from ax0test import newton_ax0

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
GSTART = float(os.environ.get('GSTART', '2e-5'))


def krawczyk(QM, y, s, h, rho):
    """y: 28 arb midpoints (e7_1 = 0), s arb midpoint; box m +- max(|m|, 2^-20) 2^-rho"""
    Un = [QM.names[i] for i in QM.U]
    i71 = Un.index('e7_1')
    keep = [k for k in range(28) if k != i71]
    cols = [QM.U[k] for k in keep] + [QM.is_]
    m = [arb(y[k].mid()) for k in keep] + [arb(s.mid())]
    X = []
    for v in m:
        r = max(abs(float(v)), 2.0 ** -20) * 2.0 ** (-rho)
        X.append(arb(v.mid(), r))
    val = [arb(0)] * len(QM.names)
    val[QM.ih], val[QM.ig] = h, arb(0)
    for c, v in zip(cols, m):
        val[c] = v
    Fm, Jm = QM.ev(val)
    valX = list(val)
    for c, v in zip(cols, X):
        valX[c] = v
    _, JX = QM.ev(valX)
    A = arb_mat(28, 28, [Jm.get((r, c), arb(0)).mid() for r in range(28) for c in cols])
    Y = A.inv(nonstop=True)
    Ym = [[arb(Y[a, b].mid()) for b in range(28)] for a in range(28)]
    JXm = [[JX.get((r, c), arb(0)) for c in cols] for r in range(28)]
    ok = True; marg = 0.0
    for a in range(28):
        acc = arb(m[a].mid())
        for k in range(28):
            acc -= Ym[a][k] * Fm[k]
        for b in range(28):
            e = arb(1 if a == b else 0)
            for k in range(28):
                e -= Ym[a][k] * JXm[k][b]
            acc += e * (X[b] - m[b])
        ok = ok and bool(acc.lower() > X[a].lower()) and bool(acc.upper() < X[a].upper())
        dev = max(abs(float((acc.upper() - m[a]).mid())), abs(float((m[a] - acc.lower()).mid())))
        marg = max(marg, dev / float(X[a].rad()))
    return ok, marg, X, cols


def main():
    arg = sys.argv[1]
    PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    RHO = int(sys.argv[3]) if len(sys.argv) > 3 else 150
    flint.ctx.prec = PREC
    idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    QM = QModel(); J9 = Jet9()
    Un = [QM.names[i] for i in QM.U]
    i71 = Un.index('e7_1'); i83 = Un.index('e8_3')
    st = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
    gs = np.array([abs(Y[9]) for _, Y in col])
    kmin = int(np.argmin(gs))
    k = max([j for j in range(kmin + 1) if gs[j] > GSTART] or [0])
    step, Y = col[k]
    h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
    y = M.lift(Xk, h)
    I, d25, d26 = M.choose_I(y, h, g, s)
    w = M.init_w(y, h, g, s, I)
    z = np.concatenate([y, w, [g, s]])
    z, res, last, cond = M.newton64(z, h, I, its=12)
    print('# ax0cert.py arc %d %s, PREC %d, box 2^-%d' % (idx, dn, PREC, RHO))
    print('# E_T arc point used as the start (float64): step %d, h = %r, g = %.6e, s = %.12f; g * e7_1 = %.4e' %
          (step, h, z[54].real, z[55].real, z[54].real * z[i71].real))
    y0 = z[:28].copy(); y0[i71] = 0; y0[i83] = 0
    y1, s1, r1, its, first = newton_ax0(M, y0, h, z[55], i71)
    print('# float64 Newton at g = 0: residual %.1e' % r1)
    ha = arb(h)                                             # h is a dyadic rational (a float64), used exactly
    ya, sa, vala, alast = QM.polish_ax0(y1.real, ha, s1.real)
    print('# arb Newton at g = 0: last scaled step %.1e' % alast)
    ok, marg, X, cols = krawczyk(QM, ya, sa, ha, RHO)
    sb = X[-1]
    print('KRAWCZYK %s (margin %.2e): exactly one zero of the 28 even conditions at (h, g) = (%r, 0), e7_1 = 0, in the box' %
          ('PASS' if ok else 'FAIL', marg, h))
    print('   s in %s  (s != 0 on the box: %s)' % (sb.str(40), bool(sb.lower() > 0) or bool(sb.upper() < 0)))
    lo = [kk for kk, n in enumerate(Un) if int(n[1]) <= 5]
    print('   distance to the arc point: max |d y_lo| = %.3e, s(AX0) - s(arc) = %+.3e, at |g| = %.3e' %
          (max(abs(float(ya[kk].mid()) - z[kk].real) for kk in lo), float(sa.mid()) - z[55].real, abs(z[54].real)))
    print('   the jet (midpoints, 20 digits): ' + ' '.join('%s=%s' % (n, ya[kk].str(20, radius=False)) for kk, n in enumerate(Un)))
    # the jet in JetSys: all equations, second jet, F1..F5 (numerical, midpoints)
    Xj, r9 = J9.taylor(vala)
    JS = J9.JS
    r = [arb(0)] * JS.m
    for e, c in JS.con:
        r[e] += int(c)
    for e, i, c in JS.lin:
        r[e] += int(c) * Xj[i]
    for e, i1, i2, c in JS.bil:
        if c:
            r[e] += int(c) * Xj[i1] * Xj[i2]
    bylev = {}
    for e in range(JS.m):
        L = int(JS.rowlev[e]); v = abs(float(r[e].mid()))
        bylev[L] = max(bylev.get(L, 0.0), v)
    print('JetSys(9) residuals per level (numerical, %d equations): %s; max |Taylor coefficient| %.2e' %
          (JS.m, ' '.join('%d: %.0e' % (L, bylev[L]) for L in sorted(bylev)), max(abs(float(v.mid())) for v in Xj)))
    chi = lambda *m: float(Xj[JS.ic[tuple(m)]].mid())
    u = lambda c, *m: float(Xj[JS.iu[c][tuple(m)]].mid())
    print('   second jet: chi_xx %.3e chi_xy %.10f chi_xz %.10f chi_yy %.3e; u_x,x %.3e u_x,y %.10f u_y,x %.10f;  expected '
          '(0, h, 1, 0; 0, h - g/2 = h, 2s - h + g/2 = 2s - h) = (%.10f, %.10f)' %
          (2 * chi(2, 0, 0), chi(1, 1, 0), chi(1, 0, 1), 2 * chi(0, 2, 0), u(0, 1, 0, 0), u(0, 0, 1, 0), u(1, 1, 0, 0),
           h, 2 * float(sa.mid()) - h))
    Fa, info = J9.functionals(Xj, ha, arb(0), sa)
    print('M63 functionals at the jet (numerical): F1..F5 = %s' % ' '.join('%+.8e' % float(f.mid()) for f in Fa))
    print('   W(0) = 2 g = 0; q = %.10f, v(y) = (q + 4hs, -q - 4hs) = (%.10f, %.10f)' %
          (float(info['q'].mid()), float(info['q'].mid()) + 4 * h * float(sa.mid()), -float(info['q'].mid()) - 4 * h * float(sa.mid())))

    # g'(x0): W = (grad F x grad G).B along the symmetry line, g = W / (2 k b^6), so g'(x0) = d_x W(0) / 2 when W(0) = 0
    chi_p, u_p = J9.polys(Xj)
    def P(deg_list):            # merge homogeneous parts into one dict, degrees <= 5
        out = {}
        for d in deg_list:
            out.update(d)
        return out
    def trunc(A, n):
        return {m: v for m, v in A.items() if sum(m) <= n}
    def pmul(A, B, n):
        out = {}
        for ma, va in A.items():
            for mb, vb in B.items():
                k = (ma[0] + mb[0], ma[1] + mb[1], ma[2] + mb[2])
                if sum(k) <= n:
                    out[k] = out[k] + va * vb if k in out else va * vb
        return out
    def padd(A, B, sgn=1):
        out = dict(A)
        for m, v in B.items():
            out[m] = out[m] + sgn * v if m in out else sgn * v
        return out
    chi5 = P(chi_p[1:6])
    Bv = [trunc(J9.d(chi5, i), 4) for i in range(3)]
    Fp = {}
    for i in range(3):
        Fp = padd(Fp, pmul(Bv[i], Bv[i], 4))
    dF = [trunc(J9.d(Fp, i), 3) for i in range(3)]
    Gp = {}
    for i in range(3):
        Gp = padd(Gp, pmul(Bv[i], dF[i], 3))
    dG = [trunc(J9.d(Gp, i), 2) for i in range(3)]
    Np = [padd(pmul(dF[(i + 1) % 3], dG[(i + 2) % 3], 2), pmul(dF[(i + 2) % 3], dG[(i + 1) % 3], 2), -1) for i in range(3)]
    Wp = {}
    for i in range(3):
        Wp = padd(Wp, pmul(Np[i], Bv[i], 2))
    W0 = float(Wp.get((0, 0, 0), arb(0)).mid()); W1 = float(Wp.get((1, 0, 0), arb(0)).mid())
    print("W along the symmetry line (from the Taylor jet, numerical): W(0) = %.3e, d_x W(0) = %.10f, so g'(x0) = %.10f "
          "(a simple zero of g iff != 0); N(0) = (%.1e, %.1e, %.1e)" %
          (W0, W1, W1 / 2, float(Np[0].get((0, 0, 0), arb(0)).mid()), float(Np[1].get((0, 0, 0), arb(0)).mid()),
           float(Np[2].get((0, 0, 0), arb(0)).mid())))


if __name__ == '__main__':
    main()
