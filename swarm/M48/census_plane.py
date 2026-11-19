"""M48: census of the (h, s, g1)-symbolic core over F_p^2: every (h, s) with h s != 0, g1 free (guard g1 != 0), jets over
the algebraic closure.  One msolve run per point (0.1-0.4 s).  A HIT is a point (h, s) of F_p^2 over which the core has
a solution with g1 != 0 (a stage-L jet with strain s != 0).

Last updated 2026-11-19 04:30 by M48 (Claude Fable 5.2)

usage: swarm/sw run M48 swarm/M48/census_plane.py --core <tag> [--srange 1:100] [--hrange 1:100] [--workers 3]
Appends one JSON line per s-row to runs/plane_<core>.txt (resumable: rows already present are skipped).
"""
import argparse, json, os, pickle, sys, time
from multiprocessing import Pool
sys.path.insert(0, 'swarm/M48')
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--core', required=True)
ap.add_argument('--srange', default='')
ap.add_argument('--hrange', default='')
ap.add_argument('--workers', type=int, default=3)
ap.add_argument('--timeout', type=float, default=120)
A = ap.parse_args()
D = pickle.load(open('swarm/M48/cache/%s.out' % A.core, 'rb'))
p, order, pars, polys = D['p'], list(D['order']), list(D['pars']), D['polys']
assert 'h' in pars and 's' in pars and 'g1' in pars
OUT = 'swarm/M48/runs/plane_%s.txt' % A.core


def rng(txt):
    if not txt:
        return 1, p - 1
    a, b = txt.split(':')
    return int(a), int(b)


def specialise(polys, order, name, v):
    i = order.index(name)
    pw = {}
    out = []
    for d in polys:
        e = {}
        for m, c in d.items():
            k = m[i]
            if k:
                if k not in pw:
                    pw[k] = pow(v, k, p)
                c = c * pw[k] % p
            mm = m[:i] + m[i + 1:]
            e[mm] = (e.get(mm, 0) + c) % p
        e = {m: c for m, c in e.items() if c}
        if e:
            out.append(e)
    return out, order[:i] + order[i + 1:]


def row(s):
    t0 = time.time()
    ps, od = specialise(polys, order, 's', s)
    hlo, hhi = rng(A.hrange)
    hits, noans, nunit = [], [], 0
    src = 'swarm/M48/runs/_plane_%s_%d.ms' % (A.core, os.getpid())
    for h in range(hlo, hhi + 1):
        ph, oh = specialise(ps, od, 'h', h)
        if any(all(not any(m) for m in d) for d in ph):
            nunit += 1
            continue
        g = tuple(1 if n == 'g1' else 0 for n in oh)
        msolve.write_input(src, ph, p, variables=oh, guards=[{g: 1}])
        ans = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=1).answer
        if not ans.ok:
            noans.append(h)
        elif ans.is_unit:
            nunit += 1
        else:
            try:
                vd = ans.vdim()
            except Exception:
                vd = 'error'
            hits.append([h, vd, [str(b)[:40] for b in ans.basis[:6]]])
    for f in (src, src + '.out'):
        if os.path.exists(f):
            os.remove(f)
    return dict(s=s, p=p, hrange=[hlo, hhi], unit=nunit, hits=hits, noans=noans, seconds=round(time.time() - t0, 1))


if __name__ == '__main__':
    slo, shi = rng(A.srange)
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT):
            try:
                done.add(json.loads(line)['s'])
            except Exception:
                pass
    todo = [s for s in range(slo, shi + 1) if s not in done]
    t0 = time.time()
    nh = 0
    with Pool(A.workers) as pool:
        for r in pool.imap_unordered(row, todo):
            open(OUT, 'a').write(json.dumps(r) + '\n')
            nh += len(r['hits'])
            if r['hits'] or r['noans']:
                print('ROW s=%d hits %s noans %s' % (r['s'], [(h, v) for h, v, _ in r['hits']], r['noans']), flush=True)
    print('PLANE', json.dumps(dict(core=A.core, p=p, rows=len(todo), hits=nh, seconds=round(time.time() - t0, 1))), flush=True)
