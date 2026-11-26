"""Referee of M88: sample-point cross-check of T3 (the three-parameter core) against the raw qexp export.
Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)

usage: pointcheck.py RAW.json CORE.pkl p NPTS SEED OUTDIR [--stages 5,6,7,8,9] [--singular 0|1] [--wsub ...]
(CORE: core60's output on (t, u, v); or, with a raw export at h0 = 0, on (-, t, u): then the points are (0, g0, s0))

At NPTS random points (h0, g0, s0) of F_p^3 with h0 g0 s0 != 0 (seeded) it builds, independently of core60/ms60:
  RAW  : the raw qexp conditions (exact over Q, reduced mod p here) at the point, all unknowns that occur, DRL,
         no elimination, no weights (qexp's conditions are equivalent to the line system for g0 != 0, fact 8da8c3b8);
  CORE : M60's three-parameter core (core60 output, the pickle T3 was written from) at the point, DRL, no weights;
  WCORE: the same with the Kummer weights of --wsub (default T3's (3,2,4,3,5)), as ms60 writes it;
and solves each with msolve (the workstation's admitted master build, -g 2, exact -l 2) and, with --singular 1, with
Singular std (dp) as a second engine. Every answer is printed. With --stages the raw conditions are filtered to
those stages (a positive control: stage <= 9 has the 536-sheeted stage-9 cover over generic points, fact 13abce5a;
then the vdims of RAW and of the core built with the same --stages are printed for comparison).
"""
import sys, os, time, random, pickle, argparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31')); sys.path.insert(0, ROOT)
import qexp
from flint import nmod_mpoly_ctx
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('raw'); ap.add_argument('core'); ap.add_argument('p', type=int); ap.add_argument('n', type=int)
ap.add_argument('seed', type=int); ap.add_argument('outdir')
ap.add_argument('--stages', default=''); ap.add_argument('--singular', type=int, default=1)
ap.add_argument('--wsub', default='s1v=3,nr2=2,nr3=4,ni2=3,ni3=5'); ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--linalg', type=int, default=2); ap.add_argument('--timeout', type=float, default=900)
A = ap.parse_args()
p = A.p
os.makedirs(A.outdir, exist_ok=True)
t0 = time.time()
ctxq, names, conds, meta = qexp.load(A.raw)
if A.stages:
    keep = set(int(x) for x in A.stages.split(','))
    conds = [c for c in conds if c[0] in keep]
print('raw %s: %d conditions in %d names (%.1fs)' % (os.path.basename(A.raw), len(conds), len(names), time.time() - t0),
      flush=True)
Cq = nmod_mpoly_ctx.get(names, p, 'degrevlex')


def red(f):
    d = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        v = int(c.p) * pow(int(c.q), -1, p) % p     # raises if p divides a denominator (fail-closed)
        if v:
            d[tuple(m)] = v
    return Cq.from_dict(d)


rawp = [red(f) for st, lab, f in conds]
assert all(not f.is_zero() for f in rawp), 'a raw condition vanishes mod p'
D = pickle.load(open(A.core, 'rb'))
assert D['p'] == p, D['p']
EX = D['meta']['exprs']                    # the core's (h0, g0, s0) expressions; each is a parameter name or a constant
assert all(e in D['params'] or e == '-' for e in EX), EX
H0FIXED = 'h0' not in names                # a raw export with h0 fixed (e.g. exp60.py 11 0 sym sym): points (0, g0, s0)
cnames = list(D['names'])
Cc = nmod_mpoly_ctx.get(cnames, p, 'degrevlex')
cpolys = [Cc.from_dict(d) for d in D['polys']]
import sympy
mono = [len(sympy.Poly(sympy.sympify(c.replace('^', '**')), *sympy.symbols(' '.join(D['params']))).terms()) == 1
        for v, c, st in D['pivots']]
print('core %s: %d polys in %s; guards %s; pivots %d, all parameter monomials: %s' % (
    os.path.basename(A.core), len(cpolys), cnames, D['guard_str'], len(D['pivots']), all(mono)), flush=True)
