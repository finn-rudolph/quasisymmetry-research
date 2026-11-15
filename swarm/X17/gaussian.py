"""Rational jets of the analytic exceptional inverse-Gaussian seed."""
import argparse,json,sys,time
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/M16')
from vj import Stage
from profile_scan import modq,diagnostic

Z=(Q(0),Q(0));O=(Q(1),Q(0));I=(Q(0),Q(1))
def ca(a,b):return (a[0]+b[0],a[1]+b[1])
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cs(a,b):return (a[0]*b,a[1]*b)
def cj(a):return (a[0],-a[1])
def cpow(a,n):
    out=O
    for _ in range(n):out=cm(out,a)
    return out
def conv(a,b,k):
    r=Z
    for i in range(k+1):r=ca(r,cm(a[i],b[k-i]))
    return r

def series(N,w0=(1,1)):
    w=[Z]*(N+1);q=[Z]*(N+1);w[0]=tuple(map(Q,w0));q[0]=O
    for k in range(N):
        qq=[conv(q,q,j) for j in range(k+1)]
        q[k+1]=cs(conv(w,qq,k),Q(1,k+1));w[k+1]=cs(q[k],Q(1,k+1))
    iq=[O]+[Z]*N
    for k in range(1,N+1):
        s=Z
        for i in range(1,k+1):s=ca(s,cm(q[i],iq[k-i]))
        iq[k]=cs(s,-1)
    return w,q,iq

def holpoly(a,bar=False):
    d={}
    for k,z in enumerate(a):
        for j in range(k+1):
            c=cs(cm(z,cpow(I,j)),comb(k,j))
            if bar:c=cj(c)
            if c!=Z:d[k-j,j,0]=c
    return d
def polymul(a,b,N):
    out={}
    for m,c in a.items():
        for n,d in b.items():
            t=tuple(m[i]+n[i] for i in range(3))
            if sum(t)<=N:out[t]=ca(out.get(t,Z),cm(c,d))
    return out
def seed_polys(L,w0=(1,1)):
    w,q,iq=series(L,w0);wp=holpoly(w);vp=polymul(holpoly(w,True),holpoly(iq),L-1)
    vp={m:cm((Q(0),Q(-1,2)),c) for m,c in vp.items()}
    chi={m:c[0] for m,c in wp.items() if sum(m)>0 and c[0]};chi[0,0,1]=Q(1)
    K=[{}, {}, {(0,0,0):Q(1)}]
    f={(m[0],m[1],1):-c[1]/2 for m,c in wp.items() if sum(m)+1<=L and c[1]}
    v=[{m:c[j] for m,c in vp.items() if c[j]} for j in range(2)]
    v.append({m:c[1] for m,c in wp.items() if sum(m)<=L-1 and c[1]})
    return chi,K,f,v
def packq(S,chi,u):
    free=S.R.harmonic_basis()[2];X=[]
    for c in S.cols:
        X.append(chi.get(free[c[2]],Q(0)) if c[0]=='chi' else u[c[2]].get(S.R.mons[c[3]],Q(0)))
    return X
def seed(S):
    chi,K,f,v=seed_polys(S.L)
    X0q=packq(S,chi,K);X1q=packq(S,f,v)
    return (np.array([modq(x,S.p) for x in X0q],dtype=np.int64),
            np.array([modq(x,S.p) for x in X1q],dtype=np.int64))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--levels',default='6,7,8,9,10,11,12');ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--out',default='gaussian');args=ap.parse_args();out=[]
    for L in map(int,args.levels.split(',')):
        t=time.time();S=Stage(L,args.prime);X0,X1=seed(S);assert not np.any(S.residual(X0))
        J=S.jacobian(X0);assert not np.any((J@X1)%args.prime)
        # Bilinear forcing at amplitude squared; div variation is zero.
        Q2=S.residual(X1);Q2[0]=(Q2[0]+1)%args.prime
        M=nmod_mat(J.tolist(),args.prime);r=M.rank()
        ra=nmod_mat(np.column_stack((J,Q2)).tolist(),args.prime).rank()
        rec=dict(L=L,prime=args.prime,linearized_mode_verified=True,second_order_augmented_rank=ra,
                 second_order_consistent_modp=(r==ra),**diagnostic(S,X0,True))
        rec['seconds']=round(time.time()-t,3);out.append(rec);print(json.dumps(rec),flush=True)
        Path(f'swarm/X17/runs/{args.out}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
