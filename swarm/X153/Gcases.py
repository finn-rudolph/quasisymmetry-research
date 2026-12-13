"""Exact eliminations on the leading signed chart at k=infinity."""
from Gscaled import *
from hnormal import expr,sp
def evaluate(G):
 x,g,Z,d,h,w=sp.symbols('x g Z d h w')
 sy=lambda f:sp.factor(expr(G,f,{'R0':h,'R1':w}))
 def gb(H,syms):
    gb=sp.groebner(H,*syms,order='grevlex')
    print('basis',[sp.factor(f) for f in list(gb)[:6]],flush=True)
    return gb
 F={k:sy(f) for k,f in G.fixed(1,0).items()}
 T={k:sy(f) for k,f in G.fixed(2,0).items()}
 U={k:sy(f) for k,f in G.fixed(3,0).items()}
 for i,P in enumerate([F,T,U]):
    print('type',i+1,flush=True)
    for case in [0,1,2]:
        if case==0:
            pol=[f.subs({Z:0,g:0}) for f in P.values()]
            names=[x,d] if i==0 else [w] if i==1 else [w,d]
        elif case==1:
            pol=[f.subs({Z:0,h:2}) for f in P.values()]
            names=[x,d,g] if i==0 else [w,g] if i==1 else [w,d,g]
        else:
            pol=[f.diff(g) for f in P.values()]
            names=[x,h] if i==0 else [w,h]
        print('case',case,'eq',list(map(sp.factor,pol)) if case==1 else '',flush=True)
        gb(pol,names)
if __name__=='__main__':
 G=Face();G.cached();evaluate(G)
