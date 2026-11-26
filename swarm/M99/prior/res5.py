"""M99 prior-art check (U36): the residue of M63's F5 at the wall g = 0, against the shear chain.

Hypothesis tested (mechanism).  F5 = l5(Phi_6(y)) is affine in the levels >= 6 of the stage-9 jet (degree count as in
M94 Fact 1), F5 = F5_0(y_lo; g) + L5(y_lo; g) . y_hi, and along an end the jet escapes along the chain vector
k(g) = k0 - (30 g / kappa_6) k1 + O(g) with A(g) k(g) = O(g^2) (fact 0d44ccda).  If L5(y_lo; 0) k0 = 0 then
    m5 := lim (1/g) L5(y_lo; g) . k(g)
exists, and
    class 2:  g F5 -> C m5,                C = lim g^2 e7_1   (C proportional to delta by Proposition P);
    class 1:  F5 -> F5(y0) + c' m5,        c' = lim g e7_1,  y0 the (AX0) stage-9 jet at the end.
One formula for both: F5 - m5 . (g e7_1) stays bounded at the wall.

Per arc point (M94's jetF.py tools; arb midpoints at PREC bits; numerical):
  * the point is polished at fixed (h, g, s); F1..F5 from the Taylor jet (M94 jetF.py, Jet9);
  * v = the vector of the 14 coordinates of levels 6-8 with v[e7_1] = 1 that minimises |A v| (A = d F / d y_hi of
    the 28 stage-9 conditions at the point): v = k(g) + O(g^2);
  * L5.v = F5^ext(y + v) - F5^ext(y), F5^ext = the same pipeline off the variety (level 9 by the same least squares;
    affine in y_hi, checked with 2v); likewise L_i.v for i = 1..4;
  * m_i(g) := L_i.v / g, and the data ratio F5 / (g e7_1);
  * L5(y_lo; 0) . k0 with k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3 at the point's y_lo and g := 0 (the would-be 1/g^2 term),
    also at a random perturbation of y_lo (identity test);
  * the split F5 = 2240 h s l5o - Omega [x^3 z^3]: g times each part.
With AX0=1: the (AX0) stage-9 jet next to the last point and F5 there (as in jetF.py), and the class-1 prediction.
usage: res5.py INDEX:DIRECTION:STEPS [PREC]   (GLIST: log10|g| targets)
"""
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94'))
import jetF  # noqa: E402  (sets M81 env, paths)
from jetF import QModel, Jet9, arcs, Model56, TMP  # noqa: E402
import numpy as np  # noqa: E402
import flint  # noqa: E402
from flint import arb, arb_mat  # noqa: E402

ZROWS = [(5, 0, 1), (3, 2, 1), (1, 4, 1), (3, 1, 2), (1, 3, 2), (3, 0, 3), (1, 2, 3), (1, 1, 4), (1, 0, 5)]


def f(a):
    return float(a.mid()) if isinstance(a, arb) else float(a)