for v, c, st in D['pivots']:
    print('  pivot %s (stage %s): %s' % (v, st, c))
rnd = random.Random(A.seed)


def at_point(polys, ctx, vnames, pt):
    """substitute h0, g0, s0 (raw) or t, u, v (core) by the point; return (polys, used variable names)"""
    unk = [n for n in vnames if n not in ('h0', 'g0', 's0', 't', 'u', 'v')]
    C2 = nmod_mpoly_ctx.get(unk, p, 'degrevlex')
    g2 = dict(zip(unk, C2.gens()))
    val = {'h0': pt[0], 'g0': pt[1], 's0': pt[2]}
    for i, e in enumerate(EX):
        if e in D['params']:
            val[e] = pt[i]
    img = [C2.constant(val[n]) if n in val else g2[n] for n in vnames]
    out = [f.compose(*img, ctx=C2) for f in polys]
    out = [f for f in out if not f.is_zero()]
    used = [n for i, n in enumerate(unk) if any(f.degrees()[i] for f in out)]
    C3 = nmod_mpoly_ctx.get(used, p, 'degrevlex')
    ix = [unk.index(n) for n in used]
    out3 = [C3.from_dict({tuple(m[i] for i in ix): int(c) for m, c in zip(f.monoms(), f.coeffs())}) for f in out]
    return out3, used, C3


def kummer(polys, C3, used):
    g = dict(zip(used, C3.gens()))
    img = list(C3.gens())
    for item in A.wsub.split(','):
        v, w = item.split('=')
        if v in used:
            img[used.index(v)] = g[v] ** int(w)
    return [f.compose(*img, ctx=C3) for f in polys]


def solve(tag, polys, used):
    path = os.path.join(A.outdir, tag + '.ms')
    msolve.write_input(path, polys, p, used)
    r = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=A.threads, linalg=A.linalg)
    a = r.answer
    vd = ''
    if a.ok and not a.is_unit:
        try:
            vd = ' vdim %s' % a.vdim()
        except Exception as e:
            vd = ' vdim n/a (%s)' % str(e)[:60]
    line = 'msolve %s: %s%s, %.1f s, %d MB, %s' % (tag, a.status, vd, r.seconds, (r.max_rss_kb or 0) // 1024,
                                                   r.summary()[:120])
    sres = ''
    if A.singular:
        rt, it = singular.from_msolve_input(path)
        scr = rt + '\n' + it + '\noption(redSB);\nideal G = std(I);\n' + singular.emit('unit', 'G[1] == 1') + \
            singular.emit('size', 'size(G)') + singular.emit('dim', 'dim(G)') + \
            'if (dim(G) == 0) {' + singular.emit('vdim', 'vdim(G)') + '}\n'
        s = singular.run(scr, timeout=A.timeout, max_rss_gb=2.5)
        if s.ok:
            v = s.values
            sres = '; Singular std: unit=%s size=%s dim=%s%s (%.1f s)' % (
                v['unit'], v['size'], v['dim'], (' vdim=%s' % v['vdim']) if 'vdim' in v else '', s.seconds)
        else:
            sres = '; Singular NOT OK (%s)' % s.reason
    print(line + sres, flush=True)
    return a


for k in range(A.n):
    while True:
        pt = [rnd.randrange(1, p) for _ in range(3)]
        if H0FIXED:
            pt[0] = 0
        if all(pt[1:]):
            break
    print('== point %d: (h0, g0, s0) = %s mod %d' % (k, pt, p), flush=True)
    rp, ru, rc = at_point(rawp, Cq, names, pt)
    print('   RAW at the point: %d polys in %d unknowns' % (len(rp), len(ru)), flush=True)
    solve('raw_pt%d' % k, rp, ru)
    cp, cu, cc = at_point(cpolys, Cc, cnames, pt)
    print('   CORE at the point: %d polys in %s' % (len(cp), cu), flush=True)
    solve('core_pt%d' % k, cp, cu)
    if not A.stages:
        solve('wcore_pt%d' % k, kummer(cp, cc, cu), cu)
print('done (%.1fs)' % (time.time() - t0), flush=True)
