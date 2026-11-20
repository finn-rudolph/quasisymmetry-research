"""M60: msolve on a core of core60.py, in a chosen formulation; one JSON line per run in swarm/M60/runs/results.jsonl.

usage: ms60.py CORE.pkl TAG [options]
  --chart B:i:v | AN:i:v   split on the coefficient c of v in core polynomial i (degree 1 in v); its monomial content
                           is dropped; B: append c (and drop the v-terms of poly i), AN: guard c
  --rescale "v=m,..."      substitute v -> m * v (m a monomial in the parameters, e.g. s1v=g0*s0 written with the
                           core's parameter names t,u), then divide each polynomial by its parameter-monomial content
  --pgcd                   divide each polynomial by its parameter-monomial content (no rescaling)
  --keep i,j,..  --drop i,j,..   subsets of the core polynomials
  --extra CORE2.pkl:i,j    append polynomials i, j of another core with the same names (K64 control)
  --noparguard             do not guard h0*g0*s0 (default: guarded, as polynomials in the line/plane parameters)
  --plant SEED             planted-point control: shift constants so that a random point (guards non-zero) solves
  --pairs M (default 300) --threads N (4) --linalg 44|2 (44) --timeout S (840) --write-only
F4 progress (degree, pairs selected, pairs left, matrix) is read from msolve's -v 2 log after the run.
"""
import sys, os, re, time, json, pickle, random, argparse
from flint import nmod_mpoly_ctx
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('tag')
ap.add_argument('--chart', default=''); ap.add_argument('--wsub', default=''); ap.add_argument('--rescale', default=''); ap.add_argument('--pgcd', type=int, default=0)
ap.add_argument('--keep', default=''); ap.add_argument('--drop', default=''); ap.add_argument('--extra', default='')
ap.add_argument('--noparguard', type=int, default=0); ap.add_argument('--plant', type=int, default=0)
ap.add_argument('--pairs', type=int, default=300); ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--linalg', type=int, default=44); ap.add_argument('--timeout', type=float, default=840)
ap.add_argument('--write-only', type=int, default=0); ap.add_argument('--p', type=int, default=0)
A = ap.parse_args()
SCR = os.environ.get('M60_SCR', '.')
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']
names = list(D['names']); pars = list(D['params'])
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')
gen = dict(zip(names, C.gens()))
polys = [C.from_dict(d) for d in D['polys']]
guards = [C.from_dict(d) for d in D['guards']]
idx = list(range(len(polys)))
if A.keep:
    idx = [int(x) for x in A.keep.split(',')]
if A.drop:
    dr = set(int(x) for x in A.drop.split(','))
    idx = [i for i in idx if i not in dr]
if A.extra:
    path, ii = A.extra.split(':')
    D2 = pickle.load(open(path, 'rb'))
    assert D2['names'] == names and D2['p'] == p
    extra = [C.from_dict(D2['polys'][int(x)]) for x in ii.split(',')]
else:
    extra = []
pi = [names.index(q) for q in pars]


def par_content(f):
    """monomial in the parameters dividing every term of f"""
    e = None
    for m in f.monoms():
        mm = [m[i] for i in pi]
        e = mm if e is None else [min(a, b) for a, b in zip(e, mm)]
    mono = C.constant(1)
    for q, k in zip(pars, e or []):
        mono = mono * gen[q] ** k
    return mono


def strip(f):
    mono = par_content(f)
    if mono.total_degree() == 0:
        return f
    q, r = divmod(f, mono)
    assert r.is_zero()
    return q


chart_note = ''
work = [polys[i] for i in idx]
if A.chart:
    kind, ci, v = A.chart.split(':')
    ci = int(ci); iv = names.index(v)
    f = polys[ci]
    assert f.degrees()[iv] == 1, 'chart variable must occur linearly'
    c = f.derivative(iv)
    # drop numeric and parameter-monomial content of c
    c = strip(c)
    lc = c.coeffs()[0]
    c = c * pow(int(lc), -1, p)
    chart_note = '%s on coefficient of %s in core[%d] (%d terms, tdeg %d)' % (kind, v, ci, len(c), c.total_degree())
    if kind == 'B':
        img0 = list(C.gens()); img0[iv] = C.from_dict({})
        r0 = f.compose(*img0, ctx=C)
        work = [r0 if (i == ci) else polys[i] for i in idx] + [c]
    elif kind == 'AN':
        guards = guards + [c]
    else:
        raise SystemExit('chart kind B or AN')
