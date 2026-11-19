"""M48: census of a one-parameter core over F_p: specialise the parameter at every value and run msolve on each slice.

Last updated 2026-11-19 04:20 by M48 (Claude Fable 5.2)

usage: swarm/sw run M48 swarm/M48/census_line.py --core <tag> --par h [--from 1 --to p-1] [--set s=1] [--threads 1]
Guard on each slice: the product of the remaining parameters (g1), one Rabinowitsch variable.
Prints one line per value with a non-unit or missing answer, and a JSON summary line (also appended to
runs/census_<core>.txt).
"""
import argparse, json, os, pickle, sys, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M48')
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--core', required=True)
ap.add_argument('--par', default='h')
ap.add_argument('--from', dest='lo', type=int, default=1)
ap.add_argument('--to', dest='hi', type=int, default=0)
ap.add_argument('--set', default='')
ap.add_argument('--threads', type=int, default=1)
ap.add_argument('--timeout', type=float, default=120)
A = ap.parse_args()
D = pickle.load(open('swarm/M48/cache/%s.out' % A.core, 'rb'))
p, order, pars, polys = D['p'], list(D['order']), list(D['pars']), D['polys']
hi = A.hi or p - 1


def modp(x):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p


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


vals0 = {}
for kv in [x for x in A.set.split(',') if x]:
    k, v = kv.split('=')
    vals0[k] = modp(v)
if vals0:
    polys, order = specialise(polys, order, vals0)
    pars = [n for n in pars if n not in vals0]
rest = [n for n in pars if n != A.par]
t0 = time.time()
hits, noans, nunit = [], [], 0
src = 'swarm/M48/runs/_census_%s_%d.ms' % (A.core, os.getpid())
for v in range(A.lo, hi + 1):
    ps, od = specialise(polys, order, {A.par: v})
    if any(all(not any(m) for m in d) for d in ps):
        nunit += 1
        continue
    g = tuple(1 if n in rest else 0 for n in od)
    msolve.write_input(src, ps, p, variables=od, guards=[{g: 1}] if any(g) else [])
    run = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=A.threads)
    ans = run.answer
    if not ans.ok:
        noans.append(v); print('NOANS', A.par, v, ans.reason, flush=True)
    elif ans.is_unit:
        nunit += 1
    else:
        try:
            vd = ans.vdim()
        except Exception:
            vd = 'error'
        hits.append((v, vd)); print('HIT', A.par, '=', v, 'vdim', vd, [str(b)[:60] for b in ans.basis[:8]], flush=True)
for f in (src, src + '.out'):
    if os.path.exists(f):
        os.remove(f)
summ = dict(core=A.core, p=p, par=A.par, set=A.set, range=[A.lo, hi], unit=nunit, hits=hits, noans=noans,
            seconds=round(time.time() - t0, 1))
print('CENSUS', json.dumps(summ), flush=True)
open('swarm/M48/runs/census_%s.txt' % A.core, 'a').write(json.dumps(summ) + '\n')
