# Last updated 2026-11-27 14:20 by X49
"""Second-order compatibility at the finite z=1/8 centres."""
import argparse
from functools import lru_cache

from raw49 import P,load_raw
from lower49 import level
from scaled49 import load_partial
from six49 import rows_and_columns
from sixrank49 import eval_grad,mod,parse_shape,ranks


def tangent(H,M):
    A=[r[2:]+[-r[1]] for r in M]
    n=len(A[0])-1
    for j in range(n):
        i,u=next((i,u/d[0]) for i,r in enumerate(A[j:],j)
                 if (d:=r[j].gcd(H)).degree()==0
                 for _,u,_ in [r[j].xgcd(H)])
        A[i],A[j]=A[j],[(u*v)%H for v in A[i]]
        for k,row in enumerate(A):
            if k!=j and row[j]:
                A[k]=[(v-row[j]*b)%H for v,b in zip(row,A[j])]
    assert all(not row[-1] for row in A[n:])
    return [r[-1] for r in A[:n]]


def quadratic(G,fs,base,d,H):
    # Coefficient of t^2 in F(h=0,s=t,raw=base+t*d).
    n=len(G)
    zero=H-H
    one=H**0
    point=base|{"s":zero,"h":zero}
    v=d|{"s":one,"h":zero}
    ixh=list(G).index("h")
    ixs=list(G).index("s")
    coords=[j for j,name in enumerate(G) if name in point]
    @lru_cache(maxsize=None)
    def power(j,k):
        name=list(G)[j]
        x=point.get(name,zero)
        y=v.get(name,zero)
        return pow(x,k,H),(k*y*pow(x,k-1,H))%H if k else zero,(
            k*(k-1)//2*y*y*pow(x,k-2,H))%H if k>=2 else zero
    @lru_cache(maxsize=70000)
    def term(m):
        a,b,c=one,zero,zero
        for j,k in zip(coords,m):
            if k:
                x,y,z=power(j,k)
                a,b,c=(a*x)%H,(a*y+b*x)%H,(a*z+b*y+c*x)%H
        return c
    out=[]
    for F in fs:
        acc=zero
        for m,p0 in F.terms():
            if m[ixh] or m[ixs]>2:
                continue
            q=int(p0.p)*pow(int(p0.q),-1,P)%P
            acc=(acc+q*term(tuple(m[j] for j in coords)))%H
        out.append(acc)
    return out


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--q",action="store_true")
    args=a.parse_args()
    C,G,_=load_raw()
    F=load_partial(C,G,6)
    f,ds,n=rows_and_columns(C,G,F,"z8")
    H,point=parse_shape("z8",n+["ig"])
    point.pop("ig")
    if args.q:
        names,J=eval_grad(G,f,ds,"z8",H,point,True)
        v=tangent(H,J)
        print("exact Q first s tangent verified, degree",H.degree(),flush=True)
    else:
        H=mod(H)
        point={k:mod(u) for k,u in point.items()}
        names,J=eval_grad(G,f,ds,"z8",H,point,False)
        F=[p for p in F if p]
        for h,e in H.factor()[1]:
            assert e==1
            R=[[a%h for a in r] for r in J]
            d=tangent(h,R)
            v=dict(zip(names[2:],d))
            q=quadratic(G,F,{k:u%h for k,u in point.items()},v,h)
            assert len(q)==len(J)
            M=[[row[0],t]+row[2:] for row,t in zip(R,q)]
            print("factor",h,"quadratic compatibility rank",ranks(h,M),flush=True)
