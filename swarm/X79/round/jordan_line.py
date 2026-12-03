"""Test both endpoint valuations for the univariate Hessian-strength projection."""
from collections import defaultdict
from random import Random
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import nmod_mat, nmod_poly
from tilted_jordan import universal
p=40009
ctx,eqs=universal(9,0,lambda *v:None)
M=[];cols=set()
for _,_,f in eqs:
    # Separate structural support over Q[ell,t] from its witness value.
    poly=defaultdict(dict)
    for (ell,h,v,s,t,g),co in f.terms():
        c=int(co.p)*pow(int(co.q),-1,p)*pow(3,int(ell),p)%p
        vv=poly[tuple(map(int,(h,v,s)))]
        vv[int(g)]=(vv.get(int(g),0)+c)%p
    D=max(h+v+2*s for h,v,s in poly)
    for i in range(8-D):
        for j in range(8-D-i):
            for k in range((7-D-i-j)//2+1):
                row={(h+i,v+j,s+k):vv for (h,v,s),vv in poly.items()}
                M.append(row);cols.update(row)
cols=sorted(cols)
vals=[[row.get(cc,{}) for cc in cols] for row in M]
def trop(low,seed):
    inf=100000
    cost=np.array([[(min(d) if low else -max(d)) if d else inf for d in row] for row in vals],dtype=np.int64)
    rng=Random(seed)
    # The jitter chooses a diverse minor while preserving a minimum-weight transversal.
    jitter=np.array([[rng.randrange(512) for j in row] for row in vals])
    ii,_=linear_sum_assignment(65536*cost+jitter)
    wr=cost[ii,:]
    ri,cj=linear_sum_assignment(wr)
    assert list(ri)==list(range(len(cj)))
    assigned=wr[ri,cj]
    assert max(assigned)<inf
    # Shortest-path feasible dual initialized by column 0 bounds, all vertices accessible.
    b=np.zeros(len(cj),dtype=np.int64)
    while True:
        a=assigned-b[cj]
        nxt=np.minimum(b,(wr-a[:,None]).min(axis=0))
        if np.array_equal(nxt,b):break
        b=nxt
    tight=(wr==(a[:,None]+b[None,:]))
    ini=nmod_mat([[vals[i][j][int(wr[k,j])*(1 if low else -1)] if tight[k,j] else 0
                   for j in range(len(cj))] for k,i in enumerate(ii)],p)
    return int(sum(assigned))*(1 if low else -1),ini.rank(),list(map(int,ii))
minorrows=[]
for low in (True,False):
    for seed in range(5):
        val,r,ii=trop(low,seed)
        print('min' if low else 'max','universal degree bound',val,'boundary rank',r,'of',len(cols),flush=True)
        if seed<2:minorrows.append(ii)
        if r==len(cols):
            print('minor rows',ii,flush=True);break

# The high and low minors, with two low choices, are interpolated at consecutive field elements.
maxdeg=trop(False,0)[0]
powers=np.array([[[d.get(k,0) for d in row] for row in vals] for k in range(8)],dtype=np.int64)
def eval_matrix(x):
    a=np.zeros((len(vals),len(cols)),dtype=np.int64)
    for block in reversed(powers):
        a=(a*x+block)%p
    return a
def interp(ys):
    pp=nmod_poly([],p)
    b=nmod_poly([1],p)
    for k in range(len(ys)):
        pp+=b*ys[0]
        ys=[(v-u)%p for u,v in zip(ys,ys[1:])]
        b=b*nmod_poly([-k,1],p)*pow(k+1,-1,p)
    return pp
ordinates=[[] for _ in minorrows]
for x in range(maxdeg+1):
    a=eval_matrix(x)
    for ii,out in zip(minorrows,ordinates):
        out.append(int(nmod_mat(a[ii,:].tolist(),p).det()))
polys=[interp(ys) for ys in ordinates]
gg=polys[0]
for f in polys:
    print('minor degree',f.degree(),'valuation',next((i for i,v in enumerate(f) if v),None),flush=True)
    gg=gg.gcd(f)
print('gcd modulo',p,gg,flush=True)
