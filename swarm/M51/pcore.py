"""M51: partial cores of (AX)(i) at stage L mod p from M31's raw export (i3_L10.json, sha256 d098f96d...), with
(h0, g0, s0) symbolic: fraction-free linear elimination with pivots = numbers or polynomials in (h0, g0, s0)
(qslib.engines.axis.lin_elim; guards = irreducible factors of the parameter pivots), keeping the unknowns listed in
--keepvars un-eliminated. Then optional substitution of the parameters (line / plane), chart, msolve.

Last updated 2026-11-19 08:20 by M51 (Claude Opus 5.5)

usage: swarm/sw run M51 swarm/M51/pcore.py --tag T [--p 65521] [--L 10] [--keepvars a7v,ni7,nr7,s5v]
          [--at "h0=3+5*t,g0=-7+2*t,s0=2+11*t"] [--chart core|B|AN] [--timeout 600] [--pairs 0] [--write 1]
Charts: core (guard h0 g0 s0 x non-monomial pivot guards), B (+ Q), AN (guard also Q); Q as in ms51.py.
Prints 'CORE {...}' (elimination summary) and 'RES {...}'; appends RES to swarm/M51/runs/results.jsonl.
"""
import argparse, json, os, re, sys, time
sys.path.insert(0, 'swarm/M41')
import census
from qslib.engines.axis import lin_elim
from qslib import msolve
from flint import nmod_mpoly_ctx

ap = argparse.ArgumentParser()
ap.add_argument('--tag', required=True)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--keepvars', default='')
ap.add_argument('--at', default='')
ap.add_argument('--chart', default='core')
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--linalg', type=int, default=44)
ap.add_argument('--pairs', type=int, default=0)
ap.add_argument('--write', type=int, default=0)
ap.add_argument('--save', type=int, default=0)
ap.add_argument('--order', default='')
A = ap.parse_args()
p = A.p
t0 = time.time()
ctx, names, conds = census.load_export('swarm/M31/runs/i3_L10.json', p, A.L)
PARS = ('h0', 'g0', 's0')
keep = tuple(x for x in A.keepvars.split(',') if x)
polys = [f for st, f in conds]
core, subs, guards = lin_elim(polys, names, p, protect=keep, params=PARS, parameter_pivots=True)
used = sorted({names[i] for f in core for i, e in enumerate(f.degrees()) if e}, key=names.index)
info = dict(tag=A.tag, p=p, L=A.L, keepvars=list(keep), n_core=len(core), eliminated=[s[0] for s in subs],
            pivots=[str(s[2])[:60] for s in subs], unknowns=[n for n in used if n not in PARS],
            guards=[str(g) for g in guards], degrees=sorted(int(f.total_degree()) for f in core),
            terms=sum(len(f) for f in core), at=A.at, chart=A.chart, elim_s=round(time.time() - t0, 1))
print('CORE', json.dumps(info), flush=True)
g = dict(zip(names, ctx.gens()))
QSTR = ('20*h0^3*s0 - 24*h0^2*g0*s0 + 5*h0*g0^2*s0 - 56*h0^2*s0^2 + 14*h0*g0*s0^2 + 8*h0*s0^3 + 8*nr2*h0^2 - '
        '6*nr2*h0*g0 - 48*nr2*h0*s0 + 8*nr2*g0*s0 + 16*nr2*s0^2 - 16*nr2^2 - 4*s1v*h0 - 4*ni2*h0 + 4*h0*s0')
Q = eval(QSTR.replace('^', '**'), {}, g)
guard = g['h0'] * g['g0'] * g['s0']
for q in guards:
    if len(q) > 1:
        guard = guard * q
G = list(core)
if A.chart == 'B':
    G.append(Q)
elif A.chart == 'AN':
    guard = guard * Q
