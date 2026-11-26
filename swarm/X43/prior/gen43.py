# Last updated 2026-11-26 16:51 by the prior-art check X43 (Claude Opus 5.5)
"""X43 prior-art check: inputs for the cost test "does the guard weight (M104, K70) carry to the objects of the
one-prime route on the plane (R11 I65)?", all mod p from M83's chart-N plane rows (swarm/M83/scratch/plane_N10.ms,
written by swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10, sha256 ea0af13d...; regenerable with
swarm/sw run M83 swarm/M72/prior/chart72.py --spec plane --chart N --ratio 1 --stage 10 --p 65521 --out plane_N10).
  n1   : stratum (n) of M83's skeleton on the plane: the 23 rows on nr2 = 0 (ratio form), h0, g0 unknowns, guard
         zg h0 g0 (8h0 + g0) - 1 (M83's work/n1_plane.py, the same input; there unfinished at 4.2 GB after 19 min).
  unit : a boundary unit of M83's cover (toric spec as in swarm/M83/work/units.sh) as a family with (h0, g0) BOTH
         ring variables (or restricted to a line (h0, g0) = (a + b t, c + d t)): J_{k+1} = I + theta^(k+1) +
         (zg h0 g0 (8h0 + g0) - 1) [+ M83_EXTRA-style localisation h * theta^k], as in M83's work/t1cert.py, whose
         degrevlex basis with the parameters as variables is the first step of a (T1f) certificate.
  --w v=k,...: Kummer substitution v -> v^k before writing (sound for [1] and for ideal membership of polynomials in
         the original variables: K[y] is free over K[x]; fact 7ec0b7a5).
usage: gen43.py n1 PLANE.ms OUT.ms [--w ...]
       gen43.py unit PLANE.ms OUT.ms --spec SPEC --k K [--line a,b,c,d] [--extra h] [--w ...]"""
import argparse, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M83', 'work'))
from qslib import msolve
from chartlib import toric_setup, toric_transform

ap = argparse.ArgumentParser()
ap.add_argument('what', choices=['n1', 'unit']); ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--spec', default=''); ap.add_argument('--k', type=int, default=1)
ap.add_argument('--line', default=''); ap.add_argument('--extra', default=''); ap.add_argument('--w', default='')
a = ap.parse_args()
pi = msolve.parse_input(open(a.src).read(), a.src); assert pi.report.ok
P = pi.char; V0 = list(pi.variables); assert V0 == ['h0', 'g0', 'a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt'], V0
iz = V0.index('zt')
rows = []
for d in pi.polys:
    if any(e[iz] for e in d):
        continue
    rows.append(d)
assert len(rows) == 23

def lin_sub(polys, names, line):
    """(h0, g0) -> (a + b t, c + d t): names must start with ..., h0, g0 at the end; returns polys in names[:-2] + ['t']"""
    from flint import nmod_mpoly_ctx, Ordering
    A_, B_, C_, D_ = [int(x) % P for x in line.split(',')]
    ctx = nmod_mpoly_ctx.get(names[:-2] + ['t'], P, Ordering.degrevlex)
    gens = ctx.gens(); t = gens[-1]; n = len(names) - 2
    h = A_ + B_ * t; g = C_ + D_ * t
    out = []
    for d in polys:
        f = ctx.from_dict({})
        for e, c in d.items():
            m = ctx.from_dict({tuple(e[:n]) + (0,): int(c)})
            f += m * h ** e[n] * g ** e[n + 1]
        dd = {tuple(k): int(v) for k, v in f.to_dict().items() if int(v) % P}
        if dd:
            out.append(dd)
    return out, names[:-2] + ['t']

if a.what == 'n1':
    i2 = V0.index('nr2')
    keep = ['a2v', 'a3v', 's1v', 'nr3']
    names = keep + ['zg', 'h0', 'g0']
    polys = []
    for d in rows:
        r = {}
        for e, c in d.items():
            if e[i2]:
                continue
            key = tuple(e[V0.index(v)] for v in keep) + (0, e[0], e[1])
            r[key] = (r.get(key, 0) + int(c)) % P
        r = {k: v for k, v in r.items() if v}
        if r:
            polys.append(r)
    guard = {(0, 0, 0, 0, 1, 2, 1): 8, (0, 0, 0, 0, 1, 1, 2): 1, (0,) * 7: P - 1}
    polys.append(guard)
else:
    V, bd, A = toric_setup(a.spec)
    dspec = dict(item.split('=', 1) for item in a.spec.split(';'))
    tv = dspec['th'].split('*') if 'th' in dspec else bd
    jet = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']; ji = [V0.index(n) for n in jet]
    rr = []
    for d in rows:
        r = {}
        for e, c in d.items():
            key = ((e[0], e[1]), tuple(e[i] for i in ji))
            r[key] = (r.get(key, 0) + int(c)) % P
        rr.append({k: v for k, v in r.items() if v})
    T = toric_transform(rr, V, bd, A, a.k + 1, tv)
    aff = [v for v in V if v not in bd]
    names = aff + ['zg'] + bd + ['h0', 'g0']
    pos = {v: i for i, v in enumerate(names)}; nv = len(names)
    polys = []
    for r in T:
        d = {}
        for key, c in r.items():
            (ih, ig), u = key[0], key[1:]
            e = [0] * nv; e[pos['h0']] = ih; e[pos['g0']] = ig
            for j, v in enumerate(V): e[pos[v]] = u[j]
            d[tuple(e)] = (d.get(tuple(e), 0) + c) % P
        d = {k: v for k, v in d.items() if v}
        if d:
            polys.append(d)
    th = [0] * nv
    for b in tv: th[pos[b]] = a.k + 1
    polys.append({tuple(th): 1})
    g = {}
    for (ih, ig, c) in ((2, 1, 8), (1, 2, 1)):
        e = [0] * nv; e[pos['zg']] = 1; e[pos['h0']] = ih; e[pos['g0']] = ig; g[tuple(e)] = c
    g[(0,) * nv] = P - 1; polys.append(g)
    for h in [x for x in a.extra.split(';') if x]:
        hp = msolve.parse_polynomial(h, names)
        d = {}
        for e, c in hp.items():
            ee = list(e)
            for b in tv: ee[pos[b]] += a.k
            d[tuple(ee)] = int(c) % P
        polys.append(d)
if a.line:
    polys, names = lin_sub(polys, names, a.line)
if a.w:
    W = {kv.split('=')[0]: int(kv.split('=')[1]) for kv in a.w.split(',')}
    idx = {names.index(v): k for v, k in W.items()}
    polys = [{tuple(x * idx.get(i, 1) for i, x in enumerate(e)): c for e, c in d.items()} for d in polys]
info = msolve.write_input(a.out, polys, P, names)
import hashlib
print('GEN43 %s %s: %d polys, variables %s, %d bytes, sha256 %s' % (a.what, a.out, len(polys), ','.join(names), info.nbytes,
      hashlib.sha256(open(a.out, 'rb').read()).hexdigest()))
