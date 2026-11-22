"""M65 s4: chain of real zero sets of the informative stage-10 rows on the real stage-9 cover (CORE10).

Level k: curve C_k = {stage-9 core, rows R_k (k rows)} in the unknowns x (5) and k + 1 free parameters.  It is followed
by pseudo-arclength continuation (arb midpoints at PREC bits, rigorous ball evaluation of the polynomials, Newton
corrector) from a certified zero of level k (s3_search / an earlier level of this script), and the remaining
informative rows are watched: a sign change of a watched row f between two accepted points is refined by Newton on the
square system {stage 9, R_k, f} in (x, k + 1 parameters) and certified by Krawczyk (m65_core).  The tracker itself
is NOT certified (only the located zeros are).

usage: s4_chain.py START_JSON INDEX ADD_FREE [--steps N] [--tag TAG] [--watch r1,r2,..] [--dir +1|-1|both] [--h0 step]
   START_JSON  runs/search_*.json or runs/chain_*.json (list of certified zeros with fields rows, free, fixed, w)
   INDEX       which zero of the file
   ADD_FREE    the parameter to free (one of the fixed ones of that zero)
Output: runs/chain_<TAG>.txt, runs/chain_<TAG>.json (certified zeros of level k + 1).
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, arb, arb_mat
import m65_core as MC

HERE = os.path.dirname(os.path.abspath(__file__))
PREC = 320


class Curve:
    def __init__(self, core, rows, free, fixed):
        self.core, self.rows, self.free = core, tuple(rows), tuple(free)
        self.eqs = [0, 1, 2, 3, 4] + list(rows)
        self.unk = [0, 1, 2, 3, 4] + [MC.PIDX[c] for c in free]
        self.fixed = {MC.PIDX[c]: MC.F2q(v) for c, v in fixed.items()}
        self.n = len(self.unk)           # unknowns; equations: n - 1
        assert self.n == len(self.eqs) + 1

    def full(self, w):
        v = [None] * 8
        for k, i in enumerate(self.unk):
            v[i] = w[k]
        for i, c in self.fixed.items():
            v[i] = c
        return v

    def FJ(self, w):
        v = [arb(x) for x in self.full(w)]
        Fv, Jm = [], []
        for j in self.eqs:
            val, d = self.core.FP[j].eval(v)
            Fv.append(val)
            Jm.append([d[i] for i in self.unk])
        return Fv, Jm

    def tangent(self, Jm, sc, prev):
        """unit tangent in scaled coordinates: kernel of J diag(sc) (n-1 x n), oriented by prev"""
        n = self.n
        best = None
        A = [[Jm[r][c] * arb(sc[c]) for c in range(n)] for r in range(n - 1)]
        # bordering: solve [A; e_p^T] t = e_n for the pivot p giving the best-conditioned system: try prev direction
        rows = A + [[arb(p) for p in (prev if prev is not None else [1.0] * n)]]
        rhs = arb_mat([[arb(0)] for _ in range(n - 1)] + [[arb(1)]])
        t = arb_mat(rows).solve(rhs, nonstop=True)
        tv = [float(t[c, 0].mid()) for c in range(n)]
        nrm = sum(x * x for x in tv) ** 0.5
        if not nrm == nrm or nrm == 0 or nrm == float('inf'):
            return None
        return [x / nrm for x in tv]

    def corrector(self, wp, tv, sc, maxit=8, tol=1e-30):
        """Newton on F = 0, t.(z - z_p) = 0 in scaled coordinates z = w / sc"""
        n = self.n
        w = list(wp)
        for it in range(maxit):
            Fv, Jm = self.FJ(w)
            A = arb_mat([[Jm[r][c] * arb(sc[c]) for c in range(n)] for r in range(n - 1)] + [[arb(x) for x in tv]])
            off = sum((arb(tv[c]) * arb((w[c] - wp[c]) / sc[c]) for c in range(n)), arb(0))
            dz = A.solve(arb_mat([[-f] for f in Fv] + [[-off]]), nonstop=True)
            try:
                nd = max(abs(float(dz[c, 0].mid())) for c in range(n))
            except Exception:
                return None, it, float('nan'), None
            if not nd == nd or nd > 0.5:
                return None, it, nd, None
            w = [MC.rnd(w[c] + MC.a2q(dz[c, 0]) * sc[c], PREC) for c in range(n)]
            if nd < tol:
                return w, it + 1, nd, Jm
        return None, maxit, nd, None

    def watch(self, w, rows):
        v = [arb(x) for x in self.full(w)]
        out = {}
        for j in rows:
            val, _ = self.core.FP[j].eval(v, deriv=False)
            out[j] = 1 if val > 0 else (-1 if val < 0 else 0)
        return out


def main():
    a = sys.argv[1:]
    opt = {}
    for key in ('--steps', '--tag', '--watch', '--dir', '--h0', '--maxfound', '--box'):
        if key in a:
            k = a.index(key)
            opt[key] = a[k + 1]
            a = a[:k] + a[k + 2:]
    src = json.load(open(a[0]))[int(a[1])]
    addf = a[2]
    rows = tuple(src['rows'])
    free = tuple(src['free']) + (addf,)
    fixed = {k: Fraction(v) for k, v in src['fixed'].items() if k != addf}
    assert addf in src['fixed']
    watch = [int(x) for x in opt['--watch'].split(',')] if '--watch' in opt else [j for j in MC.INFO if j not in rows]
    steps = int(opt.get('--steps', 400))
    h0 = float(opt.get('--h0', 0.02))
    dirs = {'both': (1, -1), '+1': (1,), '-1': (-1,)}[opt.get('--dir', 'both')]
    maxfound = int(opt.get('--maxfound', 6))
    box = float(opt.get('--box', 60.0))      # stop when |h|, |g| or |s| exceeds this
    tag = opt.get('--tag', 'r%s_%s_from%s_%s' % ('-'.join(map(str, rows)), ''.join(free), os.path.basename(a[0])[7:-5], a[1]))
    flint.ctx.prec = PREC
    core = MC.Core()
    assert core.selftest()
    C = Curve(core, rows, free, fixed)
    # start point: the certified zero (its unknowns) + the newly freed parameter at its fixed value
    w0 = [MC.F2q(Fraction(x)) for x in src['w']] + [MC.F2q(Fraction(src['fixed'][addf]))]
    log = open(os.path.join(HERE, 'runs', 'chain_%s.txt' % tag), 'a')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()

    out('# s4_chain: curve {stage 9, rows %s} in (x, %s), fixed %s; start: %s[%s]; watch %s; %s'
        % (rows, ','.join(free), {k: str(v) for k, v in fixed.items()}, a[0], a[1], watch, time.strftime('%Y-%m-%d %H:%M')))
    found = []
    jpath = os.path.join(HERE, 'runs', 'chain_%s.json' % tag)
    t0 = time.time()
    for direction in dirs:
        w = [MC.rnd(x, PREC) for x in w0]
        sc = [max(abs(x), fmpq(1, 10 ** 30)) for x in w]
        Fv, Jm = C.FJ(w)
        init = [0.0] * C.n
        init[-1] = float(direction)
        tv = C.tangent(Jm, sc, init)
        sg = C.watch(w, watch)
        hstep = h0
        nacc = 0
        out('direction %+d: start signs %s' % (direction, sg))
        for step in range(steps):
            if len(found) >= maxfound:
                break
            wp = [MC.rnd(w[c] + MC.F2q(Fraction(hstep * tv[c])) * sc[c], PREC) for c in range(C.n)]
            wn, its, nd, Jn = C.corrector(wp, tv, sc)
            if wn is None:
                hstep /= 2
                if hstep < 1e-9:
                    out('   step size underflow at step %d' % step)
                    break
                continue
            scn = [max(abs(x), fmpq(1, 10 ** 30)) for x in wn]
            # tangent at the new point, oriented by the old one (in old scaled coordinates the same up to rescaling)
            prev = [tv[c] * float(sc[c] / scn[c]) for c in range(C.n)]
            tn = C.tangent(Jn, scn, prev)
            if tn is None:
                hstep /= 2
                continue
            cosang = sum(p * q for p, q in zip(prev, tn)) / (sum(p * p for p in prev) ** 0.5)
            if cosang < 0.9:
                hstep /= 2
                if hstep < 1e-9:
                    out('   step size underflow (turning) at step %d' % step)
                    break
                continue
            sgn_new = C.watch(wn, watch)
            full_o, full_n = C.full(w), C.full(wn)
            for j in watch:
                if sg[j] * sgn_new[j] < 0:
                    # refine: square system with row j added
                    S = MC.System(core, rows + (j,), free, fixed)
                    cand = None
                    for wstart in (wn, w):
                        z, conv, its2, err = S.newton(wstart, prec=PREC, tol=1e-40, maxit=40)
                        if conv:
                            cand = z
                            break
                    if cand is None:
                        out('   step %d: sign change of core[%d] but Newton did not converge' % (step, j))
                        continue
                    z, conv, its2, err = S.newton(cand, prec=4400, tol=1e-900, maxit=14)
                    ok, info = S.krawczyk(z, rho_bits=600)
                    fz = S.full(z)
                    h, g, s = [MC.q2F(fz[i]) for i in (5, 6, 7)]
                    gv = g * (g - 4 * h + 4 * s)
                    flint.ctx.prec = 4400
                    rel = {}
                    for jj in MC.INFO:
                        val, _ = core.FP[jj].eval([arb(c) for c in fz], deriv=False)
                        scv, _ = core.FA[jj].eval([arb(abs(c)) for c in fz], deriv=False)
                        rel[jj] = MC.alog10(val) - MC.alog10(scv)
                    flint.ctx.prec = PREC
                    out('   step %d: ZERO of rows %s at (h, g, s) = (%.12g, %.12g, %.12g), g*v = %.6g (%s); x = (%s); Krawczyk %s '
                        '(max margin %.1e); log10 rel size core[8,5,9,6,17] = %s'
                        % (step, rows + (j,), float(h), float(g), float(s), float(gv), 'ell' if gv > 0 else 'hyp',
                           ', '.join('%.6g' % MC.qf(x) for x in z[:5]), 'PASS' if ok else 'FAIL', max(info['margins']),
                           ' '.join('%.0f' % rel[jj] for jj in MC.INFO)))
                    if ok:
                        found.append(dict(start=[a[0], int(a[1])], h=float(h), g=float(g), s=float(s), gv=float(gv), nr2=MC.qf(z[2]),
                                          rows=list(rows + (j,)), free=list(free), fixed={k: str(v) for k, v in fixed.items()},
                                          rel={str(jj): rel[jj] for jj in MC.INFO}, margins=info['margins'], rho_bits=600,
                                          w=[str(MC.q2F(MC.rnd(x, 1300))) for x in z]))
                        json.dump(found, open(jpath, 'w'))
            w, sc, tv, sg = wn, scn, tn, sgn_new
            nacc += 1
            if its <= 5:
                hstep = min(hstep * 1.4, 0.2)
            hh, gg, ss = [MC.qf(full_n[i]) for i in (5, 6, 7)]
            if nacc % 25 == 0:
                out('   step %d (accepted %d): (h, g, s) = (%.5g, %.5g, %.5g), g*v = %.4g, max|x| = %.3g, step %.3g, signs %s; %.0fs'
                    % (step, nacc, hh, gg, ss, gg * (gg - 4 * hh + 4 * ss), max(abs(MC.qf(x)) for x in wn[:5]), hstep,
                       ''.join('+' if sg[j] > 0 else '-' for j in watch), time.time() - t0))
            if max(abs(hh), abs(gg), abs(ss)) > box or min(abs(gg), abs(ss)) < 1e-4:
                out('   left the box / reached g s = 0 at (h, g, s) = (%.5g, %.5g, %.5g) after %d accepted steps' % (hh, gg, ss, nacc))
                break
        out('direction %+d done: %d accepted steps, %.0fs' % (direction, nacc, time.time() - t0))
    out('# done: %d certified zeros of level %d; %d in D_ell; %.0fs' % (len(found), len(rows) + 1,
        sum(1 for f in found if f['gv'] > 0 and f['g'] * f['s'] != 0), time.time() - t0))


if __name__ == '__main__':
    main()
