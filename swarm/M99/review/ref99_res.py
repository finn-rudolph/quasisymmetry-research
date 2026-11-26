# Last updated 2026-11-26 11:38 by the referee of M98 and M99 (Claude Opus 5.5)
"""Referee of M99 (prior-art check, U36): an own route to the residue of M63's F5 at the wall g = 0.

What is the same as M99's res5.py: the arc points (M81's tracker, M79's lift, M94's QModel polish at fixed (h, g, s))
and the functionals (M94's jetF.Jet9: Taylor jet, level 9 by least squares, Phi_6, F1..F5 by M63 Sec. 5).
What is different:
  * the chain vector is the EXACT k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 of the shear-chain facts (68342c39,
    0d44ccda; k0, k1, kappa_6 and c83 as in swarm/M94/review/ref_kg.py, which proves kappa_6 A(g) k(g) = O(g^2)),
    not a least-squares kernel vector; |A k(g)| / g^2 is printed as a check that it is the right vector here;
  * the constant C = lim g^2 e7_1 is read off the arc (no 15th condition, no lambda15): the formula is tested in the
    form Res F5 = 2240 h s rho C, which is M99's -2240 h s rho delta by Proposition P with M99's normalisation;
  * the residue R0 = lim g F5, C, rho and h s are each EXTRAPOLATED to g = 0 (polynomial fit in g through the
    smallest-|g| points), instead of compared at the smallest |g|.
Per point it prints g, g F5, g^2 e7_1, m5 = (F5(y + k) - F5(y)) / g, 2240 h s rho with rho = (1/g) d_k [x^3 y^2 z],
the other eight z-type rows (1/g) d_k [row], the affine check (2k against k), |A k| / (|A| g^2), and at the last
point L5(g = 0) . k0 / |d F5 / d e7_1| (the would-be double pole).
Class 1 (option C1=1): F5 - 2240 h s rho (g e7_1) along the arc and its extrapolation (the prediction: the value
F5(y0) at the (AX0) jet y0, printed by M99's res5 logs).
Numerical (arb midpoints at PREC bits, not intervals).
usage: swarm/sw run M99 swarm/M99/review/ref99_res.py INDEX:DIRECTION:STEPS [PREC]   (GLIST: log10|g| targets)"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94'))
import jetF  # noqa: E402
from jetF import QModel, Jet9, arcs, Model56, TMP  # noqa: E402
import numpy as np  # noqa: E402
import flint  # noqa: E402
from flint import arb  # noqa: E402

ZROWS = [(5, 0, 1), (3, 2, 1), (1, 4, 1), (3, 1, 2), (1, 3, 2), (3, 0, 3), (1, 2, 3), (1, 1, 4), (1, 0, 5)]


def f(a):
    return float(a.mid()) if isinstance(a, arb) else float(a)


def extrap(gs, ys, deg=2, npts=4):
    """value at g = 0 of the least-squares polynomial of degree deg through the npts smallest-|g| points, and the
    spread of the estimates of degrees deg - 1, deg (a crude error)"""
    o = np.argsort(np.abs(gs))[:npts]
    x, y = np.array(gs)[o], np.array(ys)[o]
    est = []
    for dd in (deg - 1, deg):
        c = np.polyfit(x, y, dd)
        est.append(c[-1])
    return est[-1], abs(est[-1] - est[0])


def main():
    arg = sys.argv[1]
    PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    flint.ctx.prec = PREC
    idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    QM = QModel(); J9 = Jet9()
    ix = {n: i for i, n in enumerate(QM.names)}
    Un = [QM.names[i] for i in QM.U]
    st = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
    print('# ref99_res.py arc %d %s: re-tracked %d points, end %s; PREC %d bits' % (idx, dn, len(col), out.get('end'), PREC))
    gs = np.array([abs(Y[9]) for _, Y in col])
    kmin = int(np.argmin(gs))
    targets = [float(t) for t in os.environ.get('GLIST', '-3,-3.5,-4,-4.25,-4.5,-4.75,-5').split(',')]
    done = []
    for e in targets:
        cand = [k for k in range(kmin + 1) if abs(math.log10(gs[k] + 1e-300) - e) < 0.2]
        if not cand:
            continue
        k = min(cand, key=lambda k: abs(math.log10(gs[k] + 1e-300) - e))
        if k not in done:
            done.append(k)
    print('# g | h s | g F5 | g^2 e7_1 | g e7_1 | m5 | 2240 h s rho | m1..m4 | (1/g) d_k row, rows 501 312 132 303 123 141 '
          '114 105 | affine | |A k|/(|A| g^2) | F5 - 2240 h s rho g e7_1')
    rec = []
    for k in sorted(done):
        step, Y = col[k]
        h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
        try:
            y = M.lift(Xk, h)
            I, d25, d26 = M.choose_I(y, h, g, s)
            w = M.init_w(y, h, g, s, I)
            z = np.concatenate([y, w, [g, s]])
            z, res, lastn, cond = M.newton64(z, h, I, its=12)
        except Exception as ex:
            print('   step %d: lift failed (%s)' % (step, ex)); continue
        gf, sf = float(z[54].real), float(z[55].real)
        ha, ga, sa = arb(h), arb(gf), arb(sf)
        yb, val, pstep = QM.polish(z[:28].real, ha, ga, sa)
        e = {n: val[ix[n]] for n in ('e3_0', 'e3_2', 'e3_3', 'e4_4', 'e7_1')}
        Lc = 2 * e['e3_3'] + ha * ha
        kap = -120 * (3 * e['e3_0'] - e['e3_2'] + 2 * (ha - sa) * e['e3_3'] + ha * ha * (ha - sa))
        c83 = (72 * e['e3_0'] * ha - 72 * e['e3_0'] * sa + 12 * e['e3_2'] * ha + 24 * e['e3_3'] ** 2
               + 48 * e['e3_3'] * ha ** 2 - 12 * e['e4_4'] + 18 * ha ** 4 - 5 * ha ** 2) / 2
        tt = 30 * ga / kap
        kv = {'e7_1': arb(1), 'e8_3': -(6 * e['e3_3'] + 3 * ha * ha) - tt * c83 + 3 * ha * ga,
              'e6_2': -tt, 'e7_2': tt * arb(5) / 2 * Lc, 'e8_4': -tt * arb(5) / 2 * Lc * Lc}
        F, J = QM.ev(val)
        Ak = [sum((J.get((r, ix[n]), arb(0)) * c for n, c in kv.items()), arb(0)) for r in range(28)]
        hi = [i for i, n in zip(QM.U, Un) if int(n[1]) >= 6]
        nA = math.sqrt(sum(f(J.get((r, i), arb(0))) ** 2 for r in range(28) for i in hi))
        nAk = math.sqrt(sum(f(a) ** 2 for a in Ak)) / nA / gf ** 2
        X, r9 = J9.taylor(val)
        Fj, info = J9.functionals(X, ha, ga, sa)
        phi0 = info['phi']
        FF, PH = [], []
        for t in (1, 2):
            v2 = list(val)
            for n, c in kv.items():
                v2[ix[n]] = val[ix[n]] + t * c
            X2, _ = J9.taylor(v2)
            F2, inf2 = J9.functionals(X2, ha, ga, sa)
            FF.append(F2); PH.append(inf2['phi'])
        m = [f(b - a) / gf for a, b in zip(Fj, FF[0])]
        aff = max(abs(f((c - a) - 2 * (b - a))) / max(abs(f(b - a)), 1e-300) for a, b, c in zip(Fj, FF[0], FF[1]))
        drow = {r: f(PH[0].get(r, arb(0)) - phi0.get(r, arb(0))) / gf for r in ZROWS}
        hs = 2240 * h * sf
        e71 = f(e['e7_1'])
        F5 = f(Fj[4])
        rec.append(dict(g=gf, h=h, s=sf, R=gf * F5, C=gf * gf * e71, ge=gf * e71, m5=m[4], H=hs * drow[(3, 2, 1)],
                        F5=F5, m=m, drow=drow, yb=yb, F14=[f(x) for x in Fj[:4]]))
        last = (val, ha, sa)
        print('   g %+.3e | %.6f %+.6f | %+.6e | %+.6e | %+.5e | %+.6e | %+.6e | %s | %s | %.0e | %.2e | %+.5e' % (
            gf, h, sf, gf * F5, gf * gf * e71, gf * e71, m[4], hs * drow[(3, 2, 1)],
            ' '.join('%+.2e' % x for x in m[:4]),
            ' '.join('%+.2e' % drow[r] for r in ZROWS if r != (3, 2, 1)), aff, nAk,
            F5 - hs * drow[(3, 2, 1)] * gf * e71), flush=True)
    if len(rec) < 3:
        print('# fewer than 3 points: no extrapolation'); sys.exit(3)
    G = [r['g'] for r in rec]
    R0, eR = extrap(G, [r['R'] for r in rec])
    C0, eC = extrap(G, [r['C'] for r in rec])
    H0, eH = extrap(G, [r['H'] for r in rec])
    M0, eM = extrap(G, [r['m5'] for r in rec])
    print('# extrapolated to g = 0 (value, spread of degree 1 vs 2 fits through the 4 smallest |g|):')
    print('#   R0 = lim g F5 = %+.6e (%.1e) ; C = lim g^2 e7_1 = %+.6e (%.1e)' % (R0, eR, C0, eC))
    print('#   2240 h s rho -> %+.6e (%.1e) ; m5 -> %+.6e (%.1e) ; m5 / (2240 h s rho) - 1 = %+.1e' % (
        H0, eH, M0, eM, M0 / H0 - 1))
    print('#   2240 h s rho C = %+.6e ; R0 / (2240 h s rho C) - 1 = %+.2e' % (H0 * C0, R0 / (H0 * C0) - 1))
    # the other z-type rows: slope of (1/g) d_k row in g (O(g) means the ratio to g stays bounded)
    for r in ZROWS:
        if r == (3, 2, 1):
            continue
        v = [x['drow'][r] for x in rec]
        print('#   row %d%d%d: (1/g) d_k row at the two smallest |g|: %+.3e, %+.3e (g %+.1e, %+.1e)' % (
            r + (v[-2], v[-1], G[-2], G[-1])))
    for i in range(4):
        v = [x['m'][i] for x in rec]
        print('#   m%d at the two smallest |g|: %+.3e, %+.3e' % (i + 1, v[-2], v[-1]))
    # the would-be double pole: L5(y_lo; 0) . k0 at the last point
    val, ha, sa = last
    v0 = list(val); v0[QM.ig] = arb(0)
    Xa, _ = J9.taylor(v0); Fa, _ = J9.functionals(Xa, ha, arb(0), sa)
    v1 = list(v0)
    v1[ix['e7_1']] += 1
    v1[ix['e8_3']] += -(6 * v0[ix['e3_3']] + 3 * ha * ha)
    Xb, _ = J9.taylor(v1); Fb, _ = J9.functionals(Xb, ha, arb(0), sa)
    v2 = list(v0); v2[ix['e7_1']] += 1
    Xc, _ = J9.taylor(v2); Fc, _ = J9.functionals(Xc, ha, arb(0), sa)
    print('# L5(y_lo; 0) . k0 = %+.1e against d F5 / d e7_1 = %+.1e at g = 0 (last point)' % (
        f(Fb[4] - Fa[4]), f(Fc[4] - Fa[4])))
    if os.environ.get('C1'):
        Y0v, e0 = extrap(G, [r['F5'] - r['H'] * r['ge'] for r in rec])
        print('# class 1: F5 - 2240 h s rho (g e7_1) -> %+.6e (%.1e); c\' = lim g e7_1 -> %+.6e' % (
            Y0v, e0, extrap(G, [r['ge'] for r in rec])[0]))
        # the (AX0) stage-9 jet y0(h) at each of the last three points' h (Newton at g = 0, e7_1 = 0, s free), F5 there,
        # and its extrapolation to the end (h drifts along the arc, so the jet at the last point's h is not the end's)
        A0 = []
        for r in rec[-3:]:
            ya, sa0, vala, alast = QM.polish_ax0([f(v) for v in r['yb']], arb(r['h']), r['s'])
            if alast is None or alast > 1e-20:
                print('#   (AX0) Newton at g %+.3e: no convergence (last step %s)' % (r['g'], alast)); continue
            Xa, _ = J9.taylor(vala)
            Fa, _ = J9.functionals(Xa, arb(r['h']), arb(0), sa0)
            A0.append((r['g'], f(Fa[4]), [f(x) for x in Fa[:4]]))
            print('#   (AX0) jet at h = %.6f (g %+.3e): s0 = %+.8f, F5(y0) = %+.6e, F1..F4 = %s' % (
                r['h'], r['g'], f(sa0), f(Fa[4]), ' '.join('%+.4e' % f(x) for x in Fa[:4])))
        if len(A0) >= 2:
            c = np.polyfit([a[0] for a in A0], [a[1] for a in A0], 1)
            print('# class 1: F5(y0) extrapolated to the end: %+.6e ; bounded part / F5(y0) - 1 = %+.1e' % (
                c[-1], Y0v / c[-1] - 1))
            for i in range(4):
                ci = np.polyfit([a[0] for a in A0], [a[2][i] for a in A0], 1)
                ea, sp_ = extrap(G, [r['F14'][i] for r in rec])
                print('#   F%d: on the arc at the smallest |g| %+.5e, extrapolated %+.5e (%.1e); at the (AX0) jet of '
                      'the last point %+.5e, extrapolated to the end %+.5e' % (
                          i + 1, rec[-1]['F14'][i], ea, sp_, A0[-1][2][i], ci[-1]))


if __name__ == '__main__':
    main()
