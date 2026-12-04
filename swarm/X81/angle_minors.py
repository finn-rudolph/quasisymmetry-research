"""Finite univariate rank-drop locus with free angular strain ratio at a physical Hessian."""
import argparse
from fractions import Fraction as Q
import numpy as np
from flint import nmod_mat,nmod_poly
from random import Random
from angular_pencil import build
from real_exponent import monomials
from section_exact import interpolate,piv

def prepare(p,settings,D=9,drop='h'):
    names,rows,den=build(10,p,settings,verify=False,quiet=True)
    assert names==['h','v','s','w']
    wt=[1,1,2];mons=monomials(D,wt)
    omitted={(0,D,0),(1,D-1,0) if drop=='h' else (0,D-2,1)}
    idx={m:i for i,m in enumerate(m for m in mons if m not in omitted)}
    exps=[{}];rows_idx=[];degrees=[];contents=[]
    for m,f in rows:
        dj=m-2;co={}
        for (a,b,c,w),v in f.terms():co.setdefault((a,b,c),{})[w]=int(v)
        factors=[nmod_poly([z.get(i,0) for i in range(max(z)+1)],p) for z in co.values()]
        con=factors[0]
        for z in factors[1:]:con=con.gcd(z)
        if con.degree()>0:contents.append(con.factor())
        coef={}
        for key,v in zip(co,factors):
            z=v//con
            coef[key]=len(exps)
            exps.append({i:int(c) for i,c in enumerate(z) if c})
        bound=max(max(exps[i]) for i in coef.values())
        for shift in monomials(D-dj,wt):
            rr=[0]*len(idx)
            for e,i in coef.items():
                q=tuple(a+b for a,b in zip(e,shift))
                if q in idx:rr[idx[q]]=i
            rows_idx.append(rr);degrees.append(bound)
    deg=max(degrees)
    A=np.zeros((len(exps),deg+1),dtype=np.int64)
    for i,z in enumerate(exps):
        for j,c in z.items():A[i,j]=c
    return np.array(rows_idx,dtype=np.intp),np.array(degrees),A,den,contents

def minors(p,fixed,D,drop):
    idx,degs,A,den,con=prepare(p,fixed,D,drop)
    nr,nc=idx.shape
    print('matrix',(nr,nc),'pivot factors',list(map(str,den)),'row contents',list(map(str,con)),flush=True)
    def coeff(x):
        return (A@np.array([pow(x,i,p) for i in range(A.shape[1])],dtype=np.int64))%p
    base=coeff(1)[idx]
    sets=[]
    for seed in range(3):
        rng=Random(172+seed);perm=list(range(nr));rng.shuffle(perm)
        B=nmod_mat(nr,nc,base[perm].ravel().tolist(),p)
        I=[perm[i] for i in piv(B.transpose())]
        if len(I)!=nc:raise ValueError(('base rank',len(I),nc))
        sets.append(I)
    bounds=[int(degs[I].sum()) for I in sets]
    print('row-sum degree bounds',bounds,flush=True)
    arrays=[idx[I] for I in sets];vals=[[] for _ in sets]
    for x in range(max(bounds)+1):
        y=coeff(x)
        for i,M in enumerate(arrays):
            if x<=bounds[i]:vals[i].append(int(nmod_mat(nc,nc,y[M].ravel().tolist(),p).det()))
        if x and x%400==0:print('point',x,flush=True)
    ds=[interpolate(v,p) for v in vals]
    for x in (max(bounds)+5,max(bounds)+18):
        y=coeff(x)
        for d,M in zip(ds,arrays):assert d(x)==nmod_mat(nc,nc,y[M].ravel().tolist(),p).det()
    out=ds[0]
    for d in ds[1:]:out=out.gcd(d)
    print('minor actual degrees',[v.degree() for v in ds],flush=True)
    print('common factors',out.factor(),flush=True)
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--fixed',default='ell=3,b=1,g=2,L=0')
    ap.add_argument('--prime',type=int,default=40009);ap.add_argument('--degree',type=int,default=9)
    ap.add_argument('--drop',choices=['h','s'],default='h');a=ap.parse_args()
    fixed={k:Q(v) for k,v in (z.split('=') for z in a.fixed.split(',') if z)}
    minors(a.prime,fixed,a.degree,a.drop)
    print('PASS computed rank locus')
