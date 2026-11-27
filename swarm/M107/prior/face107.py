"""M107 prior-art check: the core of (AX0)(i) on a guard face or corner at finite core coordinates, modulo p.
Last updated 2026-11-26 22:55 by the prior-art check of M107 (Claude Opus 5.5)

usage: swarm/sw run M107 swarm/M107/prior/face107.py CORE.pkl --zero h,s [--inv g1] [--wk 3,2,4] [--gw 4]
  The listed parameters are set to 0 in the mod-p core (core107.py), the others stay ring variables; the parameters
  in --inv are inverted (guard zg^gw * product - 1; none if empty). msolve -g 2 (exact) on the Kummer-weighted
  unknowns, then Singular: the dimension of the zero set (on the Kummer cover: same dimension). UNIT means no point
  of V(core mod p) on that face or corner at finite core coordinates (with the --inv parameters non-zero): nothing
  can reduce there from characteristic 0 with integral core coordinates (M83 Sec. 6 (iii), "empty corners cost
  nothing").
A measurement for the prior-art check (CLAIM level, one prime, one engine pair).
"""
import sys, os, pickle, argparse, time
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--zero', required=True); ap.add_argument('--inv', default='')
ap.add_argument('--wk', default='3,2,4'); ap.add_argument('--gw', type=int, default=4)
ap.add_argument('--timeout', type=float, default=300); ap.add_argument('--cores', default='4-7')
ap.add_argument('--mem', type=float, default=2.0); ap.add_argument('--out', default='swarm/M107/scratch/face')
A = ap.parse_args()
t0 = time.time()
os.makedirs(A.out, exist_ok=True)
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params'])
unk = [n for n in names if n not in pars]
zero = [x for x in A.zero.split(',') if x]; inv = [x for x in A.inv.split(',') if x]
keep = [q for q in pars if q not in zero]
V = unk + keep + (['zg'] if inv else [])
wk = [int(x) for x in A.wk.split(',')]
iu = [names.index(n) for n in unk]; ik = [names.index(q) for q in keep]; iz = [names.index(q) for q in zero]
polys = []
for P in D['polys']:
    out = {}
    for m, c in P.items():
        if any(m[i] for i in iz):
            continue
        key = tuple(m[i] * wk[j] for j, i in enumerate(iu)) + tuple(m[i] for i in ik) + ((0,) if inv else ())
        out[key] = (out.get(key, 0) + int(c)) % p
    out = {k_: v for k_, v in out.items() if v}
    if out:
        polys.append(out)
if inv:
    z = (0,) * len(unk)
    polys.append({z + tuple(1 if q in inv else 0 for q in keep) + (A.gw,): 1, z + (0,) * len(keep) + (0,): p - 1})
const = [P for P in polys if list(P.keys()) == [(0,) * len(V)]]
tag = 'face_%s_inv%s' % ('_'.join(zero), '_'.join(inv) or 'none')
if const:
    print('%s: a row is a non-zero constant on the face: UNIT trivially' % tag); sys.exit(0)
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, polys, p, V, keep_unused=True)
print('%s: %d polys in %s; input sha256 %s' % (tag, len(polys), V, info.sha256[:16]), flush=True)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
print('DRL basis: %s' % run.summary(), flush=True)
try:
    unit = run.answer.is_unit
except msolve.NoAnswerError as e:
    print('NO ANSWER (%s): unfinished' % e); sys.exit(3)
if unit:
    print('UNIT: nothing on this face / corner at finite core coordinates'); sys.exit(0)
G = list(run.answer.basis)
sc = ['ring r = %d, (%s), dp;' % (p, ','.join(V)), 'ideal G = ' + ',\n'.join(G) + ';', 'attrib(G, "isSB", 1);',
      singular.emit('dim', 'dim(G)')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
print('%d basis elements; dimension %s (variables %s; zg counts if present); %s' % (
    len(G), r.values.get('dim') if r.ok else '?', V, r.summary()), flush=True)
