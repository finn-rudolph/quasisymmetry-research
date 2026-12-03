"""Two high coordinates eliminated by maximal minors, two more by resultants.

The coefficients of every minor lie in Q(ell,g,remaining initial data).
Support-function bounds from the Leibniz determinant expansion control each
coefficient's degree, including for the second elimination's Sylvester
matrix. Tightness in a good finite-field fibre and coprimality in the last
variable suffice for a characteristic-zero generic emptiness certificate.
"""

import argparse
import json
import random
from fractions import Fraction
from itertools import combinations

import numpy as np
from flint import nmod_mat, nmod_mpoly_ctx
from scipy.optimize import linear_sum_assignment

from head_macaulay import build, exponents


BAD = -1000000


def degree_bound(M):
    r,c = linear_sum_assignment(M,maximize=True)
    return int(M[r,c].sum())


def coefficient_matrix(eqs,D):
    high = list(exponents([1,1],D))
    hi = {v:i for i,v in enumerate(high)}
    supports, values, labels = [], [], []
    for z,(sup,f) in enumerate(eqs):
        hdeg = max(a+b for _,_,a,b in sup)
        for i,j in exponents([1,1],D-hdeg):
            row = [set() for _ in high]
            actual = [{} for _ in high]
            for t,x,a,b in sup:
                row[hi[a+i,b+j]].add((t,x))
            for (t,x,a,b),c in f.items():
                actual[hi[a+i,b+j]][t,x] = c
            supports.append(row)
            values.append(actual)
            labels.append((z,i,j))
    return supports,values,labels


def directional_costs(supports,u,v):
    return np.array([[max((u*t+v*x for t,x in item), default=BAD) for item in row]
                     for row in supports],dtype=int)


def envelope(costs,keep):
    d_t = degree_bound(costs[1,0][list(keep)])
    d_x = degree_bound(costs[0,1][list(keep)])
    if min(d_t,d_x)<0:
        return []
    env = [d_x]*(1+d_t)
    for (u,v),M in costs.items():
        if v==0:
            continue
        h = degree_bound(M[list(keep)])
        for k in range(d_t+1):
            env[k]=min(env[k],(h-u*k)//v)
    return [a if a>=0 else BAD for a in env]


def sylvester_bound(P,Q):
    d,e=len(P)-1,len(Q)-1
    A=np.full((d+e,d+e),BAD,dtype=int)
    for i in range(e):
        A[i,i:i+d+1]=P
    for i in range(d):
        A[e+i,i:i+e+1]=Q
    return degree_bound(A)


def powers(p,d):
    return [[pow(z,j,p) for j in range(d+1)] for z in range(d+1)]


def run(args):
    p=args.prime
    names=[args.first,args.second,'v1','s2']
    eqs=build(args.n,names,p,False,args.exact_support)
    supp,vals,labels=coefficient_matrix(eqs,3)
    nr,nc=len(supp),len(supp[0])
    assert nr>=nc
    order=[tuple(range(nc)),tuple([*range(nc-1),nc])]
    randomizer=random.Random(79)
    combs=list(combinations(range(nr),nc))
    randomizer.shuffle(combs)
    order.extend(q for q in combs if q not in order[:2])
    slopes={Fraction(i,j) for i in range(-9,10) for j in range(1,6)}
    costs={(q.numerator,q.denominator):directional_costs(supp,q.numerator,q.denominator) for q in slopes}
    costs[1,0]=directional_costs(supp,1,0)
    order=[q for q in order if degree_bound(costs[1,0][list(q)])>=0][:args.count]
    bounds=[envelope(costs,q) for q in order]
    nt=max(len(env)-1 for env in bounds)
    nx=max(max(env) for env in bounds)
    Vt,Vx=powers(p,nt),powers(p,nx)
    left,right=nmod_mat(Vt,p).inv(),nmod_mat(Vx,p).inv().transpose()
    samples=[[] for q in order]
    print('variables',names,'rows',nr,'columns',nc,'grid',nt+1,nx+1,'minors',len(order),flush=True)
    for tt in Vt:
        part=[[{x:sum(tt[t]*f.get((t,x),0) for t in range(len(tt)))%p
                for x in {x for t,x in f}} for f in row] for row in vals]
        rowvalues=[[] for q in order]
        for xx in Vx:
            M=[[sum(xx[x]*c for x,c in f.items())%p for f in row] for row in part]
            for rr,q in zip(rowvalues,order):
                rr.append(int(nmod_mat([M[i] for i in q],p).det()))
        for sample,rr in zip(samples,rowvalues):
            sample.append(rr)
    ctx=nmod_mpoly_ctx.get(('t','x'),p)
    minors=[]
    for q,sample,env in zip(order,samples,bounds):
        C=left*nmod_mat(sample,p)*right
        coeff={(i,j):int(C[i,j]) for i in range(nt+1) for j in range(nx+1) if C[i,j]}
        assert all(i<len(env) and j<=env[i] for i,j in coeff)
        if not coeff:
            continue
        f=ctx.from_dict(coeff)
        if f.degrees()[0]!=len(env)-1:
            continue
        minors.append((q,f,env))
    print('tight first-variable degrees',len(minors),flush=True)
    G=None
    tight=False
    records=[]
    best=None
    for (q,f,env),(r,h,henv) in combinations(minors,2):
        R=f.resultant(h,0)
        if not R:
            continue
        d=int(R.degrees()[1]); upper=sylvester_bound(env,henv)
        assert d<=upper
        best=min(best or (upper-d,upper,d),(upper-d,upper,d))
        new=R if G is None else G.gcd(R)
        if G is None or new!=G or (not tight and upper==d):
            records.append(dict(q=q,r=r,degree=d,bound=upper,gcd_degree=int(new.degrees()[1])))
        tight|=d==upper
        G=new
        if tight and G.is_constant():
            print(json.dumps(dict(certificate=records,labels=labels)),flush=True)
            print('PASS: generic exclusion in four unknowns by homogeneous resultants.')
            return 0
    print('best',best,'gcd degree',None if G is None else G.degrees()[1], 'records',json.dumps(records),flush=True)
    return 3


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--first',default='s1')
    ap.add_argument('--second',default='f4')
    ap.add_argument('--n',type=int,default=12)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--count',type=int,default=14)
    ap.add_argument('--exact-support',default='swarm/X79/axis/generic_support.json')
    raise SystemExit(run(ap.parse_args()))
