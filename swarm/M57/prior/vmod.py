"""Mod-p check of the bivariate certificate identity on ALL rows (x-monomials) of the support system:
sum_{i,m,e: m+e=mu} N_{i,m}(h,g) f_{i,e}(h,g) = D(h,g) [mu = 0].  usage: vmod.py CERT.npz"""
import sys, json, time, numpy as np
from fractions import Fraction
from flint import nmod_mpoly_ctx
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53'); import cert_line as cl
T0 = time.time()
Z = np.load(sys.argv[1]); P = int(Z['P']); D = Z['D']; N = Z['N']; nzu = list(Z['nzu']); piv = Z['piv']
ctx = nmod_mpoly_ctx.get(('h', 'g'), P, 'lex')
def mk(A):
    return ctx.from_dict({(int(a), int(b)): int(A[a, b]) for a, b in np.argwhere(A != 0)})
plane = json.load(open('/home/d92/Code/mhd/swarm/M53/runs/planeB_Q.json'))
polys = []
for r in plane['rows']:
    d = {}
    for es, c in r['terms'].items():
        e = tuple(map(int, es.split(',')))
        d.setdefault(e[2:] + (0,), {})[(e[0], e[1])] = cl.mod_coef(Fraction(c), P)
    polys.append(d)
G = {}
for es, c in plane['guard'].items():
    e = tuple(map(int, es.split(',')))
    G.setdefault(e[2:] + (1,), {})[(e[0], e[1])] = cl.mod_coef(Fraction(c), P)
G[(0,) * 6] = {(0, 0): P - 1}
polys.append(G)
fpoly = [{e: ctx.from_dict(bp) for e, bp in F.items()} for F in polys]
acc = {}
nterm = 0
for k, j in enumerate(nzu):
    i = int(piv[j][0]); m = tuple(int(x) for x in piv[j][1:])
    Nij = mk(N[:, :, k]); nterm += len(Nij)
    for e, f in fpoly[i].items():
        mu = tuple(a + b for a, b in zip(m, e))
        acc[mu] = acc.get(mu, ctx.from_dict({})) + Nij * f
Dp = mk(D)
bad = 0
for mu, v in acc.items():
    target = Dp if mu == (0,) * 6 else ctx.from_dict({})
    if v != target:
        bad += 1
print('rows (x-monomials) reached', len(acc), 'numerator terms', nterm, 'rows failing', bad, '%.1f s' % (time.time() - T0))
print('constant row present:', (0,) * 6 in acc, '; D terms', len(Dp))
# fault: change one numerator coefficient by 1
k0 = 3; a, b = map(int, np.argwhere(N[:, :, k0] != 0)[7])
N2 = N[:, :, k0].copy(); N2[a, b] = (N2[a, b] + 1) % P
j = nzu[k0]; i = int(piv[j][0]); m = tuple(int(x) for x in piv[j][1:])
diff = mk(N2) - mk(N[:, :, k0])
fails = sum(1 for e, f in fpoly[i].items() if not (diff * f).is_zero())
print('fault (+1 on one coefficient of numerator %d): rows changed %d' % (k0, fails))