if A.at:
    import sympy
    spec = dict(kv.split('=') for kv in A.at.replace(' ', '').split(','))
    newpars = []
    for k, v in spec.items():
        for s in sorted(str(x) for x in sympy.sympify(v).free_symbols):
            if s not in newpars:
                newpars.append(s)
    outnames = [n for n in names if n not in spec] + newpars
    CO = nmod_mpoly_ctx.get(outnames, p, 'degrevlex')
    go = dict(zip(outnames, CO.gens()))

    def topoly(v):
        ex = sympy.Poly(sympy.sympify(v), *[sympy.Symbol(n) for n in newpars]) if newpars else None
        if ex is None:
            c = sympy.Rational(sympy.sympify(v))
            return CO.constant(int(c.p) * pow(int(c.q), -1, p) % p)
        acc = CO.from_dict({})
        for m, c in ex.terms():
            c = sympy.Rational(c)
            term = CO.constant(int(c.p) * pow(int(c.q), -1, p) % p)
            for n, e in zip(newpars, m):
                term = term * go[n] ** e
            acc += term
        return acc
    imgs = [topoly(spec[n]) if n in spec else go[n] for n in names]
    G = [f.compose(*imgs, ctx=CO) for f in G]
    guard = guard.compose(*imgs, ctx=CO)
    onames = outnames
else:
    onames = list(names)
G = [f for f in G if f]
guards_out = []
if guard.is_constant():
    assert int(guard.leading_coefficient()) % p
else:
    guards_out = [guard]
usedo = set()
for f in G + guards_out:
    for m in f.monoms():
        usedo |= {i for i, e in enumerate(m) if e}
parnames = [n for n in onames if n in PARS or n not in names]
vorder = [n for i, n in enumerate(onames) if i in usedo and n not in parnames] + \
         [n for i, n in enumerate(onames) if i in usedo and n in parnames]
if A.order:
    want = A.order.split(',')
    vorder = [n for n in want if n in vorder] + [n for n in vorder if n not in want]
pos = [onames.index(n) for n in vorder]


def todict(f):
    return {tuple(m[j] for j in pos): int(c) for m, c in zip(f.monoms(), f.coeffs())}


os.makedirs('swarm/M51/work', exist_ok=True)
src = 'swarm/M51/work/%s.ms' % A.tag
wi = msolve.write_input(src, [todict(f) for f in G], p, variables=vorder, guards=[todict(x) for x in guards_out])
info2 = dict(tag=A.tag, p=p, L=A.L, keepvars=list(keep), at=A.at, chart=A.chart, n=wi.n_polys, vars=list(wi.variables),
             degrees_out=sorted(int(f.total_degree()) for f in G), bytes=wi.nbytes, sha256=wi.sha256[:16],
             lint=msolve.lint_file(src).summary())
if A.write:
    print('RES', json.dumps(info2), flush=True)
    sys.exit(0)
log = 'swarm/M51/work/%s.log' % A.tag
run = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=A.threads, max_pairs=A.pairs,
                        linalg=A.linalg or None, verbose=2, log_path=log)
ans = run.answer
info2.update(seconds=round(run.seconds, 1), rss_mb=(run.max_rss_kb or 0) // 1024, rc=run.returncode, pairs=A.pairs)
if not ans.ok:
    info2['answer'] = 'NO ANSWER: ' + str(ans.reason)
elif ans.is_unit:
    info2['answer'] = 'UNIT'
else:
    info2['answer'] = 'NON-UNIT'
    info2['nbasis'] = len(ans.basis)
    try:
        info2['vdim'] = ans.vdim()
    except Exception as e:  # noqa
        info2['vdim'] = 'err %s' % e
mx, big = 0, (0, 0)
try:
    for line in open(log, errors='replace'):
        m = re.match(r'\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+) x (\d+)', line)
        if m:
            mx = max(mx, int(m.group(1)))
            if int(m.group(4)) * int(m.group(5)) > big[0] * big[1]:
                big = (int(m.group(4)), int(m.group(5)))
    info2['f4'] = dict(maxdeg=mx, bigmat='%dx%d' % big)
except OSError:
    pass
print('RES', json.dumps(info2), flush=True)
with open('swarm/M51/runs/results.jsonl', 'a') as fh:
    fh.write(json.dumps(info2) + '\n')
if not A.save:
    for f in (src, src + '.out'):
        if os.path.exists(f):
            os.remove(f)
