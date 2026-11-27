# Last updated 2026-11-26 23:46 by X47
"""Inspect the exact graded coefficients before selecting eliminations."""
import pickle,sys
from flint import fmpq_mpoly_ctx,fmpq
from functools import reduce
def polynomials(path):
    ns,ds=pickle.load(open(path,'rb'))
    ctx=fmpq_mpoly_ctx.get(tuple(ns),ordering='degrevlex')
    return ns,ctx,[ctx.from_dict({m:fmpq(*v) for m,v in d.items()}) for d in ds]
if __name__=='__main__':
    ns,ctx,ps=polynomials(sys.argv[1])
    print(ns)
    for f in ps[:5]:
        i=2
        coeff=f
        for _ in range(int(f.degrees()[i])):
            coeff=coeff.derivative(i)
        print('LC y:',coeff.factor(),flush=True)
        # Invert s, let a=s*x, b=s^2*y. Compute residual powers of s (before clearing).
        proj=sorted(set(int(m[0]-m[1]-2*m[2]) for m in f.monoms()))
        print('s after scale',proj)
    print('guard',ps[-1].factor())
