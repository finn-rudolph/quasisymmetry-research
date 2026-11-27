"""M106 prior-art check: inputs for Route D on (AX0)(i) at stage 10 (R11 I96).
Last updated 2026-11-26 21:21 by the prior-art check of M106 (Claude Opus 5.5)

Builds M48's model-J core (swarm/M48/j48.py: g_1 promoted to a parameter, top-down elimination with monomial pivots,
K59) with (h, s, g1) all symbolic, forms M48's chart AN exactly as swarm/M48/chart.py --chart AN does (the core as it
is, guard h s g1 Q, Q = the non-monomial factor of the pivot coefficient of the smallest equation linear in an
unknown), and writes it with qslib.msolve.write_input. Restrictions to lines and planes are SPECIALISATIONS of the
finished symbolic chart (K59: never rebuild at a point), guard row included:
  line  (h, s, g1) = (a + b t, c + d t, e + f t)                 -> parameter t (in h's slot)
  plane (h, s, g1) = (a + b t + c u, d + e t + f u, g + i t + j u) -> parameters t, u
A specialisation on which a core row or the guard becomes a non-zero constant is refused (exit 2).

usage: swarm/sw run M106 swarm/M106/gen106.py --prime 65521 --out DIR [--cache swarm/M48/cache/c10sym_p65521.out]
           [--full 1] [--line a,b,c,d,e,f | --line random] ... [--plane a,b,c,d,e,f,g,i,j | --plane random | --plane s=1]
           [--seed 106] [--stage 10] [--point h=91,s=1 ...]
  --stage L  build the stage-L core (default 10; 9 for the positive controls: stage 9 fails on a curve, M48)
  --point    the chart at (h, s) fixed, g1 left as a variable (an unknown for msolve): a zero-dimensional control
  --cache   read M48's stored core (pickle) instead of rebuilding it (about 90 s); the rebuild is the default
  --full 1  also write the three-parameter chart AN (DIR/AN3_<p>.ms; M48/C10SYM's 65521 input has sha256 14e4d06d...)
  --chart AN|B  M48's chart AN (default; guard h s g1 Q) or chart B (E0 -> r0, Q appended, guard h s g1; 65521: 6b25c452...)
  --plane s=1  the coordinate plane s = 1 ((h, g1) symbolic), the plane M48 ran on 4 cores (chart AN, maxdeg 20 subset)
Prints, per file: variables, polys, bytes, sha256 and the specialisation.
"""
import argparse, os, pickle, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M48'))
from flint import nmod_mpoly_ctx
from qslib import msolve
import j48

ap = argparse.ArgumentParser()
ap.add_argument('--prime', type=int, default=65521)
ap.add_argument('--out', required=True)
ap.add_argument('--cache', default='')
ap.add_argument('--full', type=int, default=0)
ap.add_argument('--line', action='append', default=[])
ap.add_argument('--plane', action='append', default=[])
ap.add_argument('--seed', type=int, default=106)
ap.add_argument('--stage', type=int, default=10)
ap.add_argument('--chart', default='AN', choices=['AN', 'B'])
ap.add_argument('--point', action='append', default=[])
A = ap.parse_args()
p = A.prime
os.makedirs(A.out, exist_ok=True)
t0 = time.time()

# ---- the core (as swarm/M48/core.py --stage 10 --prime p) ----
if A.cache:
    D = pickle.load(open(A.cache, 'rb'))
    assert D['p'] == p, 'cache prime %s != %s' % (D['p'], p)
    order, pars, polys = list(D['order']), list(D['pars']), D['polys']
    print('core: read %s (%d polys)' % (A.cache, len(polys)), flush=True)
else:
    Cr, names, eqs, par_idx, info = j48.build_raw(A.stage, 'sym', 'sym', p, quiet=True)
    core, pivots, guards, nonmono = j48.eliminate(eqs, Cr, names, par_idx, order='top', verbose=False, t0=t0)
    used = j48.active(core, names)
    pars = [names[j] for j in par_idx if names[j] in used]
    order = [n for n in used if n not in pars] + pars
    polys = j48.to_dicts(core, names, order)
    print('core: built, %d polys, guards %s, %d non-monomial pivots, %.0f s' % (len(polys), guards, len(nonmono),
                                                                               time.time() - t0), flush=True)
    assert not nonmono, 'non-monomial pivots: %s' % nonmono

# ---- chart AN (as swarm/M48/chart.py --chart AN) ----
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in polys]
gens = list(C.gens())
pset = {order.index(n) for n in pars}
F = j48.dedupe([j48.strip_par_content(f, C, pset)[0] for f in F])
unk = [n for n in order if n not in pars]
guard = C.constant(1)
for n in pars:
    guard = guard * gens[order.index(n)]
best = None
for i, f in enumerate(F):
    dg = f.degrees()
    for n in unk:
        j = order.index(n)
        if dg[j] == 1 and (best is None or len(f) < best[0]):
            best = (len(f), i, j)
_, i0, j0 = best
cf = F[i0].derivative(j0)
c, fs = cf.factor()
Qs = [q for q, e in fs if not j48.par_only(q, pset) or len(q) > 1]
mono = [(str(q), int(e)) for q, e in fs if j48.par_only(q, pset) and len(q) == 1]
E0terms = len(F[i0])
if A.chart == 'AN':                    # the core as it is, guard h s g1 Q
    for q in Qs:
        guard = guard * q
