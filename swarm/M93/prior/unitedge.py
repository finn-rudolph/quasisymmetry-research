"""M93 prior-art check: one parameter-edge unit of the three-parameter lift (finite core coordinates), modulo p.

usage: swarm/sw run M93 swarm/M93/prior/unitedge.py CORE3.pkl --edge h0|g0|s0 --k K [--wk 3,2,4,3,5] [--timeout S]
       [--mem G]
  CORE3.pkl: M60's three-parameter stage-11 core (M88's gen3.sh). theta = the edge parameter (a ring variable), the
  other two parameters ring variables with the guard zg * (their product) - 1, and theta^(K+1) added: the ideal of
  K84's (T1f) certificate D theta^K in Ibar + theta^(K+1) at every point of the edge theta = 0 at finite core
  coordinates, over the whole torus of the other two parameters. msolve's DRL basis (Kummer substitution of the
  unknowns, a free extension), its size and cost; then Singular: does theta^K reduce to 0 (D = 1)?
A measurement for the prior-art check (CLAIM level, one prime, one engine pair).
"""
import sys, os, pickle, argparse, time, gc
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--edge', required=True); ap.add_argument('--k', type=int, required=True)
ap.add_argument('--wk', default='3,2,4,3,5'); ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--cores', default='0-3'); ap.add_argument('--mem', type=float, default=2.0)
ap.add_argument('--out', default=os.environ.get('M93_SCR', '/tmp'))
ap.add_argument('--write-only', type=int, default=0, help='write the msolve input (and print its sha256) only: for a cluster run')
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params']); assert pars == ['t', 'u', 'v']
unk = [n for n in names if n not in pars]; nu = len(unk)
iu = [names.index(n) for n in unk]
th = {'h0': 't', 'g0': 'u', 's0': 'v'}[A.edge]
oth = [q for q in pars if q != th]
wk = [int(x) for x in A.wk.split(',')]
V = unk + oth + ['zg', th]                           # theta last
io = [names.index(q) for q in oth]; ith = names.index(th)
polys = []
for P in D['polys']:
    out = {}
    for m, c in P.items():
        e = tuple(m[iu[i]] * wk[i] for i in range(nu)) + tuple(m[i] for i in io) + (0, m[ith])
        out[e] = (out.get(e, 0) + int(c)) % p
    out = {k_: v for k_, v in out.items() if v}
    if out:
        polys.append(out)
del D; gc.collect()
z = (0,) * nu
polys.append({z + (1, 1, 1, 0): 1, z + (0, 0, 0, 0): p - 1})        # zg * (other two parameters) - 1
polys.append({z + (0, 0, 0, A.k + 1): 1})                           # theta^(K+1)
tag = 'unitedge_%s_k%d' % (A.edge, A.k)
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, polys, p, V, keep_unused=True)
npolys = len(polys); del polys; gc.collect()
print('3-parameter core, edge %s = 0 at finite core coordinates, theta = %s, + theta^%d, guard zg %s - 1, Kummer %s: '
      '%d polys in %s; input sha256 %s (%d bytes)' % (A.edge, A.edge, A.k + 1, '*'.join(oth), wk, npolys, V,
                                                      info.sha256[:16], info.nbytes), flush=True)
if A.write_only:
    print('WROTE %s sha256 %s' % (path, info.sha256), flush=True); sys.exit(0)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
print('DRL basis: %s' % run.summary(), flush=True)
try:
    unit = run.answer.is_unit
except msolve.NoAnswerError as e:
    print('  NO ANSWER (%s): unfinished, not a result' % e, flush=True); sys.exit(3)
if unit:
    print('  (1): the edge carries nothing at finite core coordinates', flush=True); sys.exit(0)
B = list(run.answer.basis)
lens = sorted(len(b) for b in B)
print('  %d elements, %d characters, longest %d characters' % (len(B), sum(lens), lens[-1]), flush=True)
sc = ['ring r = %d, (%s), dp; short = 0;' % (p, ','.join(V)), 'ideal G = ' + ',\n'.join(B) + ';',
      'attrib(G, "isSB", 1);', singular.emit('red', 'reduce(%s^%d, G) == 0' % (th, A.k)), singular.emit('dimG', 'dim(G)')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if r.ok:
    v = r.values
    print('  %s^%d in Ibar + %s^%d: %s (1 = yes: (T1f) with D = 1 on the whole edge); dim %s; %s' % (
        A.edge, A.k, A.edge, A.k + 1, v['red'], v['dimG'], r.summary()), flush=True)
else:
    print('  Singular NOT OK (%s) %s' % (r.reason, r.summary()), flush=True)
print('done in %.1f s' % (time.time() - t0), flush=True)
