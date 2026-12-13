"""Boundary equations shifted to x=0 in isotropic chart. Cached N from n_end.py."""
from end_fast import *
from testhor import run
from flint import fmpq_mpoly
def get(N=10):
 q=End('u');q.init()
 G=Fast(q,N)
 G.solve(False)
 X,Y,B,V,A,C,W,d,h=G.ctx.gens()
 N0=fmpq_mpoly(Path(__file__).with_name('n_form.txt').read_text().strip(),q.ctx)
 g=q.g
 j,v,b,s=[g[t] for t in 'J v b s'.split()]
 mp=dict(v=-j*(v+1),b=j*(b+2),s=j*(s-4))
 print('w coeff',q.R.derivative(q.idx['K']),flush=True)
 q.R=q.map(N0,**mp)
 T=Fast(q,N);T.xs=G.xs
 G.NR=[G.zero]+[T.coeff('R',i).compose(X,Y,B,V,A,G.C0,W,d,h) for i in range(1,N+1)]
 return G
def test(G,case=1,char=0,tm=35):
 X,Y,B,V,A,C,W,d,h=G.ctx.gens()
 rows=G.red+G.NR
 env={};extra=[]
 if case==1: # x=0, Y=1
    env=dict(X=0,Y=1)
 if case==2: # x=0, Y=0
    env=dict(X=0,Y=0,B=1)
 if case==3: # x=0, Y=0, B=0
    env=dict(X=0,Y=0,B=0,V=1)
 if case==4: # x=0, Y=0, B=0,V=0
    env=dict(X=0,Y=0,B=0,V=0,A=1)
 if case==5: # x=1,Y=0
    env=dict(X=1,Y=0)
 if case==6: # x=1,Y!=0,V=0
    env=dict(X=1,V=0);extra=[C*Y-1]
 if case==7: # x=1,Y!=0,V!=0
    env=dict(X=1,W=0);extra=[C*V*Y-1]
 F=[p.subs(env) for p in rows+extra]
 vs=[nm for j,nm in enumerate(G.names) if any(f.degrees()[j]>0 for f in F)]
 print('case',case,'vars',vs,flush=True)
 if not vs:return
 res=run(F,vs,char,tm)
 print('basis',res['basis'][:1200],flush=True)
if __name__=='__main__':
 N,char,*cases=map(int,sys.argv[1:])
 G=get(N)
 for i in cases or [1,2,3,4,5,6,7]:test(G,i,char)
