"""Rescale by y at the d=0 H2 point at infinity."""
import sys
sys.path.insert(0,"swarm/X153")
from hnormal import *
q=Horizon().extend()
g=q.g
u,v,a,b,s,c,m,y,K,H=[g[j] for j in 'u v a b s c m y K H'.split()]
def change(f):
 d={}
 for mon,t in f.subs({'d':0}).to_dict().items():
    mon=list(mon)
    mon[q.idx['y']]=sum(mon[q.idx[j]] for j in ('u','v','c','m'))-mon[q.idx['y']]
    assert mon[q.idx['y']]>=0,(mon,t)
    d[tuple(mon)]=t
 return q.ctx.from_dict(d)
Q=q.Q-(q.combo-H)*y**2*(u**2+v**2)
raw={**q.F,'R':Q}
raw.update({j:q.F[j]*y+q.F['y']*g[j] for j in ('u','v','c','m')})
raw['y']=-q.F['y']//y
F={j:change(f) for j,f in raw.items()}
F['y']*=y
wt=dict(a=1,u=1,b=1,s=1,y=1,c=1,m=1,K=1,H=1)
for j,f in F.items():
 print(j,'lens',len(f),'bdry',f.subs(dict(y=0,c=0,m=0)), 'lin',q.cut(f,1,wt))
Z=['u','b','s','a','y','c']
for N in range(7):
    J=sp.Matrix([[expr(q,q.cut(f.derivative(q.idx[t]),0,wt)) for t in Z] for f in [*(F[j] for j in Z),F['R']]])
    break
V=sp.Symbol('v')
M=J[-1:,:]
L=M
for i in range(7):
    L=(-3*V*L.diff(V)+L*J[:-1,:]).applyfunc(sp.expand)
    M=M.col_join(L)
print('at 1',M.subs({V:1}).rref())
print('columns',M[:5,:5].subs({V:1}).rank())
MM=M.subs({V:1})
print('rb',MM[:,:5].T.nullspace())
print([sp.factor(w.dot(MM[:,5])) for w in MM[:,:5].T.nullspace()])
