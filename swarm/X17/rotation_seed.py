"""Exact rational jets of chi=phi+asinh(z/R) and its exceptional mode.

No writes/runs on import. All execution must use swarm/sw run X17.
The Cartesian expansion point is (3/5,0,4/5), with spherical radius 1.
"""
import argparse,json,sys,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/M16')
from vj import Stage
from profile_scan import modq,diagnostic
from gaussian import packq

ONE={(0,0,0):Q(1)}
ZERO={}

def add(*polys):
    out={}
    for p in polys:
        for m,a in p.items():out[m]=out.get(m,Q(0))+a
    return {m:a for m,a in out.items() if a}

def scale(p,a):return {m:Q(a)*v for m,v in p.items() if a*v}

def mul(p,q,N):
    out={}
    for m,a in p.items():
        for n,b in q.items():
            t=tuple(m[i]+n[i] for i in range(3))
            if sum(t)<=N:out[t]=out.get(t,Q(0))+a*b
    return {m:a for m,a in out.items() if a}

def power(p,exponent,N):
    """Binomial expansion p**exponent; p0=1 for fractional exponent."""
    exponent=Q(exponent);p0=p.get((0,0,0),Q(0))
    assert p0
    if exponent.denominator!=1:
        assert p0==1
        constant=Q(1)
    else:constant=p0**exponent.numerator
    delta=scale(add(p,scale(ONE,-p0)),1/p0)
    term=ONE;factor=constant;out=scale(ONE,factor)
    for k in range(1,N+1):
        term=mul(term,delta,N)
        factor*= (exponent-k+1)/k
        out=add(out,scale(term,factor))
    return out

def integrate_gradient(B,L):
    """Exact radial homotopy integral, constant suppressed."""
    out={}
    for i,bi in enumerate(B):
        for m,a in bi.items():
            n=list(m);n[i]+=1;n=tuple(n)
            if sum(n)<=L:out[n]=out.get(n,Q(0))+a/Q(sum(n))
    return {m:a for m,a in out.items() if a}

def derivative(p,i):
    out={}
    for m,a in p.items():
        if m[i]:
            n=list(m);n[i]-=1;out[tuple(n)]=a*m[i]
    return out

def truncate(p,N):return {m:a for m,a in p.items() if sum(m)<=N}

def legendre_coefficients(N,c0,initial):
    c0=Q(c0);a=[Q(initial[0]),Q(initial[1])]+[Q(0)]*max(0,N-1)
    for n in range(N-1):
        a[n+2]=(2*c0*(n+1)**2*a[n+1]+(n*(n+1)-6)*a[n])/((1-c0*c0)*(n+2)*(n+1))
    return a[:N+1]

def compose(coefficients,delta,N):
    out={};term=ONE
    for a in coefficients:
        out=add(out,scale(term,a));term=mul(term,delta,N)
    return out