else:                                  # chart B (as chart.py --chart B, factor 0): E0 -> r0, Q appended, guard h s g1
    assert len(Qs) == 1, 'Q has %d factors' % len(Qs)
    r0 = F[i0] - cf * gens[j0]
    F = [f for k, f in enumerate(F) if k != i0] + [r0, Qs[0]]
print('chart %s: pivot eq %d (%d terms), var %s, monomial part %s, Q factors %d, Q degrees %s'
      % (A.chart, i0, E0terms, order[j0], mono, len(Qs), [dict(zip(order, [int(x) for x in q.degrees()])) for q in Qs]),
      flush=True)
used = j48.active(F + [guard], order)
vorder = [n for n in used if n not in pars] + [n for n in pars if n in used]
print('variables %s; %d polys; degrees %s; terms max %d' % (vorder, len(F), sorted(int(f.total_degree()) for f in F),
                                                            max(len(f) for f in F)), flush=True)


def report(tag, info, spec):
    print('WROTE %s vars=%s polys=%d bytes=%d sha256=%s spec=%s' % (tag, ','.join(info.variables), info.n_polys,
                                                                   info.nbytes, info.sha256, spec), flush=True)


if A.full:
    path = os.path.join(A.out, '%s3_%s%d.ms' % (A.chart, '' if A.stage == 10 else 's%d_' % A.stage, p))
    info = msolve.write_input(path, j48.to_dicts(F, order, vorder), p, variables=vorder,
                              guards=j48.to_dicts([guard], order, vorder))
    report(os.path.basename(path), info, 'h,s,g1 symbolic')

rng = random.Random(A.seed)


def rnd():
    return rng.randrange(1, p)


def specialise(newpars, images, tag, spec):
    """images: dict par -> polynomial in the new context (unknowns + newpars)."""
    newvars = unk + newpars
    D2 = nmod_mpoly_ctx.get(newvars, p, ordering='degrevlex')
    g2 = dict(zip(newvars, D2.gens()))
    args = []
    for n in order:
        args.append(images[n](g2) if n in pars else g2[n])
    G = [f.compose(*args, ctx=D2) for f in F]
    gd = guard.compose(*args, ctx=D2)
    nz = len([f for f in G if f == 0])
    if nz:
        print('%s: %d rows vanish identically (dropped)' % (tag, nz), flush=True)
    G = [f for f in G if f != 0]
    for k, f in enumerate(G):
        if f.is_constant():
            print('REFUSED %s: row %d becomes the constant %s' % (tag, k, f), flush=True)
            sys.exit(2)
    if gd.is_constant():
        print('REFUSED %s: the guard becomes the constant %s' % (tag, gd), flush=True)
        sys.exit(2)
    G = j48.dedupe(G)
    used2 = j48.active(G + [gd], newvars)
    vord = [n for n in used2 if n not in newpars] + [n for n in newpars if n in used2]
    path = os.path.join(A.out, '%s%s_%d.ms' % (tag, '' if A.chart == 'AN' else '_B', p))
    info = msolve.write_input(path, j48.to_dicts(G, newvars, vord), p, variables=vord,
                              guards=j48.to_dicts([gd], newvars, vord))
    report(os.path.basename(path), info, spec)


for k, L in enumerate(A.line):
    v = [rnd() for _ in range(6)] if L == 'random' else [int(x) % p for x in L.split(',')]
    a, b, c_, d, e, f_ = v
    imgs = {'h': lambda g, a=a, b=b: a + b * g['t'], 's': lambda g, c_=c_, d=d: c_ + d * g['t'],
            'g1': lambda g, e=e, f_=f_: e + f_ * g['t']}
    specialise(['t'], imgs, 'line%d' % k, '(h,s,g1)=(%d+%dt,%d+%dt,%d+%dt)' % (a, b, c_, d, e, f_))

for k, P in enumerate(A.plane):
    if P == 's=1':
        imgs = {'h': lambda g: g['t'], 's': lambda g: g['t'] * 0 + 1, 'g1': lambda g: g['u']}
        spec = '(h,s,g1)=(t,1,u)'
    else:
        v = [rnd() for _ in range(9)] if P == 'random' else [int(x) % p for x in P.split(',')]
        a, b, c_, d, e, f_, g0, i_, j_ = v
        imgs = {'h': lambda g, a=a, b=b, c_=c_: a + b * g['t'] + c_ * g['u'],
                's': lambda g, d=d, e=e, f_=f_: d + e * g['t'] + f_ * g['u'],
                'g1': lambda g, g0=g0, i_=i_, j_=j_: g0 + i_ * g['t'] + j_ * g['u']}
        spec = '(h,s,g1)=(%d+%dt+%du,%d+%dt+%du,%d+%dt+%du)' % (a, b, c_, d, e, f_, g0, i_, j_)
    specialise(['t', 'u'], imgs, 'plane%d' % k, spec)
for k, Pt in enumerate(A.point):
    hv, sv = [int(x.split('=')[1]) % p for x in Pt.split(',')]
    imgs = {'h': lambda g, hv=hv: g['g1'] * 0 + hv, 's': lambda g, sv=sv: g['g1'] * 0 + sv, 'g1': lambda g: g['g1']}
    specialise(['g1'], imgs, 'point%d_L%d' % (k, A.stage), '(h,s)=(%d,%d), g1 an unknown' % (hv, sv))
print('done %.0f s' % (time.time() - t0), flush=True)
