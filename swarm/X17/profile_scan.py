"""Exact modular ranks at structured translation-symmetric harmonic germs.

All Taylor coefficients are rational. A maximal modular rank together with
X15's geometric upper bound is an exact Q rank certificate. A smaller rank
is only flagged for subsequent characteristic-zero certification.
"""
import argparse, json, sys, time
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/M16')
from vj import Stage

def modq(q,p):
    q=Q(q); return q.numerator*pow(q.denominator,-1,p)%p

def coefficients(kind,q,L):
    q=Q(q)
    if kind=='power':
        a=Q(1);out=[]
        for k in range(L+1):
            out.append(a);a=a*(q-k)/(k+1)
        return out
    if kind=='exp':return [q**k/Q(factorial(k)) for k in range(L+1)]
    if kind=='log':return [Q(0)]+[Q((-1)**(k-1),k) for k in range(1,L+1)]
    if kind=='quadratic_cubic':return [Q(0),Q(1),Q(1,2),q/Q(6)]+[Q(0)]*(L-3)
    raise ValueError(kind)

def seed(S,kind,q,phase=1):
    R=S.R;p=S.p;chi=R.zero();u=[R.zero() for _ in range(3)]
    aa=coefficients(kind,q,S.L)
    # Re[(1+i phase) f(1+x+i y)] for powers/log; exp about 0.
    for k in range(1,S.L+1):
        for j in range(k+1):
            real=[1,-phase,-1,phase][j%4]
            chi[R.idx[k-j,j,0]]=modq(aa[k]*comb(k,j)*real,p)
    chi[R.idx[0,0,1]]=1;u[2][0]=1
    X=S.pack(chi,u)
    assert np.array_equal(S.fields(X)[0],chi)
    assert not np.any(S.residual(X))
    return X

def units(S,X):
    R=S.R;p=S.p;chi,_=S.fields(X);B=[R.d(chi,i) for i in range(3)]
    F=R.red(sum(R.mul(v,v) for v in B));df=[R.d(F,i) for i in range(3)]
    G=R.red(sum(R.mul(B[i],df[i]) for i in range(3)));dg=[R.d(G,i) for i in range(3)]
    a,b,c=([int(v[0]) for v in w] for w in (df,dg,B))
    W=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))%p
    return int(G[0]),W

def diagnostic(S,X,full=False):
    p=S.p;G,W=units(S,X)
    if not G or not W:return dict(G=G,W=W,status='outside_U_modp')
    J=S.jacobian(X);M=nmod_mat(J.tolist(),p);r=M.rank();target=S.nunk-(3*S.L+14)
    rec=dict(G=G,W=W,rank=r,target=target,nullity=S.nunk-r,
             status='maximal_Q' if r==target else 'exception_modp')
    assert r<=target
    if full or r!=target:
        N,k=M.nullspace();V=np.array([[int(N[i,j]) for j in range(k)] for i in range(S.nunk)],dtype=np.int64)
        rec['low_projection_rank']=nmod_mat(V[S.collev<=S.L-2].tolist(),p).rank()
        rec['low_symmetric_dimension']=2*(S.L-2)+6
        strains=np.asarray([S.strain(V[:,j]) for j in range(k)],dtype=np.int64).transpose(1,2,0)
        rec['strain_projection_rank']={str(d):nmod_mat(strains[:,S.R.deg<=d,:].reshape(-1,k).tolist(),p).rank() for d in range(min(3,S.L-2)+1)}
    return rec

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--levels',default='9');ap.add_argument('--kind',default='all')
    ap.add_argument('--values',default='-5,-3,-2,-1,-1/2,1/3,1/2,2/3,3/2,2,3,4,5,6')
    ap.add_argument('--out',default='profile_scan');args=ap.parse_args();out=[]
    cases=[('power',q) for q in args.values.split(',')]+[('exp','1'),('log','0')]+[('quadratic_cubic',q) for q in ['-3','-2','-1','0','1','2','3']]
    if args.kind!='all':cases=[(args.kind,q) for q in args.values.split(',')]
    for L in map(int,args.levels.split(',')):
        S=Stage(L,args.prime)
        for kind,q in cases:
            t=time.time();X=seed(S,kind,q);rec=dict(kind=kind,q=q,L=L,prime=args.prime,**diagnostic(S,X))
            rec['seconds']=round(time.time()-t,3);out.append(rec);print(json.dumps(rec),flush=True)
            Path(f'swarm/X17/runs/{args.out}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
