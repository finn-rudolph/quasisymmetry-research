"""M107 prior-art check: one boundary unit of the lift of (AX0)(i) with ALL parameters symbolic, modulo p.
Last updated 2026-11-26 22:40 by the prior-art check of M107 (Claude Opus 5.5)

Adapted from swarm/M93/prior/unitedge.py and unit3.py (M93's prior-art check) to model J's core (core107.py).

usage: swarm/sw run M107 swarm/M107/prior/unit107.py CORE.pkl --edge h|s|g1 --k K [--wk 1,1,1] [--gw 1]
       swarm/sw run M107 swarm/M107/prior/unit107.py CORE.pkl --xinf 4,1,2 --chart 2 --k K [--gw 1]
  --edge: theta = that parameter (a ring variable), the other two parameters ring variables with the guard
          zg * (their product) - 1; the unit at the edge theta = 0 at finite core coordinates over the whole torus of
          the other two.
  --xinf: the weighted closure P(1; w) of the fibre (parameters weight 0, ring variables, guard zg h s g1 - 1);
          chart --chart (index of the unknown set to 1), tau the homogenising variable, theta = tau.
  Both add theta^(K+1): the ideal of K84's (T1f) certificate D theta^K in Ibar + theta^(K+1). msolve's DRL basis
  (unknowns Kummer-weighted by --wk, guard by --gw: free extensions), its size and cost; Singular: does theta^K
  reduce to 0 (D = 1, (T1f) over the whole torus) and is the basis (1) (the chart is empty over the torus)?
A measurement for the prior-art check (CLAIM level, one prime, one engine pair).
"""
import sys, os, pickle, argparse, time
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--edge', default=''); ap.add_argument('--xinf', default='')
ap.add_argument('--chart', type=int, default=0); ap.add_argument('--k', type=int, required=True)
ap.add_argument('--wk', default='1,1,1'); ap.add_argument('--gw', type=int, default=1)
ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--cores', default='4-7'); ap.add_argument('--mem', type=float, default=2.0)
ap.add_argument('--out', default='swarm/M107/scratch/unit')
ap.add_argument('--write-only', type=int, default=0)
A = ap.parse_args()
t0 = time.time()
os.makedirs(A.out, exist_ok=True)
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params']); assert pars == ['h', 's', 'g1']
unk = [n for n in names if n not in pars]; nu = len(unk)
iu = [names.index(n) for n in unk]; ip = [names.index(q) for q in pars]
wk = [int(x) for x in A.wk.split(',')]
polys = []
if A.edge:
    ths = A.edge.split(',')                 # theta = the product of these parameters (a corner if several)
    oth = [q for q in pars if q not in ths]
    V = unk + oth + ['zg'] + ths
    io = [names.index(q) for q in oth]; it = [names.index(q) for q in ths]
    for P in D['polys']:
        out = {}
        for m, c in P.items():
            key = tuple(m[i] * wk[j] for j, i in enumerate(iu)) + tuple(m[i] for i in io) + (0,) + tuple(m[i] for i in it)
            out[key] = (out.get(key, 0) + int(c)) % p
        out = {k_: v for k_, v in out.items() if v}
        if out:
            polys.append(out)
    z = (0,) * nu
    zt = (0,) * len(ths)
    polys.append({z + (1,) * len(oth) + (A.gw,) + zt: 1, z + (0,) * len(oth) + (0,) + zt: p - 1})  # zg^gw * (others) - 1
    polys.append({z + (0,) * len(oth) + (0,) + (A.k + 1,) * len(ths): 1})                          # theta^(k+1)
    tag = 'edge_%s_k%d_w%s_g%d' % ('x'.join(ths), A.k, A.wk.replace(',', ''), A.gw)
    thv = '*'.join(ths)
    if len(ths) > 1:
        thv = '(%s)' % thv
else:
    w = [int(x) for x in A.xinf.split(',')]
    c = A.chart
    others = [j for j in range(nu) if j != c]
    V = ['tau'] + ['y_' + unk[j] for j in others] + pars + ['zg']
    for P in D['polys']:
        Dg = max(sum(w[j] * m[iu[j]] for j in range(nu)) for m in P)
        out = {}
        for m, cc in P.items():
            wd = sum(w[j] * m[iu[j]] for j in range(nu))
            key = (Dg - wd,) + tuple(m[iu[j]] * wk[j] for j in others) + tuple(m[i] for i in ip) + (0,)
            out[key] = (out.get(key, 0) + int(cc)) % p
        out = {k_: v for k_, v in out.items() if v}
        if out:
            polys.append(out)
    z = (0,) * (1 + len(others))
    polys.append({z + (1, 1, 1, A.gw): 1, z + (0, 0, 0, 0): p - 1})       # zg^gw h s g1 - 1
    polys.append({(A.k + 1,) + (0,) * (len(V) - 1): 1})
    tag = 'xinf_w%s_c%d_k%d_w%s_g%d' % (A.xinf.replace(',', ''), c, A.k, A.wk.replace(',', ''), A.gw)
    thv = 'tau'
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, polys, p, V, keep_unused=True)
print('%s: %d polys in %s; theta = %s, + theta^%d; Kummer %s, guard weight %d; input sha256 %s' % (
    tag, len(polys), V, thv, A.k + 1, wk, A.gw, info.sha256), flush=True)
if A.write_only:
    sys.exit(0)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
print('DRL basis: %s' % run.summary(), flush=True)
try:
    unit = run.answer.is_unit
except msolve.NoAnswerError as e:
    print('NO ANSWER (%s): unfinished, not a result' % e, flush=True)
    sys.exit(3)
if unit:
    print('the ideal is (1): nothing of this chart / edge over the torus (the unit is empty)', flush=True)
    sys.exit(0)
G = list(run.answer.basis)
print('%d basis elements, %d characters' % (len(G), sum(len(g) for g in G)), flush=True)
sc = ['ring r = %d, (%s), dp; short = 0;' % (p, ','.join(V)), 'ideal G = ' + ',\n'.join(G) + ';',
      'attrib(G, "isSB", 1);', singular.emit('red', 'reduce(%s^%d, G) == 0' % (thv, A.k)),
      'int kk; int k0 = -1; for (kk = 1; kk <= %d; kk++) { if (reduce(%s^kk, G) == 0) { k0 = kk; break; } }' % (A.k, thv),
      singular.emit('k0', 'k0'), singular.emit('dimG', 'dim(G)')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if not r.ok:
    print('Singular NOT OK (%s) %s' % (r.reason, r.summary()), flush=True); sys.exit(3)
v = r.values
print('theta^%d reduces to 0 (T1f with D = 1 over the torus): %s; least such k: %s; dim of the ideal: %s; %s' % (
    A.k, v['red'], v['k0'], v['dimG'], r.summary()), flush=True)
print('done %.1f s' % (time.time() - t0), flush=True)