def seed_polys(L,R0=Q(3,5),z0=Q(4,5),initial=None):
    N=L-1;R0=Q(R0);z0=Q(z0)
    assert R0 and R0*R0+z0*z0==1
    xx={(0,0,0):R0,(1,0,0):Q(1)}
    yy={(0,1,0):Q(1)}
    zz={(0,0,0):z0,(0,0,1):Q(1)}
    rr2=add(mul(xx,xx,L),mul(yy,yy,L))
    rad2=add(rr2,mul(zz,zz,L))
    iR2=power(rr2,-1,N);ir=power(rad2,Q(-1,2),N)
    ir5=power(rad2,Q(-5,2),N);ir6=power(rad2,-3,N)
    izR=mul(mul(zz,iR2,N),ir,N)
    B=[add(scale(mul(xx,izR,N),-1),scale(mul(yy,iR2,N),-1)),
       add(scale(mul(yy,izR,N),-1),mul(xx,iR2,N)),ir]
    chi=integrate_gradient(B,L)
    phi=integrate_gradient([scale(mul(yy,iR2,N),-1),mul(xx,iR2,N),{}],L)
    if initial == 'third':
        ell=integrate_gradient([mul(xx,iR2,N),mul(yy,iR2,N),{}],L)
        h=add(scale(ell,2),scale(ONE,-3))
        zzoverr=mul(zz,ir,N)
        v=[add(mul(xx,zzoverr,N),scale(mul(yy,ell,N),-2)),
           add(mul(yy,zzoverr,N),scale(mul(xx,ell,N),2)),
           scale(mul(add(scale(rr2,3),scale(mul(zz,zz,L),2)),ir,N),-1)]
    elif initial is None:
        h=scale(mul(add(scale(mul(zz,zz,L),2),scale(rr2,-1)),ir5,N),Q(1,3))
        radial=scale(mul(mul(zz,rr2,N),ir6,N),-1)
    else:
        cc=mul(zz,ir,N);delta=add(cc,scale(ONE,-z0))
        aa=legendre_coefficients(N+1,z0,initial)
        yyval=compose(aa,delta,N)
        yyprime=compose([aa[k+1]*(k+1) for k in range(N+1)],delta,N)
        h=mul(yyval,power(rad2,Q(-3,2),N),N)
        radial=scale(mul(mul(rr2,yyprime,N),ir5,N),Q(-1,2))
    f=scale(mul(phi,h,L),-1)
    K=[scale(yy,-1),xx,{}]
    if initial != 'third':
        toroidal=h
        v=[add(mul(radial,xx,N),scale(mul(toroidal,yy,N),-1)),
           add(mul(radial,yy,N),mul(toroidal,xx,N)),
           mul(radial,zz,N)]
    # Independent exact-Q gradient/harmonic checks before packing.
    for i in range(3):assert derivative(chi,i)==B[i], 'potential integration'
    lap=add(*(derivative(derivative(chi,i),i) for i in range(3)))
    assert not lap, 'chi harmonic'
    lapf=add(*(derivative(derivative(f,i),i) for i in range(3)))
    assert not lapf, 'mode harmonic'
    return chi,K,f,v

def seed(S,initial=None):
    chi,K,f,v=seed_polys(S.L,initial=initial)
    return (np.array([modq(x,S.p) for x in packq(S,chi,K)],dtype=np.int64),
            np.array([modq(x,S.p) for x in packq(S,f,v)],dtype=np.int64))

def nullspace(A,p):
    M=nmod_mat(A.tolist(),p);V,k=M.nullspace()
    return np.array([[int(V[i,j]) for j in range(k)] for i in range(M.ncols())],dtype=np.int64)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--levels',default='9,10,11,12')
    ap.add_argument('--prime',type=int,default=32003);ap.add_argument('--out',default='rotation_seed')
    ap.add_argument('--mixed',action='store_true');ap.add_argument('--mode',choices=['polynomial','first','second','third'],default='polynomial')
    args=ap.parse_args();out=[]
    for L in map(int,args.levels.split(',')):
        t=time.time();S=Stage(L,args.prime);initial={'polynomial':None,'first':(1,0),'second':(0,1),'third':'third'}[args.mode];X,e=seed(S,initial)
        assert not np.any(S.residual(X));J=S.jacobian(X);assert not np.any((J@e)%args.prime)
        q2=S.residual(e);q2[0]=(q2[0]+1)%args.prime
        r=nmod_mat(J.tolist(),args.prime).rank()
        ra=nmod_mat(np.column_stack((J,q2)).tolist(),args.prime).rank()
        rec=dict(L=L,prime=args.prime,mode=args.mode,mode_verified=True,pure_augmented_rank=ra,
                 second_order_consistent_modp=(r==ra),**diagnostic(S,X,True))
        if args.mixed:
            V=nullspace(J,args.prime)
            strains=np.array([np.asarray(S.strain(V[:,j]))[:,0] for j in range(V.shape[1])],dtype=np.int64).T
            C=nullspace(strains,args.prime);T=(V@C)%args.prime
            # Subtract constant linear div rows from Jacobian at e.
            D=(S.jacobian(e)-S.jacobian(np.zeros_like(e)))%args.prime
            mixed=(D@T)%args.prime
            rm=nmod_mat(np.column_stack((J,mixed)).tolist(),args.prime).rank()
            rma=nmod_mat(np.column_stack((J,mixed,q2)).tolist(),args.prime).rank()
            rec.update(base_strain_kernel_dim=T.shape[1],mixed_rank=rm-r,mixed_augmented_rank=rma-r,pure_outside_mixed=(rma>rm))
        rec['seconds']=round(time.time()-t,3);out.append(rec);print(json.dumps(rec),flush=True)
        Path(f'swarm/X17/runs/{args.out}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
