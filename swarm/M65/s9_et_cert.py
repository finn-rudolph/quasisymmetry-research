"""M65 s9: certificate of a real point of E_T (v in Pi) on M56's Q-model, from an approximate zero of the system
'ET' of m65_et.py stored by s7_et_arc.py / s6_et_newton.py (JSON field ET.z or z).

1. Newton polish at PREC bits (quadratic convergence is printed: it is the test of the Jacobian);
2. Krawczyk (ball arithmetic, box of relative radius 2^-RHO): exactly one zero of 'ET' in the box;
3. independent of the system 'ET': at the polished point, the 2 x 2 Schur complement S of [C_I | c_P | c_u] on M56's
   rows (J, J^c) and the vector S v(y) (must be 0 to working precision), det S, rank data, and the values that enter:
   q, v, (h, g, s), g*v, max |y|;
4. the same zero re-derived with the columns (dP, du11) only: sigma = det[v, k] with k = (S01, -S00).
usage: s9_et_cert.py JSON [PREC RHO]
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, arb, arb_mat
import m65_et as E

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    path = sys.argv[1]
    PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 3600
    RHO = int(sys.argv[3]) if len(sys.argv) > 3 else 500
    d = json.load(open(path))
    d = d.get('ET', d)
    tag = os.path.basename(path)[:-5]
    log = open(os.path.join(HERE, 'runs', 'etcert_%s.txt' % tag), 'w')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()
    t0 = time.time()
    Mo = E.Model()
    h = E.F2q(Fraction(d['h']))
    harb = arb(h)
    z = [E.F2q(Fraction(x)) for x in d['z']]
    out('# s9_et_cert %s; PREC %d, RHO %d; %s' % (path, PREC, RHO, time.strftime('%Y-%m-%d %H:%M')))
    fun = lambda zz: Mo.sys_ET(zz, harb)
    z, conv, its, err = E.newton(fun, z, prec=400, tol=1e-80, maxit=12, verbose=True)
    out('Newton at 400 bits: converged %s in %d its (last |dz| %.2e)' % (conv, its, err))
    z, conv2, its2, err2 = E.newton(fun, z, prec=PREC, tol=1e-300, maxit=8, verbose=True)
    out('Newton at %d bits: converged %s in %d its (last |dz| %.2e)' % (PREC, conv2, its2, err2))
    ok, marg = E.krawczyk(fun, z, rho_bits=RHO, prec=PREC)
    flint.ctx.prec = PREC
    R, J, info = fun([arb(x) for x in z])
    g, s = z[54], z[55]
    gf, sf = E.qfl(g), E.qfl(s)
    gv = g * (g - 4 * h + 4 * s)
    out('Krawczyk on the box of relative radius 2^-%d: %s (max margin %.3e; all margins < 1 required)' % (RHO, 'PASS' if ok else 'FAIL', max(marg)))
    out('zero: (h, g, s) = (%s, %s, %s)' % (d['h'], arb(g).str(40, radius=False), arb(s).str(40, radius=False)))
    out('g*v = %s  => %s;  g*s = %s' % (arb(gv).str(15, radius=False), 'D_ell (elliptic)' if gv > 0 else 'hyperbolic', arb(g * s).str(10, radius=False)))
    out('q = %s;  v = (%s, %s);  max |y| = %.4e, min |y| = %.4e' % (info['q'].str(20, radius=False), info['v'][0].str(20, radius=False),
        info['v'][1].str(20, radius=False), max(abs(E.qfl(x)) for x in z[:28]), min(abs(E.qfl(x)) for x in z[:28])))
    def l10(a):
        m, e = a.mid().man_exp()
        m = int(m)
        import math
        return float('-inf') if m == 0 else math.log10(abs(m)) + int(e) * math.log10(2)
    out('log10 max |F| = %.0f (even conditions); log10 max |M_I (w; v)| = %.0f; r = 2 u1_200 = %s'
        % (max(l10(f) for f in R[:28]), max(l10(f) for f in R[28:]),
           arb(Mo.QM.rpoly(*Mo.QM.vals(z[:28], [h, g, s]))).str(20, radius=False)))
    # 3. independent of 'ET': Schur complement on M56's rows
    e = Mo.evaluate([arb(x) for x in z[:28]], harb, arb(g), arb(s))
    M = e['M']
    QM = Mo.QM
    CJI = arb_mat([[M[r][c] for c in range(26)] for r in QM.J])
    X = CJI.solve(arb_mat([[M[r][c] for c in (26, 27)] for r in QM.J]), nonstop=True)
    S = [[M[r][26 + j] - sum((M[r][k] * X[k, j] for k in range(26)), arb(0)) for j in range(2)] for r in QM.Jc]
    v = info['v']
    Sv = [S[i][0] * v[0] + S[i][1] * v[1] for i in range(2)]
    nS = max(abs(S[i][j]) for i in range(2) for j in range(2))
    nv = (v[0] ** 2 + v[1] ** 2).sqrt()
    detS = S[0][0] * S[1][1] - S[0][1] * S[1][0]
    out('Schur complement S (rows J^c of M56): [[%s, %s], [%s, %s]]' % tuple(S[i][j].str(8, radius=False) for i in range(2) for j in range(2)))
    out('log10 of |S v| / (|S| |v|): (%.0f, %.0f);  log10 |det S| / |S|^2: %.0f;  log10 |det C_JI| = %.1f (non-zero: %s)'
        % (l10(Sv[0] / (nS * nv)), l10(Sv[1] / (nS * nv)), l10(detS / nS ** 2), l10(CJI.det()), not CJI.det().contains(0)))
    k1 = (S[0][1], -S[0][0])
    sig = (v[0] * k1[1] - v[1] * k1[0]) / (nv * (k1[0] ** 2 + k1[1] ** 2).sqrt())
    out('log10 |sigma| = %.0f (sigma = det[v, k] / (|v| |k|), k = (S01, -S00) = (%s, %s))' % (l10(sig), k1[0].str(8, radius=False), k1[1].str(8, radius=False)))
    # exact rational evaluation of the even conditions at the stored 1200-bit point (flint fmpq_mpoly, no ball arithmetic)
    zr = [E.rnd(x, 1200) for x in z]
    vq = QM.vals(zr[:28], [h, zr[54], zr[55]])
    Fq = QM.evalF(vq)
    import math
    sizes = [(-1e9 if f == 0 else (abs(int(f.p)).bit_length() - int(f.q).bit_length()) * math.log10(2)) for f in Fq]
    out('exact check (fmpq_mpoly, M56 QModel.evalF) at the point rounded to 1200 bits: log10 max |F| = %.0f' % max(sizes))
    json.dump(dict(h=d['h'], g=str(Fraction(int(g.p), int(g.q)))[:60], gf=gf, sf=sf, gv=E.qfl(gv), krawczyk=ok, max_margin=max(marg), rho_bits=RHO,
                   prec=PREC, z=[str(Fraction(int(E.rnd(x, 1200).p), int(E.rnd(x, 1200).q))) for x in z]),
              open(os.path.join(HERE, 'runs', 'etcert_%s.json' % tag), 'w'))
    out('# done %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
