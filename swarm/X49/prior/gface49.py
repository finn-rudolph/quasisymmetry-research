"""X49 prior-art check: the g1 = 0 face of M48's model-J core near X47's sheet z = w - h^3 s = 0, mod 65521.
Last updated 2026-11-27 11:48 by the prior-art check of X49 (Claude Opus 5.5)

usage: swarm/sw run X49 swarm/X49/prior/gface49.py swarm/X47/scratch/corep.pkl [timeout_s]
K0 = (rows at g1 = 0) + (zg h s - 1) in F_p[x, z, w, h, s, zg] (the first g1-adic graded piece of the thick ideal
I + g1^3). Singular: dim K0; the colon C = K0 : (z, W) with W = w - h^3 s (C = 1 at points of the sheet where the
face is the reduced sheet; C != 1 where the face is thicker than the sheet or has other components); the eliminant
of C to (h, s) and its factors. CLAIM level (one prime, one engine), a measurement for the prior-art check.
"""
import sys, pickle
from qslib import singular

D = pickle.load(open(sys.argv[1], 'rb'))
tmo = float(sys.argv[2]) if len(sys.argv) > 2 else 900
p = D['p']; names = list(D['names']); assert names == ['k3v1', 'k3v3', 'k4v4', 'h', 's', 'g1'], names
V = ['x', 'z', 'w', 'h', 's', 'zg']


def poly(P):
    terms = []
    for m, c in P.items():
        if m[5] != 0:
            continue                       # g1 = 0
        c = int(c) % p
        if not c:
            continue
        mon = '*'.join('%s^%d' % (V[j], m[j]) for j in range(5) if m[j])
        terms.append('%d%s' % (c, ('*' + mon) if mon else ''))
    return '+'.join(terms) if terms else '0'


rows = [poly(P) for P in D['polys']]
nz = [r for r in rows if r != '0']
print('rows at g1 = 0: %d nonzero of %d' % (len(nz), len(rows)), flush=True)
sc = ['ring r = %d, (x,z,w,h,s,zg), dp; option(redSB); short = 0;' % p,
      'ideal K0 = ' + ',\n'.join(nz) + ', zg*h*s-1;',
      'K0 = std(K0);', singular.emit('dimK0', 'dim(K0)'), singular.emit('sizeK0', 'size(K0)'),
      'poly W = w - h^3*s;',
      singular.emit('sheet_in_rad', 'size(reduce(ideal(z^8, W^8), K0))'),
      'ideal C = std(quotient(K0, ideal(z, W)));', singular.emit('dimC', 'dim(C)'), singular.emit('sizeC', 'size(C)'),
      'ideal E = eliminate(C, x*z*w*zg);', singular.emit('sizeE', 'size(E)'),
      'int i; string fs = ""; for (i = 1; i <= size(E); i++) { list L = factorize(E[i]); int j; '
      'for (j = 1; j <= size(L[1]); j++) { fs = fs + "[" + string(i) + "] " + string(L[1][j]) + " ^" + string(L[2][j]) + "; "; } kill L; kill j; }',
      singular.emit('Efactors', 'fs'),
      'ideal Cs = std(C + ideal(z, W));', singular.emit('dimCsheet', 'dim(Cs)'),
      'ideal Es = eliminate(Cs, x*z*w*zg);',
      'string gs = ""; for (i = 1; i <= size(Es); i++) { list L2 = factorize(Es[i]); int j2; '
      'for (j2 = 1; j2 <= size(L2[1]); j2++) { gs = gs + "[" + string(i) + "] " + string(L2[1][j2]) + " ^" + string(L2[2][j2]) + "; "; } kill L2; kill j2; }',
      singular.emit('Esheet_factors', 'gs')]
r = singular.run('\n'.join(sc), timeout=tmo, max_rss_gb=2.5, cores='4-7')
print(r.summary(), flush=True)
if not r.ok:
    print('Singular NOT OK: %s (unfinished, not a result)' % r.reason); sys.exit(3)
for k, v in r.values.items():
    print('%s: %s' % (k, v[:3000]))
