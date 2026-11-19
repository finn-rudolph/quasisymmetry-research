"""M48: run msolve on a stored core (cache/<tag>.out written by core.py), optionally specialised.

Last updated 2026-11-19 04:02 by M48 (Claude Fable 5.2)

usage: swarm/sw run M48 swarm/M48/solve.py --core <tag> [--set h=91,s=1] [--guard h,s,g1] [--elim N] [--timeout 600]
           [--mode g2] [--pairs 0] [--keep 1] [--sub name=<poly file>] [--tagout x]
 --set     numeric values (rationals) for parameters or unknowns, reduced mod p
 --guard   names whose product is assumed non-zero (one Rabinowitsch variable zg0); default: the remaining parameters
 --elim N  msolve -e N (the first N variables are eliminated; variables are written as: zg0, unknowns, parameters, and
           with --last h the named parameter is moved to the very end)
Writes swarm/M48/runs/<tagout>.ms (kept only with --keep 1, and only if small) and prints one JSON line.
"""
import argparse, json, os, pickle, sys, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M48')
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--core', required=True)
ap.add_argument('--set', default='')
ap.add_argument('--guard', default=None)
ap.add_argument('--elim', type=int, default=0)
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--mode', default='g2')
ap.add_argument('--pairs', type=int, default=0)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--keep', type=int, default=0)
ap.add_argument('--last', default='')
ap.add_argument('--tagout', default='')
ap.add_argument('--verbose', type=int, default=0)
ap.add_argument('--show', type=int, default=0)
A = ap.parse_args()
D = pickle.load(open('swarm/M48/cache/%s.out' % A.core, 'rb'))
p, order, pars, polys = D['p'], list(D['order']), list(D['pars']), D['polys']


def modp(x):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p


vals = {}
for kv in [x for x in A.set.split(',') if x]:
    k, v = kv.split('=')
    assert k in order, k
    vals[k] = modp(v)


def specialise(polys, order, vals):
    keep = [i for i, n in enumerate(order) if n not in vals]
    setp = [(i, vals[n]) for i, n in enumerate(order) if n in vals]
    out = []
    for d in polys:
        e = {}
        for m, c in d.items():
            for i, v in setp:
                if m[i]:
                    c = c * pow(v, m[i], p) % p
            if c:
                mm = tuple(m[i] for i in keep)
                e[mm] = (e.get(mm, 0) + c) % p
        e = {m: c for m, c in e.items() if c}
        if e:
            out.append(e)
    return out, [order[i] for i in keep]


polys, order = specialise(polys, order, vals)
pars = [n for n in pars if n not in vals]
if A.last:
    order = [n for n in order if n != A.last] + [A.last]
    perm = None
const = [d for d in polys if all(not any(m) for m in d)]
gnames = pars if A.guard is None else [g for g in A.guard.split(',') if g]
tagout = A.tagout or ('%s__%s' % (A.core, A.set.replace('=', '').replace(',', '_').replace('/', 'o') or 'sym'))
src = 'swarm/M48/runs/%s.ms' % tagout
res = dict(core=A.core, set=A.set, guards=gnames, n=len(polys), variables=order, p=p)
if const:
    res.update(answer='unit', note='a non-zero constant equation after specialisation')
    print('SOLVE', json.dumps(res)); sys.exit(0)
# reorder dict exponents if --last moved a variable
if A.last:
    old = [n for n in D['order'] if n not in vals]
    pos = [old.index(n) for n in order]
    polys = [{tuple(m[i] for i in pos): c for m, c in d.items()} for d in polys]
guards = []
if gnames:
    g = tuple(1 if n in gnames else 0 for n in order)
    guards = [{g: 1}]
info = msolve.write_input(src, polys, p, variables=order, guards=guards)
t0 = time.time()
run = msolve.run_msolve(src, timeout=A.timeout, mode=A.mode, threads=A.threads, elim=A.elim, max_pairs=A.pairs,
                        verbose=A.verbose, log_path=(src + '.log') if A.verbose else None)
ans = run.answer
res.update(written=dict(variables=info.variables, n=info.n_polys, bytes=info.nbytes,
                        sha256=info.sha256[:16]),
           seconds=round(run.seconds, 2), rss_mb=(run.max_rss_kb or 0) // 1024, returncode=run.returncode,
           timed_out=run.timed_out, elim=A.elim)
if not ans.ok:
    res.update(answer='NO ANSWER', reason=ans.reason)
elif ans.is_unit:
    res.update(answer='unit')
else:
    lm = ans.leading_monomials()
    res.update(answer='basis', nbasis=len(ans.basis) if ans.basis else None)
    try:
        res['vdim'] = ans.vdim()
    except Exception as e:      # noqa
        res['vdim'] = 'error %s' % e
    if A.show:
        res['basis_head'] = [str(b)[:300] for b in (ans.basis or [])[:A.show]]
print('SOLVE', json.dumps(res), flush=True)
if not A.keep or os.path.getsize(src) > 1500000:
    os.remove(src)
if os.path.exists(src + '.out') and (not A.keep or os.path.getsize(src + '.out') > 1500000):
    os.remove(src + '.out')
