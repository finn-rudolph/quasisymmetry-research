"""X69 brief: restrict a three-parameter core60 pickle (params t = h0, u = g0, v = s0) to a line or plane through the
origin, mod p.  line A:B:C -> (h0, g0, s0) = x (A, B, C), new parameter named t;  plane A:B:C:D:E:F ->
(h0, g0, s0) = (A x + B y, C x + D y, E x + F y), new parameters t = x, u = y.  Writes a pickle in core60's format
(names = unknowns + new params, polys as {exponents: int}).
usage: restrict.py CORE.pkl SPEC OUT.pkl"""
import sys, pickle
from flint import nmod_mpoly_ctx
C = pickle.load(open(sys.argv[1], 'rb')); spec = [int(x) for x in sys.argv[2].split(':')]; out = sys.argv[3]
P = C['p']; names = C['names']; params = C['params']
unk = [x for x in names if x not in params]
newp = ['t'] if len(spec) == 3 else ['t', 'u']
N2 = unk + newp
R1 = nmod_mpoly_ctx.get(names, P, 'degrevlex'); R2 = nmod_mpoly_ctx.get(N2, P, 'degrevlex')
g2 = dict(zip(N2, R2.gens()))
img = []
for x in names:
    if x in unk:
        img.append(g2[x])
    else:
        i = params.index(x)
        if len(spec) == 3:
            img.append(spec[i] * g2['t'])
        else:
            img.append(spec[2 * i] * g2['t'] + spec[2 * i + 1] * g2['u'])
polys = []
for d in C['polys']:
    f = R1.from_dict({tuple(e): c % P for e, c in d.items()})
    h = f.compose(*img, ctx=R2)
    if h != 0:
        polys.append({tuple(e): int(c) for e, c in h.to_dict().items()})
D = dict(C); D['names'] = N2; D['params'] = newp; D['polys'] = polys
D['meta'] = dict(C.get('meta', {})); D['meta']['restricted'] = sys.argv[2]
pickle.dump(D, open(out, 'wb'))
print('restricted to %s: %d polys in %s' % (sys.argv[2], len(polys), N2))
