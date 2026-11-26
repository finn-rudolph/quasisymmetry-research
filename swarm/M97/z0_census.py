"""M97: h-line census of Z_0 mod a small prime (the brief's fallback 2, a K54 reading).  For every h0 in the range, the
6-equation core of prior/z0lib.py at hh = h0 (s an unknown; guards s and kappa_6; valid on h s kappa_6 != 0) is solved
by msolve (solve mode: the rational parametrisation of all its points over the closure of F_p), and F1..F4, kappa_6
and e3_3 (= -(q + 4hs)/2) are evaluated on all points at once: f(x(theta)) mod the eliminant w, zeros = deg gcd(w, f).
The parametrisation is checked first (core and guard equations vanish mod w).  A Galois orbit of Z_0 shows up at p
when one of its points has h in F_p (K54); every s over the closure is seen.
Output: one line per h0 (points; zeros of F1..F4, kappa_6, e3_3; points with two / all four of F1..F4 zero) and a
tally.  Exit 3 if a line had no answer or a failed check (so a cluster job ends FAILED).  CLAIM mod p (census).
usage: python swarm/M97/z0_census.py --p P [--h0 A-B] [--out DIR] [--threads T] [--pkl PKL]
Last updated 2026-11-26 12:25 by M97 (Claude Opus 5.5)
"""
import argparse, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
sys.path.insert(0, os.path.join(HERE, 'prior'))
from flint import nmod_poly

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, required=True)
ap.add_argument('--h0', default='')
ap.add_argument('--out', default=os.path.join(HERE, 'scratch', 'census'))
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--pkl', default='')
ap.add_argument('--timeout', type=float, default=1800)
A = ap.parse_args()
p = A.p
os.makedirs(A.out, exist_ok=True)
t0 = time.time()
pkl = A.pkl or os.path.join(A.out, 'z0_%d.pkl' % p)
if not os.path.exists(pkl):
    r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'prior', 'z0_build.py'), str(p), pkl],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1500:], r.stderr[-1500:]); print('z0_census: z0_build.py failed'); sys.exit(3)
import z0lib
from qslib import msolve
C = z0lib.load(pkl, verbose=False)
assert C['p'] == p
ctx, names, core0, FUN0 = C['ctx'], C['names'], C['core'], C['FUN']
LAB = z0lib.LAB
ih, is_ = names.index('hh'), names.index('ss')
lo, hi = (1, p - 1) if not A.h0 else [int(x) for x in A.h0.split('-')]
print('z0_census: p = %d, h0 = %d..%d, core and F1..F4 loaded (%.1fs)' % (p, lo, hi, time.time() - t0), flush=True)
tally = dict(lines=0, points=0, noans=0, F=[0] * 6, two=0, four=0)
for h0 in range(lo, hi + 1):
    t1 = time.time()
    sub = list(ctx.gens()); sub[ih] = ctx.from_dict({(0,) * len(names): h0 % p})
    core = [f.compose(*sub) for f in core0]
    core = [f for f in core if not f.is_zero()]
    FUN = [f.compose(*sub) for f in FUN0]
    G = dict(zip(names, ctx.gens()))
    GU = [G['ss'], FUN[4]]
    vs = sorted({names[j] for f in core + GU for j, d in enumerate(f.degrees()) if d}, key=names.index)
    path = os.path.join(A.out, 'z0c_%d_h%d.ms' % (p, h0))
    msolve.write_input(path, core, p, variables=vs, guards=GU)
    r = msolve.run_msolve(path, path + '.out', timeout=A.timeout, mode='solve', threads=A.threads)
    a = r.answer
    if not a.ok:
        print('h0 %5d: NO ANSWER (%s)' % (h0, a.reason), flush=True); tally['noans'] += 1; continue
    if a.is_unit:
        print('h0 %5d: no jet (%.0fs)' % (h0, time.time() - t1), flush=True); tally['lines'] += 1; continue
    par = a.parametrization()
    if par is None:
        print('h0 %5d: NO ANSWER (dimension %s, no parametrisation)' % (h0, a.dimension), flush=True)
        tally['noans'] += 1; continue
    w = nmod_poly(list(par.eliminant), p)
    X = {}
    okp = True
    for v, (num, den) in par.coordinates().items():
        d = nmod_poly(den, p) % w
        g, s_, _ = d.xgcd(w)
        if g.degree() != 0:
            okp = False; break
        X[v] = (nmod_poly(num, p) * s_ * pow(int(g[0]), -1, p)) % w
    if not okp:
        print('h0 %5d: NO ANSWER (degenerate parametrisation)' % h0, flush=True); tally['noans'] += 1; continue
    cache = {}

    def ev(f):
        acc = nmod_poly([0], p)
        for mon, c in zip(f.monoms(), f.coeffs()):
            t = nmod_poly([int(c)], p)
            for i, k in enumerate(mon):
                if k:
                    if (i, k) not in cache:
                        cache[(i, k)] = (X[names[i]] ** k) % w
                    t = (t * cache[(i, k)]) % w
            acc += t
        return acc % w
    chk = all(ev(f).is_zero() for f in core)
    chk = chk and all(((X[z] * ev(gf)) % w - 1).is_zero() for z, gf in zip(('zg0', 'zg1'), GU))
    if not chk:
        print('h0 %5d: NO ANSWER (parametrisation does not solve the core)' % h0, flush=True)
        tally['noans'] += 1; continue
    gs = [w.gcd(ev(f)) for f in FUN]
    zs = [g.degree() for g in gs]
    two = max(gs[i].gcd(gs[j]).degree() for i in range(4) for j in range(i + 1, 4))
    four = gs[0].gcd(gs[1]).gcd(gs[2]).gcd(gs[3]).degree()
    N = w.degree()
    tally['lines'] += 1; tally['points'] += N; tally['two'] += two; tally['four'] += four
    for k in range(6):
        tally['F'][k] += zs[k]
    print('h0 %5d: %4d points; zeros F1..F4 %s kappa_6 %d e3_3 %d; two of F1..F4: %d; all four: %d (%.0fs)'
          % (h0, N, zs[:4], zs[4], zs[5], two, four, time.time() - t1), flush=True)
    for fn in (path, path + '.out'):
        try:
            os.remove(fn)
        except OSError:
            pass
print('z0_census: p = %d, h0 = %d..%d: %d lines, %d points, %d without answer; zeros of F1..F4, kappa_6, e3_3: %s; '
      'points with two of F1..F4 zero: %d; with all four: %d (%.0fs)' % (p, lo, hi, tally['lines'], tally['points'],
      tally['noans'], tally['F'], tally['two'], tally['four'], time.time() - t0), flush=True)
sys.exit(3 if tally['noans'] else 0)
