"""M48: build the (AX0)(i) core of stage L in model J with g_1 a parameter (library: j48.py).

Last updated 2026-11-19 03:58 by M48 (Claude Fable 5.2)

usage: swarm/sw run M48 swarm/M48/core.py --stage 10 --h sym --s 1 --prime 65521 [--order top|small] [--tag name]
writes swarm/M48/cache/<tag>.out   (pickle, git-ignored: names, parameter names, guards, pivots, polys as dicts over
                                   the used variables)
       swarm/M48/runs/<tag>.json   (summary: raw sizes, pivots, guards, degrees and term counts of the core)
"""
import argparse, json, os, pickle, sys, time
sys.path.insert(0, 'swarm/M48')
import j48

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=10)
ap.add_argument('--h', default='sym')
ap.add_argument('--s', default='sym')
ap.add_argument('--prime', type=int, default=65521)
ap.add_argument('--order', default='top')
ap.add_argument('--tag', default='')
ap.add_argument('--maxterms', type=int, default=0)
ap.add_argument('--minlevel', type=int, default=0)   # eliminate only unknowns of level >= minlevel (partial core)
ap.add_argument('--skip', default='')               # unknowns never eliminated (comma-separated names)
ap.add_argument('--raw', type=int, default=0)          # 1: also store the raw system (cache/<tag>_raw.out)
A = ap.parse_args()
tag = A.tag or 'core_L%d_h%s_s%s_p%d_%s' % (A.stage, A.h.replace('/', 'o'), A.s.replace('/', 'o'), A.prime, A.order)
os.makedirs('swarm/M48/cache', exist_ok=True)
os.makedirs('swarm/M48/runs', exist_ok=True)
t0 = time.time()
C, names, eqs, par_idx, info = j48.build_raw(A.stage, A.h, A.s, A.prime)
print('RAW', json.dumps(info), 'active', j48.active(eqs, names), flush=True)
print('raw degrees', sorted(int(e.total_degree()) for e in eqs), 'terms', sorted(len(e) for e in eqs), flush=True)


def dump(path, eqs, extra):
    used = j48.active(eqs, names)
    pars = [names[j] for j in par_idx if names[j] in used]
    order = [n for n in used if n not in pars] + pars
    pickle.dump(dict(order=order, pars=pars, polys=j48.to_dicts(eqs, names, order), p=A.prime, **extra), open(path, 'wb'))
    return order, pars


if A.raw:
    dump('swarm/M48/cache/%s_raw.out' % tag, eqs, dict(info=info))
skip = [n for n in names if j48.lev_of(n) and j48.lev_of(n)[0] < A.minlevel] + [n for n in A.skip.split(',') if n]
core, pivots, guards, nonmono = j48.eliminate(eqs, C, names, par_idx, order=A.order, t0=t0, maxterms=A.maxterms or None,
                                              skip=skip)
order, pars = dump('swarm/M48/cache/%s.out' % tag, core, dict(info=info, pivots=pivots, guards=guards))
summ = dict(tag=tag, info=info, order=A.order, pivots=pivots, guards=guards, nonmonomial=nonmono,
            variables=order, parameters=pars, n=len(core),
            degrees=[int(f.total_degree()) for f in core], terms=[len(f) for f in core],
            seconds=round(time.time() - t0, 1), rss_mb=j48.rss_mb())
json.dump(summ, open('swarm/M48/runs/%s.json' % tag, 'w'), indent=1)
print('CORE', json.dumps({k: summ[k] for k in ('tag', 'guards', 'variables', 'parameters', 'n', 'degrees', 'terms',
                                                'seconds', 'rss_mb')}), flush=True)
for nm in nonmono:
    print('   non-monomial linear coefficient:', nm)
