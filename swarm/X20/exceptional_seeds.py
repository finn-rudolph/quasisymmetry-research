"""Rational Taylor generators for exact exceptional pressure backgrounds."""
from fractions import Fraction
import sys
import numpy as np
from pressure_scan import Cart,scalar,binomial_power


def rotation_seed(L,prime=32003):
    """t²=4z²-2R² near (2,0,-3/2), ψ=t/2, p=-3/(2t²)+3/2."""
    S=Cart(L,p=prime);R=S.R;red,mul=R.red,R.mul
    one=R.zero();one[0]=1
    x=R.zero();x[0]=2;x[R.idx[(1,0,0)]]=1
    y=R.zero();y[R.idx[(0,1,0)]]=1
    z=R.zero();z[0]=scalar('-3/2',prime);z[R.idx[(0,0,1)]]=1
    q=red(mul(x,x)+mul(y,y));qi=R.inverse(q)
    tt=red(4*mul(z,z)-2*q);ti=binomial_power(R,tt,Fraction(-1,2),prime)
    a=red(2*mul(z,mul(qi,ti)))
    B=[red(mul(a,x)-mul(qi,y)),red(mul(a,y)+mul(qi,x)),ti]
    pp=red(scalar('-3/2',prime)*R.inverse(tt));pp[0]=0
    cv=np.zeros(L+1,dtype=S.dt);dv=cv.copy();cc=Fraction(6)
    for n in range(L+1):
        if n:cc*= (Fraction(3,2)-n+1)*Fraction(-2,3)/n
        cv[n]=scalar(cc,prime)
    return S,S.pack(pp,B,cv,dv)


def translation_seed(L,prime=32003,mu='1'):
    """Inverse Gaussian H+iT=w, ψ=1-T, I=1+μψ, p=(1-I²)/2."""
    sys.path.insert(0,'swarm/X17')
    from gaussian import series,holpoly
    S=Cart(L,p=prime);R=S.R;red,mul=R.red,R.mul
    one=R.zero();one[0]=1
    w,q,_=series(L);wp=holpoly(w);qp=holpoly(q)
    H=R.zero();T=R.zero();re=R.zero();im=R.zero()
    for m,cc in wp.items():
        if m in R.idx:H[R.idx[m]]=scalar(cc[0],prime);T[R.idx[m]]=scalar(cc[1],prime)
    for m,cc in qp.items():
        if m in R.idx:re[R.idx[m]]=scalar(cc[0],prime);im[R.idx[m]]=scalar(cc[1],prime)
    mm=scalar(mu,prime);psi=red(one-T);I=red(one+mm*psi)
    pp=red(-scalar('1/2',prime)*mul(I,I));pp[0]=0
    cv=np.zeros(L+1,dtype=S.dt);dv=cv.copy()
    cv[0]=(-mm)%prime;cv[1]=2*mm%prime;dv[0]=mm
    return S,S.pack(pp,[re,red(-im),I],cv,dv)


if __name__=='__main__':
    import argparse,json,time,hashlib
    from pathlib import Path
    from flint import nmod_mat
    from pressure_scan import diagnostics,jacobian,directional,pivots
    ap=argparse.ArgumentParser();ap.add_argument('--levels',default='9,10,11')
    ap.add_argument('--primes',default='32003,32009');ap.add_argument('--cases',default='rotation,translation')
    ap.add_argument('--mu',default='1');args=ap.parse_args();out=[]
    for name in args.cases.split(','):
        for L in map(int,args.levels.split(',')):
            for prime in map(int,args.primes.split(',')):
                start=time.time();maker=rotation_seed if name=='rotation' else translation_seed
                S,X=maker(L,prime,**({} if name=='rotation' else dict(mu=args.mu)))
                dg=diagnostics(S,X);assert dg['residual_max']==0,dg
                assert dg['G'] and any(dg['invariant_cross']) and dg['C0']
                A=jacobian(S,X);rng=np.random.default_rng(L+2020)
                v=rng.integers(0,prime,S.nunk,dtype=np.int64)
                assert np.array_equal(A@v%prime,directional(S,X,v))
                cols=pivots(nmod_mat(A.tolist(),prime));rows=pivots(nmod_mat(A[:,cols].T.tolist(),prime))
                det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),prime).det());assert det
                rec=dict(case=name,L=L,prime=prime,mu=args.mu,rank=len(cols),nullity=S.nunk-len(cols),
                         symmetric_tail_dimension=5*L+13,excess=S.nunk-len(cols)-(5*L+13),
                         rows=rows,columns=cols,determinant_residue=det,seed_checks=dg,
                         matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                         dual_derivative_agrees=True,seconds=round(time.time()-start,3))
                out.append(rec);print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns','seed_checks')}),flush=True)
                Path('swarm/X20/runs/exceptional_ranks.json').write_text(json.dumps(out,indent=2)+'\n')
