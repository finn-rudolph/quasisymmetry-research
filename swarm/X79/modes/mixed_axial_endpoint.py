"""Endpoint certificate for two univariate resultant projections of the axial chart."""

import argparse
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq, fmpq_mat, nmod_mpoly_ctx
from mixed_reduced import universal

pa=argparse.ArgumentParser()
pa.add_argument("--full",action="store_true")
pa.add_argument("--p",type=int,default=40009)
args=pa.parse_args()
names,rows,_=universal("axial",7,0)
F=[f for _,_,_,f in rows]
ctx=F[0].context()
t,g,h=ctx.gens()
def strip(v):
    return v//v.term_content() if v else v
def elim(v,w,name): return strip(v.resultant(w,name))
B=[elim(F[0],f,"h") for f in F[1:4]]
for f in B:print("H resultant",len(f),f.degrees(),flush=True)
# Check whether the forbidden g=-1/10 is a common zero of both given
# projections, including drops of T degree at that exact point.
for f in B:
    v=f.compose(t,ctx.constant(fmpq(-1,10)),h)
    Q=v if f is B[0] else Q.gcd(v)
    print("at -1/10",v.degrees(),Q.degrees(),flush=True)

def sylvester(f,w):
    A=[]
    for poly in [f,w]:
        n=int(poly.degrees()[0])
        co=[{} for _ in range(n+1)]
        for (et,eg,_),v in poly.terms():co[et][eg]=v
        A.append(co)
    out=[]
    for i,(a,b) in enumerate([A,A[::-1]]):
        for j in range(len(b)-1):out.append([{}]*j+a+[{}]*(len(b)-2-j))
    return out

def boundary(syl,high):
    N=len(syl); inf=100000
    costs=np.array([[(min(x) if not high else -max(x)) if x else inf for x in row] for row in syl],dtype=int)
    ii, jj=linear_sum_assignment(costs)
    mx=costs[ii,jj]
    b=np.zeros(N,dtype=int)
    while True:
        a=mx-b[jj]
        bnew=np.minimum(b,(costs-a[:,None]).min(axis=0))
        if np.array_equal(b,bnew):break
        b=bnew
    assert costs[ii,jj].max()<inf
    weight=a[:,None]+b[None,:]
    if high:weight=-weight
    rank=fmpq_mat([[c.get(int(weight[i,j]),0) for j,c in enumerate(row)] for i,row in enumerate(syl)]).rank()
    print("endpoint",("high" if high else "low"),(-1 if high else 1)*int(mx.sum()),"tight nullity",N-rank,flush=True)
    return (-1 if high else 1)*int(mx.sum())+(rank-N if high else N-rank)

syl=sylvester(B[0],B[1])
low=boundary(syl,False);high=boundary(syl,True)
p=args.p
mctx=nmod_mpoly_ctx.get(("t","g","h"),p)
def reduce_mod(f):
    return mctx.from_dict({e:int(v.p)*pow(int(v.q),-1,p)%p for e,v in f.terms()})
Mb=list(map(reduce_mod,B))
mr=[Mb[0].resultant(f,"t") for f in Mb[1:]]
lo=min(e[1] for e,v in mr[0].terms());hi=mr[0].degrees()[1]
assert (lo,hi)==(low,high),(lo,hi,low,high)
common=strip(mr[0].gcd(mr[1]))
assert common.degrees()==(0,1,0) and common.subs({"g":-pow(10,-1,p)%p})==0
assert Q.degrees()==(1,0,0)
print("first projection support endpoints",lo,hi,"matching exact rational bounds",flush=True)
print("gcd after g factors mod",p,common,"and g=-1/10 is exact over Q",flush=True)
print("PASS: every degree-seven solution would have g=-1/10, inconsistent with g=d^2>0 over R.",flush=True)
if args.full:
    r=B[0].resultant(B[1],"t")
    print("exact first full endpoints",min(e[1] for e,v in r.terms()),r.degrees()[1],len(r),flush=True)
