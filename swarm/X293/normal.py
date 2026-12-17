"""X304's extra degree bounds on the d=0 H2 normal jets."""
import sys
sys.path.insert(0,"swarm/X153")
from horizon import Horizon
q=Horizon().extend()
g=q.g
u,v,a,b,s,c,m,y,K,H,n,I,B=[g[j] for j in 'u v a b s c m y K H n I2 b11'.split()]
Q=q.Q-(q.combo-H)*y**2*(u**2+v**2)
wt=dict(a=1,u=1,v=1,b=1,s=1,c=1,K=1)
t=m*y*(I**2*u+3*B*v)
k=n*B*c*y
for j,f,tail in [('a',8*q.F['a'],4*t+6*k),('R',16*Q,-360*t-108*k),('s',32*q.F['s'],0)]:
    z=(f-f.subs(dict(c=0,m=0))).subs(dict(d=0))+tail
    print(j,'linear',q.cut(z,1,wt))
    assert j=='s' or not q.cut(z,1,wt)
    z=q.cut(z,1 if j=='s' else 2,wt)
    for mon in z.to_dict():
        normal=[k for k in wt for _ in range(mon[q.idx[k]])]
        assert len(normal)==(1 if j=='s' else 2)
        assert j!='s' or set(normal)<={'u','v','c'}
        assert -normal.count('c') <= mon[q.idx['y']]-mon[q.idx['m']] <= sum(k in ('u','v','c') for k in normal)
        assert mon[q.idx['m']] or mon[q.idx['c']]
    print(j,len(z),'supported terms')
# The correction of the logarithmic c rate belongs to c*N+ell*N^2.
r=-q.F['c']//c-1
assert not q.cut(r,1,wt)
assert not r.subs(dict(c=0,m=0))
print("rate",r)
