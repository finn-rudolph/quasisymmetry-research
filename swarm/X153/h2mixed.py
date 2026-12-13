"""Quadratic vc correction to the quartic H2 obstruction."""
from h2odd import *
def mixed(N=6):
 q=Odd();q.build(2,True)
 def keep(f):return q.ctx.from_dict({k:c for k,c in f.subs(dict(m=0)).to_dict().items() if k[q.idx['c']]<=1})
 q.field={k:keep(f) for k,f in q.field.items() if k!='m'}
 q.R=keep(q.R)
 q.jets(N,1)
 M=q.M;Z=q.V;U=q.inv
 V=-U*M[:5,4]
 C=-U*M[:5,6]
 ni=sp.Symbol("ni")
 n=sp.Symbol("n")
 C=C.applyfunc(lambda f:sp.cancel(f.subs(ni,1/n)))
 print('v',list(V),flush=True)
 print('C',list(map(sp.factor,C)),flush=True)
 def coeff(F):
    rows=[]
    for f in F:
        h=q.parts(f).get(2,q.zero)
        h=sum((h.derivative(q.idx[nm])*fmpq(int(r.p),int(r.q)) for nm,r in zip(q.piv+['v'],list(V)+[sp.S.One])),q.zero)
        env={**dict(zip(q.piv,C)),'J':sp.I,'v':0,'c':1,'ni':1/n}
        rows.append(sp.expand(expr(q,h,env)))
    return sp.Matrix(rows)
 col=coeff(q.Fs)
 rem=col-Z*U*col[:5,:]
 for i,f in enumerate(rem):
    z=sp.cancel(f)
    if z:print('mixed',i,sp.factor(z),'ratio to beta',sp.factor(z/C[4]),flush=True)
 return rem,C
if __name__=='__main__':mixed(*map(int,sys.argv[1:]))