def main():
    arg = sys.argv[1]
    PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    flint.ctx.prec = PREC
    idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    QM = QModel(); J9 = Jet9()
    Un = [QM.names[i] for i in QM.U]
    hi = [k for k, n in enumerate(Un) if int(n[1]) >= 6]
    i71, i83, i62, i33 = Un.index('e7_1'), Un.index('e8_3'), Un.index('e6_2'), Un.index('e3_3')
    rest = [k for k in hi if k != i71]
    st = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
    print('# res5.py arc %d %s: re-tracked %d points, end %s; PREC %d bits' % (idx, dn, len(col), out.get('end'), PREC))
    gs = np.array([abs(Y[9]) for _, Y in col])
    kmin = int(np.argmin(gs))
    targets = [float(t) for t in os.environ.get('GLIST', '-2,-2.5,-3,-3.5,-4,-4.5,-5').split(',')]
    done = []
    for e in targets:
        cand = [k for k in range(kmin + 1) if abs(math.log10(gs[k] + 1e-300) - e) < 0.25]
        if not cand:
            continue
        k = min(cand, key=lambda k: abs(math.log10(gs[k] + 1e-300) - e) + (0 if all(gs[j] < gs[k] * 1.5 for j in range(k, kmin + 1)) else 9))
        if k not in done:
            done.append(k)
    print('# columns: g | h s | e7_1, g e7_1, g^2 e7_1 | F5, g F5, F5/(g e7_1) | m1..m5 = L_i.v/g | |A v|/|A| , '
          'affine check, level-9 residual on/off variety | g*2240hs*l5o, g*Omega*[x^3z^3] | L5(g=0).k0 at y_lo, at random y_lo')
    rnd = random.Random(7)
    rec = []
    extra = []
    last = None
    for k in done:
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
        X, r9 = J9.taylor(val)
        Fj, info = J9.functionals(X, ha, ga, sa)
        # A = dF/dy_hi at the point; v with v[e7_1] = 1 minimising |A v|
        F, J = QM.ev(val)
        Acol = lambda kk: [J.get((r, QM.U[kk]), arb(0)) for r in range(28)]
        Ar = arb_mat(28, len(rest), [J.get((r, QM.U[kk]), arb(0)) for r in range(28) for kk in rest])
        a71 = arb_mat(28, 1, Acol(i71))
        At = Ar.transpose()
        wv = (At * Ar).solve(At * (-a71))
        v = {i71: arb(1)}
        for j, kk in enumerate(rest):
            v[kk] = arb(wv[j, 0].mid())
        Afull = [[J.get((r, QM.U[kk]), arb(0)) for kk in hi] for r in range(28)]
        Av = [sum((Afull[r][j] * v[kk] for j, kk in enumerate(hi)), arb(0)) for r in range(28)]
        nAv = math.sqrt(sum(f(a) ** 2 for a in Av))
        nA = math.sqrt(sum(f(a) ** 2 for row in Afull for a in row))
        Fv = []
        for t in (1, 2):
            val2 = list(val)
            for kk, vv in v.items():
                val2[QM.U[kk]] = val[QM.U[kk]] + t * vv
            X2, r92 = J9.taylor(val2)
            F2, _ = J9.functionals(X2, ha, ga, sa)
            Fv.append(([b - a for a, b in zip(Fj, F2)], r92))
        Lv = Fv[0][0]
        aff = max(abs(f(b - 2 * a)) / max(abs(f(a)), 1e-300) for a, b in zip(Fv[0][0], Fv[1][0]))
        m = [f(x) / gf for x in Lv]
        e71 = f(yb[i71])
        F5 = f(Fj[4])
        # L5(g = 0).k0 at the point's y_lo, and at a random y_lo
        kz = []
        for pert in (0, 1):
            v0 = list(val); v0[QM.ig] = arb(0)
            if pert:
                for kk, n in enumerate(Un):
                    if int(n[1]) <= 5:
                        v0[QM.U[kk]] = v0[QM.U[kk]] + arb(rnd.uniform(-0.3, 0.3))
            Xa, _ = J9.taylor(v0)
            Fa, _ = J9.functionals(Xa, ha, arb(0), sa)
            v1 = list(v0)
            c83 = -(6 * v0[QM.U[i33]] + 3 * ha * ha)
            v1[QM.U[i71]] = v0[QM.U[i71]] + 1
            v1[QM.U[i83]] = v0[QM.U[i83]] + c83
            Xb, _ = J9.taylor(v1)
            Fb, _ = J9.functionals(Xb, ha, arb(0), sa)
            # scale: the same functional along e7_1 alone (k0 without its compensation)
            v2 = list(v0); v2[QM.U[i71]] = v0[QM.U[i71]] + 1
            Xc, _ = J9.taylor(v2)
            Fc, _ = J9.functionals(Xc, ha, arb(0), sa)
            kz.append((f(Fb[4] - Fa[4]), f(Fc[4] - Fa[4])))
        # the 15th (AX0) condition delta, canonically.  A(g) = A0 + g A1 + ...; w = A1 k0 lies in the column space of A0
        # (A0 k1 = kappa_6 e_(x^4 z)), so the 15th left vector is fixed at second order: w2 := lim A(g) k(g) / g^2
        # (here A(g) v / g^2 at the point), lambda15 = P w2 / (w2.P w2), P = projector on the left kernel of
        # A0 = A(y_lo; h, 0, s); delta = lambda15 . F(y_lo, y_hi = 0; h, 0, s).  With this normalisation
        # Proposition P reads g^2 e7_1 -> C = -delta (sigma2 := lambda15 . A(g) v / g^2 -> 1), so residue = -m5 delta.
        vz = list(val); vz[QM.ig] = arb(0)
        for kk in hi:
            vz[QM.U[kk]] = arb(0)
        F0z, J0 = QM.ev(vz)
        R0 = arb_mat(28, len(rest), [arb(J0.get((r, QM.U[kk]), arb(0)).mid()) for r in range(28) for kk in rest])
        wv0 = arb_mat(28, 1, [arb((Av[r] / (ga * ga)).mid()) for r in range(28)])
        R0t = R0.transpose()
        Pw = wv0 - R0 * (R0t * R0).solve(R0t * wv0, nonstop=True)
        wPw = sum((wv0[r, 0] * Pw[r, 0] for r in range(28)), arb(0))
        lam = [Pw[r, 0] / wPw for r in range(28)]
        delta = f(sum((lam[r] * F0z[r] for r in range(28)), arb(0)))
        sig2 = f(sum((lam[r] * Av[r] for r in range(28)), arb(0))) / gf ** 2
        e = {n: f(yb[kk]) for kk, n in enumerate(Un)}
        kap6 = -120 * (3 * e['e3_0'] - e['e3_2'] + 2 * (h - sf) * e['e3_3'] + h * h * (h - sf))
        Lq = -2 * e['e3_3'] + h * gf - h * h
        # per-row first-order change along v on the nine z-type rows of Phi_6
        val1 = list(val)
        for kk, vv in v.items():
            val1[QM.U[kk]] = val[QM.U[kk]] + vv
        phiA, _, _ = J9.phi6(X)
        phiB, _, _ = J9.phi6(J9.taylor(val1)[0])
        Rrow = [f(phiB.get(mm, arb(0)) - phiA.get(mm, arb(0))) / gf for mm in ZROWS]
        extra.append((gf, delta, sig2, kap6, Lq, Rrow, f(info['Om']), f(info['q']) + 4 * h * sf, 2240 * h * sf))
        p1 = f(2240 * ha * sa * info['l5o']) * gf
        p2 = f(info['Om'] * info['phi'].get((3, 0, 3), arb(0))) * gf
        rec.append((gf, e71, F5, m, f(yb[i62])))
        last = (yb, val, h, gf, sf, Fj, m, e71)
        print('   g %+.3e | %.6f %+.6f | %+.4e %+.5e %+.5e | %+.6e %+.5e %+.5e | %s | %.1e %.0e %.0e %.0e | %+.4e %+.4e | %+.1e (/%.1e) %+.1e (/%.1e)' % (
            gf, h, sf, e71, gf * e71, gf * gf * e71, F5, gf * F5, F5 / (gf * e71),
            ' '.join('%+.4e' % x for x in m), nAv / nA, aff, r9, Fv[0][1], p1, p2,
            kz[0][0], abs(kz[0][1]), kz[1][0], abs(kz[1][1])), flush=True)
    if len(rec) >= 2:
        print('# class-2 reading: g F5 / (g^2 e7_1) against m5(g) at the smallest |g|: %+.5e vs %+.5e' % (
            rec[-1][2] / (rec[-1][0] * rec[-1][1]), rec[-1][3][4]))
        print('# F5 - m5(g) g e7_1 along the arc: ' + ' '.join('%+.4e' % (F5 - mm[4] * g * e) for g, e, F5, mm, _ in rec))
    print('# canonical 15th condition and constants: g | delta | sigma2 | -delta/sigma2 vs g^2 e7_1 | rho = -m5/sigma2 | '
          'rho delta vs g F5 | kappa_6 | Lq | Omega | q + 4hs')
    for (g, e71, F5, mm, _), (g2, delta, sig2, kap6, Lq, Rrow, Om, q4, _hs) in zip(rec, extra):
        print('#   g %+.3e | %+.6e | %+.6e | %+.6e vs %+.6e | %+.6e | %+.6e vs %+.6e | %+.6e | %+.6e | %+.6e | %+.6e' % (
            g, delta, sig2, -delta / sig2, g * g * e71, -mm[4] / sig2, -mm[4] / sig2 * delta, g * F5, kap6, Lq, Om, q4))
    if extra:
        print('# first-order change along v per z-type row of Phi_6, (1/g) d_v [row] (rows %s), and 2240 h s times the row 321:' % ' '.join('%d%d%d' % r for r in ZROWS))
        for (g, e71, F5, mm, _), ex in zip(rec, extra):
            print('#   g %+.3e: ' % g + ' '.join('%+.5e' % x for x in ex[5]) + ' | m5 %+.6e, 2240 h s R321 %+.6e' % (mm[4], ex[8] * ex[5][1]))
    if os.environ.get('AX0') and last is not None:
        yb, val, h, gf, sf, Fj, m, e71 = last
        ha = arb(h)
        ya, sa0, vala, alast = QM.polish_ax0([f(v) for v in yb], ha, sf)
        print('# (AX0) Newton from the last point (g %+.3e): last step %.1e, s0 - s = %+.3e' % (gf, alast, f(sa0) - sf))
        if alast < 1e-20:
            Xa, r9a = J9.taylor(vala)
            Fa, _ = J9.functionals(Xa, ha, arb(0), sa0)
            F5a = f(Fa[4])
            print('# F1..F5 at the (AX0) jet: %s' % ' '.join('%+.6e' % f(x) for x in Fa))
            for g, e, F5, mm, _ in rec:
                print('#   g %+.3e: F5_arc - F5(y0) = %+.5e ; (g e7_1) m5(g) = %+.5e ; ratio %.5f ; F_i - F_i(y0), i<=4: %s' % (
                    g, F5 - F5a, g * e * mm[4], (F5 - F5a) / (g * e * mm[4]), ''))


if __name__ == '__main__':
    main()
