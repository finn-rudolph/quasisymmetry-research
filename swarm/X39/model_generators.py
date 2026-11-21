# Last updated 2026-11-21 14:23 by X39 (Codex)
"""Minimal graded generator counts in the canonical frozen model.

Pure exact linear algebra in the model (not a further PDE check).
swarm/sw run X39 swarm/X39/model_generators.py [maxstage]
"""
from flint import fmpq as Q, fmpq_mat as Mat
from math import comb, factorial
import sys
from datetime import datetime

def say(*args):print(datetime.now().strftime('%Y-%m-%d %H:%M:%S'),*args,flush=True)
def matrix(vs,n):return Mat(len(vs),n,[a for v in vs for a in v])
def rows(M):return [[M[i,j] for j in range(M.ncols())] for i in range(M.nrows())]
def basis(vs,n):
    if not vs:return []
    R,r=matrix(vs,n).rref()
    return [[R[i,j] for j in range(n)] for i in range(r)]
def kernel(M):
    R,r=M.transpose().rref(); n=R.ncols()
    piv=[next(j for j in range(n) if R[i,j]) for i in range(r)]
    return [[Q(1) if j==f else (-R[piv.index(j),f] if j in piv else Q(0)) for j in range(n)] for f in range(n) if f not in piv]
def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items():out[k]=out.get(k,Q(0))+v
    return {k:v for k,v in out.items() if v}
def shift(p,mon,scale=1):return {tuple(a+b for a,b in zip(k,mon)):scale*v for k,v in p.items()}
def harm(n,imag=False):return {(n-j,j,0):Q((-1)**(j//2)*comb(n,j)) for j in range(int(imag),n+1,2)}
h,g,s=Q(2),Q(3),Q(5)
H,P,v=h+2*s,5*h+4*s,g-4*h+4*s
E,beta,t=(s-h)*P,3*P*v,36*h*(2*h+s)
alpha=Q(7)  # freely chosen scalar low-jet parameter of the model
maximum=int(sys.argv[1]) if len(sys.argv)>1 else 30
Ms,ks,zts={},{},{}
for L in range(9,maximum+1):
    m=L-7; d=L-4
    zt=[(a,b,d-a-b) for a in range(d,-1,-1) for b in range(d-a,-1,-1) if d-a-b>=1 and (d-a)%2==1]
    c=(4*alpha+30*E+(m-3)*beta)/(m+1)
    rr=add(shift(harm(m),(2,0,0)),shift(harm(m),(0,2,0)))
    cs=[shift(harm(m+2),(0,0,1)),{(m+2,0,1):Q(1)},
        add(shift(rr,(0,0,1),-2*H),shift(harm(m+1,True),(0,0,2))),
        add(shift(harm(m),(0,2,1),t),shift(rr,(0,0,1),c),shift(harm(m),(0,1,2),-6*H),shift(harm(m),(0,0,3)))]
    M=Mat(len(zt),4,[p.get(z,Q(0)) for z in zt for p in cs])
    assert M.rank()==4
    Ms[L],ks[L],zts[L]=M,kernel(M),zt

def lift(lam,lo,hi,operator):
    lookup=dict(zip(zts[lo],lam)); out=[]
    for high in zts[hi]:
        value=Q(0)
        for deriv,c in operator:
            low=tuple(a-b for a,b in zip(high,deriv))
            if min(low)<0:continue
            weight=1
            for a,b in zip(high,deriv):weight*=factorial(a)//factorial(a-b)
            value+=c*weight*lookup.get(low,Q(0))
        out.append(value)
    return out

families=[('Q',2,[((2,0,0),g),((0,2,0),v)]),
          ('Delta2_squared',4,[((4,0,0),1),((2,2,0),2),((0,4,0),1)]),
          ('zz',2,[((0,0,2),1)]),('yz',2,[((0,1,1),1)])]
for extra in [False,True]:
    total=0
    say('RING', 'Q,R,zz,yz' if extra else 'Q,R,zz')
    for L in ks:
        lifted=[]
        for name,degree,op in families[:4 if extra else 3]:
            if L-degree not in ks:continue
            got=[lift(a,L-degree,L,op) for a in ks[L-degree]]
            for row in got:
                assert all(sum((row[i]*Ms[L][i,j] for i in range(len(row))),Q(0))==0 for j in range(4))
            lifted+=got
        rank=len(basis(lifted,len(zts[L]))); new=len(ks[L])-rank
        total+=new
        say('stage',L,'kernel',len(ks[L]),'new_generators',new,'cumulative',total)
say('DONE')
