from low import *
def isolate(N=8,deg=6):
 v=Expand()
 v.init(1,0,2)
 env=dict(m=0,c=0,y=0)
 v.field={j:f.subs(env) for j,f in v.field.items()}
 v.R=v.R.subs(env)
 v.jets(deg,N)
 v.inputs=[f.subs(env) for f in v.inputs]
 v.solve(deg)
 L=v.row_reduce(v.rems)
 forms=[v.parts(f)[min(v.parts(f))] for f in L]
 print('weights', [min(v.parts(f)) for f in L])
 u,w,H=sy.symbols('u v H')
 G=[as_sy(v,f) for f in forms]
 for y,Y in ((u,w),(w,u)):
    basis=sy.groebner([f.subs(y,1) for f in G],H,Y)
    print(y,basis)
 print('origin local upper bound')
 basis=sy.groebner(G,H,u,w,order='grevlex')
 print(len(basis),basis.is_zero_dimensional)
 if basis.is_zero_dimensional:
    pivs=[p.LM(order=basis.order).exponents for p in basis.polys]
    from itertools import product
    S=[m for m in product(range(20),repeat=3) if not any(all(i>=j for i,j in zip(m,l)) for l in pivs)]
    assert max(max(m) for m in S)<19
    print('length <=',len(S))
    return
 raise SystemExit(3)
if __name__=='__main__':
 import sys
 isolate(*map(int,sys.argv[1:]))
