#!/usr/bin/env python3
"""Exact first h-variation and truncated radial solve from the two frozen velocity layers."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from collision_rows import export, V, NU, weight, ROOT

# z, t,c,d (signed), then g,K and all unchanged profiles in frozen order.
NAMES = ('z','t','c','d','g','K','hF','hFF','hFFF','hFFFF','omG','lFF','lGG','mFFF','mFFG','mFGG','mGGG')
L = len(NAMES)
ZERO = (0,)*L
ONE = {ZERO:Q(1)}

def clean(p):
    return {m:a for m,a in p.items() if a}

def add(p,q,b=1):
    for m,a in q.items():
        p[m] = p.get(m,0) + b*a

def times(p,q,limit=9):
    r=defaultdict(Q)
    for m,a in p.items():
        for n,b in q.items():
            if m[0]+n[0] <= limit:
                r[tuple(x+y for x,y in zip(m,n))] += a*b
    return clean(r)

def var(name):
    e=list(ZERO); e[NAMES.index(name)]=1
    return {tuple(e):Q(1)}

def plus(p,q,b=1):
    r=dict(p); add(r,q,b); return clean(r)

def scale(p,s):
    return {m:s*a for m,a in p.items() if a*s}

@lru_cache(None)
def profiles(e):
    omF=plus(scale(ONE,4),var('g'))
    ell=scale(plus(var('K'),times(omF,var('omG')),-1),Q(1,2))
    gens=[var(n) if n in NAMES else (omF if n=='omF' else ell)
          for n in ('hF','hFF','hFFF','hFFFF','omF','omG','lFF','lFG','lGG','mFFF','mFFG','mFGG','mGGG')]
    p=ONE
    for n,f in zip(e,gens):
        for _ in range(n): p=times(p,f)
    return p

# Evaluate one velocity monomial at U=1 and its six directional derivatives.
# Homogeneity in U and the root x then restores the correct power of U.
@lru_cache(None)
def mono_data(uvw):
    result=[]
    for j in range(7):
        def mul(a,b):
            r,s,dr,ds=a; t,u,dt,du=b
            return (r*t,r*u+s*t+s*u,dr*t+r*dt+(j==4)*s*u,
                    dr*u+r*du+ds*t+s*dt+ds*u+s*du+(j==5)*s*u)
        a=(1,0,0,0)
        for n,val in zip(uvw,[(0,1,0,0),(1,-1,int(j==0),int(j==1)),(-Q(1,2),1,int(j==2),int(j==3))]):
            for _ in range(n): a=mul(a,val)
        result.append(a[:2] if j==6 else a[2:])
    return result

def linear_forms(rows):
    ans=[]
    for i,row in enumerate(rows):
        M=[[defaultdict(Q) for j in range(7)] for e in range(2)]
        nu=NU[i//3]; vel=V[i//3]+i%3
        for m,a in row.items():
            t,c,d=m[:3]; deg=vel-weight(m)
            D=vel+nu+2-weight(m)-t-c-d
            assert deg in (0,1) and D>=0
            powers=m[4:7]; data=mono_data(powers); prof=profiles(m[7:])
            for j in ([6] if deg else range(6)):
                for e,B in enumerate(data[j]):
                    if not B: continue
                    v=sum(powers)-[1,0,1,0,2,1,0][j]-e
                    assert v>=0
                    key=[0]*L
                    key[:5]=[D+3*v,t-nu-v,c-1-v,d-1-v,v]
                    for n,b in prof.items():
                        out=tuple(x+y for x,y in zip(n,key))
                        M[e][j][out] += a*B*b/Q(12**v)
        ans.extend([[clean(p) for p in comp] for comp in M])
    return ans

def matrix_inv(A):
    n=len(A)
    a=[list(map(Q,r))+[Q(j==i) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]; u=a[j][j]; a[j]=[v/u for v in a[j]]
        for k in range(n):
            if k!=j:
                u=a[k][j]; a[k]=[x-u*y for x,y in zip(a[k],a[j])]
    return [r[n:] for r in a]

def linear_eval(row,p,limit=9):
    r={m:a for m,a in row[6].items() if m[0]<=limit}
    for a,b in zip(row,p): add(r,times(a,b,limit))
    return clean(r)

def solve(forms):
    piv=[forms[j] for j in (0,1,6,7,12,13)]
    inv=matrix_inv([[p.get(ZERO,0) for p in r[:6]] for r in piv])
    flat=[{} for j in range(6)]
    for d in range(10):
        vals=[{m:a for m,a in linear_eval(r,flat,d).items() if m[0]==d} for r in piv]
        for j in range(6):
            for c,v in zip(inv[j],vals): add(flat[j],v,-c)
    flat=[clean(p) for p in flat]
    res=[linear_eval(r,flat) for r in forms]
    assert all(not res[j] for j in (0,1,6,7,12,13))
    return flat,res

def axis(p):
    r={}
    for m,a in p.items():
        if m[4]: continue
        add(r,{(0,)+m[1:]:a})
    return clean(r)

def solve_both():
    forms=linear_forms(export())
    p,r=solve(forms)
    cA=[axis(f) for f in p]
    axis_forms=[[axis(f) for f in row] for row in forms]
    axis_res=[linear_eval(row,cA) for row in axis_forms]
    assert all(axis(f)==g for f,g in zip(r,axis_res))
    U={(3,-1,-1,-1,1)+(0,)*(L-5):Q(1,12)}
    centered=[plus(a,times(U,b),Q(1,2)) for a,b in zip(r[::2],r[1::2])]
    return forms,p,cA,axis_res,centered

if __name__=='__main__':
    forms,p,axis_p,ar,ct=solve_both()
    print('monomial counts for pivot series and axis:', list(map(len,p)), list(map(len,axis_p)))
    print('number of terms in affine first-layer system:', sum(len(a) for r in forms for a in r))
    print('row 1 centered through depth nine')
    for m,a in sorted(ct[1].items()): print(a,dict((n,i) for n,i in zip(NAMES,m) if i))
