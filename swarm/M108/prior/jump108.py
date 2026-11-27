"""M108 prior-art check: the order-jump locus of g1 on a line h = c, mod p.
Last updated 2026-11-27 10:05 by the prior-art check of M108 (Claude Opus 5.5)

usage: swarm/sw run M108 swarm/M108/prior/jump108.py CORE.pkl --h 3 [--p 65521] [--k 1,2,3,4] [--inf 1] [--zedge 0]
       [--timeout 900]

For the 17-row model-J core (CORE.pkl: the Q pickle of swarm/M107/prior/coreq107.py, sha256 a8059a6b...) on the line
h = c, reduced mod p, Singular computes for each k the generator E_k(s) of (I : g1^k) cap F_p[s] and, with --inf 1,
E_inf(s), the generator of (I + (1 - g1 u)) cap F_p[s] (the saturation by g1); with --zedge 1, E_z(s), the
generator of (I + (g1) + (1 - k3v3 u)) cap F_p[s] (the projection of the g1 = 0, k3v3 != 0 part of the fibres). E_k is the minimal common
denominator, over ALL cofactor supports, of a certificate E(s) g1^k in I on this line: every Cramer circuit with the
target g1^k (X47's D(3, s) for k = 2) is a multiple of E_k mod p. The factorisation of each E_k is printed (degrees
and multiplicities; small factors in full).
"""
import argparse, hashlib, os, pickle, sys, time
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument('core')
ap.add_argument('--h', type=int, default=3)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--k', default='1,2,3,4')
ap.add_argument('--inf', type=int, default=1)
ap.add_argument('--zedge', type=int, default=0)
ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--mem', type=float, default=2.6)
A = ap.parse_args()

src = open(A.core, 'rb').read()
ds = pickle.loads(src)
assert ds['names'] == ['k3v1', 'k3v3', 'k4v4', 'h', 's', 'g1']
p, c = A.p, A.h
rows = []
for d in ds['polys']:
    poly = {}
    for m, cf in d.items():
        x, z, w, h, s, g = map(int, m)
        key = (x, z, w, g, s)
        val = Fraction(*cf) * c ** h
        poly[key] = poly.get(key, 0) + val
    rows.append({k: v for k, v in poly.items() if v})
names = ['x', 'z', 'w', 'g', 's']
print('core sha256 %s  h = %d  p = %d' % (hashlib.sha256(src).hexdigest()[:16], c, p), flush=True)
ks = [int(t) for t in A.k.split(',') if t]
rows6 = [{k + (0,): v for k, v in f.items()} for f in rows]
sc = [singular.ring(p, names + ['u'], 'dp'), singular.ideal(rows6, names + ['u'], char=p),
      'option(redSB); int t0 = timer; ideal G = std(I);', singular.emit('dimI', 'dim(G)'),
      singular.emit('sizeG', 'size(G)'), singular.emit('tstd', 'timer - t0')]
for k in ks:
    sc += ['ideal Q%d = quotient(G, g^%d); ideal E%d = eliminate(Q%d, x*z*w*g*u);' % (k, k, k, k),
           singular.emit('E%d_size' % k, 'size(E%d)' % k),
           'poly e%d = E%d[1]; list F%d = factorize(e%d);' % (k, k, k, k),
           singular.emit('E%d_deg' % k, 'deg(e%d)' % k),
           ('string sfK = ""; int iK; for (iK = 1; iK <= size(FK[1]); iK++) { sfK = sfK + " [" + '
            'string(deg(FK[1][iK])) + "^" + string(FK[2][iK]) + "]"; '
            'if (deg(FK[1][iK]) <= 4) { sfK = sfK + "(" + string(FK[1][iK]) + ")"; } }').replace('K', str(k)),
           singular.emit('E%d_fac' % k, 'sf%d' % k), singular.emit('e%d' % k, 'e%d' % k), singular.emit('E%d_t' % k, 'timer - t0')]
if A.zedge:
    sc += ['ideal Z = I, g, 1 - z*u; ideal Ez = eliminate(Z, x*z*w*g*u); poly ez = Ez[1]; list Fz = factorize(ez);',
           'string sfz = ""; int iz; for (iz = 1; iz <= size(Fz[1]); iz++) { sfz = sfz + " [" + '
           'string(deg(Fz[1][iz])) + "^" + string(Fz[2][iz]) + "]"; '
           'if (deg(Fz[1][iz]) <= 4) { sfz = sfz + "(" + string(Fz[1][iz]) + ")"; } }',
           singular.emit('Ez_fac', 'sfz'), singular.emit('ez', 'ez'), singular.emit('Ez_t', 'timer - t0')]
if A.inf:
    sc += ['ideal R = I, 1 - g*u; ideal Einf = eliminate(R, x*z*w*g*u);',
           singular.emit('Einf_size', 'size(Einf)'), singular.emit('Einf', 'Einf'),
           singular.emit('Einf_t', 'timer - t0')]
t = time.time()
ans = singular.run('\n'.join(sc), timeout=A.timeout, max_rss_gb=A.mem)
print(ans.summary(), flush=True)
for key, val in ans.values.items():
    print('%s: %s' % (key, val if len(val) < 3000 else val[:3000] + ' ...'), flush=True)
if not ans.ok:
    print('UNFINISHED:', ans.reason, flush=True)
    raise SystemExit(3)
print('wall %.1f s' % (time.time() - t))
