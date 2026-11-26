"""M93 prior-art check: the size of one boundary unit of the three-parameter lift, modulo p.

usage: swarm/sw run M93 swarm/M93/prior/unit3.py CORE3.pkl --w 2,1,3,2,2 --chart j --k K [--wk 3,2,4,3,5]
       [--timeout S] [--mem G]
  CORE3.pkl: M60's three-parameter stage-11 core (core60.py with (h0, g0, s0) = (t, u, v); M88's gen3.sh).
  The unit: chart x_j = 1 of the weighted closure P(1, w) of the fibres, tau the homogenising variable, (t, u, v) ring
  variables, guard zg * t u v - 1, and tau^(K+1) added: Jbar + tau^(K+1), the ideal in which K84's (T1f) certificate
  D(t, u, v) tau^K in Jbar + tau^(K+1) is computed (Lemma C'). msolve's DRL basis of it (after the Kummer substitution
  x_i -> x_i^(wk_i) of the chart's unknowns, a free extension), its size and cost; then, in Singular, whether
  tau^K reduces to 0 modulo it (D = 1: (T1f) with k = K on the whole torus of parameters).
  The (T2f) basis over Q (Lemma G'') is the same ideal with tau^K in place of tau^(K+1), over Q: its cost is about
  this run's times the number of primes a reconstruction needs.
A measurement for the prior-art check (CLAIM level, one prime, one engine pair).
"""
import sys, os, pickle, argparse, time
from qslib import msolve, singular

ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('--w', default='2,1,3,2,2'); ap.add_argument('--chart', type=int, required=True)
ap.add_argument('--k', type=int, required=True); ap.add_argument('--wk', default='3,2,4,3,5')
ap.add_argument('--timeout', type=float, default=900); ap.add_argument('--cores', default='0-3')
ap.add_argument('--mem', type=float, default=2.0); ap.add_argument('--out', default=os.environ.get('M93_SCR', '/tmp'))
ap.add_argument('--write-only', type=int, default=0, help='write the msolve input (and print its sha256) only: for a cluster run')
ap.add_argument('--fixh0', default='', help='fix h0 to this integer: the plane h0 = c instead of all three parameters')
A = ap.parse_args()
t0 = time.time()
D = pickle.load(open(A.core, 'rb'))
p = D['p']; names = list(D['names']); pars = list(D['params']); assert pars == ['t', 'u', 'v']
unk = [n for n in names if n not in pars]; nu = len(unk)
iu = [names.index(n) for n in unk]; ip = [names.index(q) for q in pars]
w = [int(x) for x in A.w.split(',')]; wk = [int(x) for x in A.wk.split(',')]
j = A.chart; rest = [i for i in range(nu) if i != j]
fix = int(A.fixh0) % p if A.fixh0 else None
pk = ['u', 'v'] if fix is not None else ['t', 'u', 'v']
V = [unk[i] for i in rest] + pk + ['zg', 'tau']
ipk = [names.index(q) for q in pk]; it_ = names.index('t')
polys = []
for P in D['polys']:
    Dg = max(sum(w[i] * m[iu[i]] for i in range(nu)) for m in P)
    out = {}
    for m, c in P.items():
        x = [m[i] for i in iu]
        e = tuple(x[i] * wk[i] for i in rest) + tuple(m[i] for i in ipk) + (0, Dg - sum(w[i] * x[i] for i in range(nu)))
        cc = int(c) if fix is None else int(c) * pow(fix, m[it_], p) % p
        out[e] = (out.get(e, 0) + cc) % p
    out = {k_: v for k_, v in out.items() if v}
    if out:
        polys.append(out)
del D
import gc; gc.collect()
z = (0,) * len(rest)
zp = (0,) * len(pk)
polys.append({z + (1,) * len(pk) + (1, 0): 1, z + zp + (0, 0): p - 1})      # zg t u v - 1 (zg u v - 1 on h0 = c)
polys.append({z + zp + (0, A.k + 1): 1})                                    # tau^(K+1)
tag = 'unit3_w%s_%s_k%d%s' % (A.w.replace(',', ''), unk[j], A.k, ('_h%s' % A.fixh0) if A.fixh0 else '')
path = os.path.join(A.out, tag + '.ms')
info = msolve.write_input(path, polys, p, V, keep_unused=True)
npolys = len(polys); del polys; gc.collect()
print('%s, P(1, w), w = %s, chart %s = 1, + tau^%d, guard zg (h0) g0 s0 - 1, Kummer %s: %d polys in %s; '
      'input sha256 %s (%d bytes)' % ('3-parameter core' if fix is None else 'plane h0 = %s of the 3-parameter core' % A.fixh0,
                                       w, unk[j], A.k + 1, wk, npolys, V, info.sha256[:16], info.nbytes), flush=True)
if A.write_only:
    print('WROTE %s sha256 %s' % (path, info.sha256), flush=True); sys.exit(0)
run = msolve.run_msolve(path, timeout=A.timeout, mode='g2', threads=4, cores=A.cores, max_rss_gb=A.mem)
print('DRL basis: %s' % run.summary(), flush=True)
try:
    unit = run.answer.is_unit
except msolve.NoAnswerError as e:
    print('  NO ANSWER (%s): unfinished, not a result' % e, flush=True); sys.exit(3)
if unit:
    print('  (1): the chart carries no boundary over the torus of parameters', flush=True); sys.exit(0)
B = list(run.answer.basis)
lens = sorted(len(b) for b in B)
print('  %d elements, %d characters, longest %d characters' % (len(B), sum(lens), lens[-1]), flush=True)
sc = ['ring r = %d, (%s), dp; short = 0;' % (p, ','.join(V)), 'ideal G = ' + ',\n'.join(B) + ';',
      'attrib(G, "isSB", 1);', singular.emit('red', 'reduce(tau^%d, G) == 0' % A.k),
      singular.emit('dimG', 'dim(G)')]
r = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem, cores=A.cores)
if r.ok:
    v = r.values
    print('  tau^%d in Jbar + tau^%d: %s (1 = yes: (T1f) with D = 1 on the whole parameter torus); dim %s; %s' % (
        A.k, A.k + 1, v['red'], v['dimG'], r.summary()), flush=True)
else:
    print('  Singular NOT OK (%s) %s' % (r.reason, r.summary()), flush=True)
print('done in %.1f s' % (time.time() - t0), flush=True)
