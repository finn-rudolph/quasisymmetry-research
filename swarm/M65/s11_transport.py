"""M65 s11: the certified E_T(R) jet in the second model (CORE10, M31's line coordinates).

Input: runs/etcert_<tag>.json (the certified zero of 'ET' on M56's Q-model: parameters (1, g*, s*) and q, r from the
log) and the msolve real boxes of a CORE10 stage-9 fibre at a nearby rational point.
1. Newton from every real point of that fibre to the parameters (h, g*, s*) (5 x 5 system, m65_core);
2. the fibre point with nr2 = q/2 and ni2 = -r/2 (dictionary of M63 Sec. 6, REVIEW verdict 9): match to N digits;
3. Krawczyk for that point (parameters at the midpoint of the certified box; then the rows are evaluated with the
   parameter BALL of the certificate, relative radius 2^-RHO, and the point box);
4. the five informative stage-10 rows there: certified signs and relative sizes.  (i) predicts: not all zero.
usage: s11_transport.py ETCERT_JSON BOXES Q R
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, fmpz, arb
import m65_core as MC

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    d = json.load(open(sys.argv[1]))
    starts = MC.load_boxes(sys.argv[2])
    q, r = float(sys.argv[3]), float(sys.argv[4])
    tag = os.path.basename(sys.argv[1])[7:-5]
    log = open(os.path.join(HERE, 'runs', 'transport_%s.txt' % tag), 'w')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()
    z = [Fraction(x) for x in d['z']]
    h, g, s = Fraction(d['h']), z[54], z[55]
    core = MC.Core()
    assert core.selftest()
    S = MC.System(core, (), (), {'h': h, 'g': g, 's': s})
    out('# s11_transport %s: target (h, g, s) = (%s, %.20f, %.20f); nr2 = q/2 = %.15f, ni2 = -r/2 = %.15f; %d starts from %s; %s'
        % (sys.argv[1], h, float(g), float(s), q / 2, -r / 2, len(starts), sys.argv[2], time.strftime('%Y-%m-%d %H:%M')))
    pts = []
    for idx, x0 in enumerate(starts):
        w, conv, its, err = S.newton([MC.F2q(v) for v in x0], prec=400, tol=1e-60, maxit=40)
        if not conv:
            continue
        wf = [MC.qf(x) for x in w]
        if any(max(abs(a - b) / (1e-300 + abs(a) + abs(b)) for a, b in zip(wf, p[1])) < 1e-12 for p in pts):
            continue
        pts.append((w, wf, idx))
    out('%d of %d starts converged to %d distinct real fibre points at the target parameters' % (len(pts), len(starts), len(pts)))
    best = min(pts, key=lambda p: abs(p[1][2] - q / 2) + abs(p[1][4] + r / 2))
    for w, wf, idx in sorted(pts, key=lambda p: abs(p[1][2] - q / 2) + abs(p[1][4] + r / 2))[:4]:
        out('   start %3d: nr2 = %.12f, ni2 = %.12f   (|nr2 - q/2| = %.2e, |ni2 + r/2| = %.2e)' % (idx, wf[2], wf[4], abs(wf[2] - q / 2), abs(wf[4] + r / 2)))
    w = best[0]
    w, conv, its, err = S.newton(w, prec=4400, tol=1e-900, maxit=14)
    ok, info = S.krawczyk(w, rho_bits=600)
    flint.ctx.prec = 4400
    out('matched point: x = (%s); Krawczyk (5 x 5, parameters at the midpoint): %s (max margin %.1e)'
        % (', '.join(arb(x).str(25, radius=False) for x in w), 'PASS' if ok else 'FAIL', max(info['margins'])))
    out('nr2 - q/2 = %.3e; ni2 + r/2 = %.3e  (q, r as given on the command line to %d digits)' % (MC.qf(w[2]) - q / 2, MC.qf(w[4]) + r / 2, 16))
    # rows with the parameter ball of the certificate (relative radius 2^-rho) and a point ball of relative radius 2^-400
    rho = d.get('rho_bits', 500)
    full = S.full(w)
    v = []
    for i in range(8):
        rad = abs(full[i]) / (fmpz(2) ** (rho - 20 if i >= 6 else 400)) if i != 5 else fmpq(0)
        v.append(arb(full[i]) + arb(0, rad) if rad != 0 else arb(full[i]))
    rels = []
    for j in MC.INFO:
        val, _ = core.FP[j].eval(v, deriv=False)
        sc, _ = core.FA[j].eval([abs(a) for a in v], deriv=False)
        sign = '+' if val > 0 else ('-' if val < 0 else '0?')
        rels.append('core[%d]: sign %s, log10 |f|/f_abs = %.1f' % (j, sign, MC.alog10(val) - MC.alog10(sc)))
    out('stage-10 rows at the jet (ball evaluation, signs certified): ' + '; '.join(rels))
    out('# done')


if __name__ == '__main__':
    main()
