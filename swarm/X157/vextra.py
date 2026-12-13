from disk import Disk
from vbound import *
def group(a,f,**kw):
    from math import lcm
    t={}
    n=lcm(*(v.denominator for v in kw.values()))
    w=[(a.idx[k],int(v*n)) for k,v in kw.items()]
    for m,z in f.to_dict().items():t.setdefault(sum(int(m[i])*y for i,y in w),{})[m]=z
    return {rat(k,n):a.ctx.from_dict(v) for k,v in t.items()}
def wg(p,t,l=None,x=None):
    if l is None:l=p
    if x is None:x=p
    return dict(K=2,r=-2,X=x,**{f'p{i}':p+l*i for i in range(9)},**{f't{i}':t+l*i for i in range(9)})
def denv(*args,**kw):
    e=env(*args,**kw)
    return {n.lower() if n[0] in 'PT' else 'X' if n=='x' else n:v for n,v in e.items()}|{'K':1,'r':1}
