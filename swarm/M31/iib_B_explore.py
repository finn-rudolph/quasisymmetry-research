"""Case B of (ii-b): the conic d := 12h^2 - 5hg - 2 = 0 in the chart g h (16h+g) != 0.  Singular: is
1 in (f_1..f_11, d, 1 - t n g h (16h+g))?"""
import pickle
from flint import fmpq_mpoly_ctx, fmpq, Ordering
d = pickle.load(open('swarm/M31/runs/iib_L9_elim.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
gen = dict(zip(names, ctx.gens()))
def mk(dd):
    return ctx.from_dict({m: fmpq(*[int(t) for t in (c.split('/') + ['1'])[:2]]) for m, c in dd.items()})
fs = []
for st, dd in d['polys']:
    q, r = divmod(mk(dd), gen['nr3']); assert r.is_zero()
    fs.append(q)
with open('swarm/M31/runs/iibB.sing', 'w') as fh:
    fh.write('ring r = 0, (tt, a4v, a3v, a2v, nr3, h0, g0), dp;\noption(redSB);\n')
    fh.write('ideal F = %s;\n' % ',\n'.join(str(f) for f in fs))
    fh.write('poly dl = 12*h0^2 - 5*h0*g0 - 2;\n')
    fh.write('ideal J = F, dl, 1 - tt*nr3*g0*h0*(16*h0+g0);\nideal G = std(J);\nprint("case B, target n: STD ="); G;\n')
    fh.write('ideal J2 = F, dl, 1 - tt*g0*h0*(16*h0+g0);\nideal G2 = std(J2);\nprint("case B, cofactor system alone (n may vanish): size, dim"); size(G2); dim(G2);\n')
    fh.write('quit;\n')