work = work + extra
if A.wsub:
    # x -> x^w (Kummer substitution): over the algebraic closure the system has a solution iff the original has one;
    # the standard degree of the result is the w-weighted degree of the original
    wimg = list(C.gens())
    for item in A.wsub.split(','):
        v, w = item.split('=')
        wimg[names.index(v)] = gen[v] ** int(w)
    work = [f.compose(*wimg, ctx=C) for f in work]
if A.rescale:
    img = list(C.gens())
    for item in A.rescale.split(','):
        v, m = item.split('=')
        mono = C.constant(1)
        for fac in m.split('*'):
            if '^' in fac:
                b, e = fac.split('^'); mono = mono * gen[b] ** int(e)
            else:
                mono = mono * gen[fac]
        img[names.index(v)] = gen[v] * mono
    work = [f.compose(*img, ctx=C) for f in work]
    work = [strip(f) for f in work]
elif A.pgcd:
    work = [strip(f) for f in work]
gd = C.constant(1)
if not A.noparguard:
    # h0 g0 s0 as polynomials in the line / plane parameters (from the expressions core60 used)
    import sympy
    syms = {q: sympy.Symbol(q) for q in pars}
    for e in D['meta']['exprs']:
        if e == '-':
            continue
        P = sympy.Poly(sympy.sympify(e, locals=syms), *[syms[q] for q in pars])
        if P.total_degree() == 0:
            continue
        acc = C.from_dict({})
        for mon, co in P.terms():
            co = sympy.Rational(co)
            term = C.constant(int(co.p) * pow(int(co.q), -1, p) % p)
            for q, k in zip(pars, mon):
                term = term * gen[q] ** k
            acc += term
        gd = gd * acc
for g in guards:
    gd = gd * g
if A.wsub:
    gd = gd.compose(*wimg, ctx=C)
plant_pt = None
if A.plant:
    rnd = random.Random(A.plant)
    while True:
        pt = [rnd.randrange(1, p) for _ in names]
        if int(gd(*pt)) != 0:
            break
    work = [f - C.constant(int(f(*pt))) for f in work]
    plant_pt = pt
tag = A.tag + ('_plant%d' % A.plant if A.plant else '')
path = os.path.join(SCR, tag + '.ms')
wi = msolve.write_input(path, work, p, names, guards=[gd] if gd.total_degree() > 0 else [])
info = dict(tag=tag, core=os.path.basename(A.core), meta=D['meta'], chart=chart_note, rescale=A.rescale, wsub=A.wsub,
            pgcd=A.pgcd, keep=A.keep, drop=A.drop, extra=A.extra, npolys=len(work),
            tdeg=[f.total_degree() for f in work], terms=sum(len(f) for f in work),
            bytes=os.path.getsize(path), pairs=A.pairs, threads=A.threads, linalg=A.linalg, p=p)
print('input %s: %d polys, tdeg max %d, %d terms, %.1f MB (%.1fs)' % (
    path, len(work), max(info['tdeg']), info['terms'], info['bytes'] / 1e6, time.time() - t0), flush=True)
if A.write_only:
    sys.exit(0)
log = path + '.log'
r = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=A.threads, linalg=A.linalg,
                      max_pairs=A.pairs, verbose=2, log_path=log)
ans = r.answer
f4 = []
try:
    for line in open(log, errors='replace'):
        mm = re.match(r'^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+) x (\d+)', line)
        if mm:
            f4.append([int(x) for x in mm.groups()])
        else:
            mm = re.match(r'^\s*(\d+)\s+(\d+)\s+(\d+)\s*$', line)
            if mm:
                f4.append([int(x) for x in mm.groups()] + [0, 0])
except FileNotFoundError:
    pass
maxmat = max(f4, key=lambda x: x[3] * x[4]) if f4 else None
info.update(status=ans.status, reason=ans.reason[:160], secs=round(r.seconds, 1), maxrss_mb=(r.max_rss_kb or 0) // 1024,
            timed_out=r.timed_out, last_f4=f4[-1] if f4 else None, maxdeg=max(x[0] for x in f4) if f4 else None,
            maxmat=maxmat)
if ans.ok and not ans.is_unit:
    try:
        info['vdim'] = ans.vdim()
    except Exception as e:
        info['vdim'] = 'err %s' % e
print('RESULT %s status=%s secs=%.1f rss=%sMB maxdeg=%s last=%s maxmat=%s %s' % (
    tag, ans.status, r.seconds, info['maxrss_mb'], info['maxdeg'], info['last_f4'], maxmat, info.get('vdim', '')), flush=True)
with open(os.path.join(HERE, 'runs', 'results.jsonl'), 'a') as fh:
    fh.write(json.dumps(info, default=str) + '\n')
