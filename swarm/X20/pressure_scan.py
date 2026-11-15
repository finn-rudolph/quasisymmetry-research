"""Exact Taylor germs and rank certificates for a pressure continuation.

Read-only imports of X18/M19. All saved artifacts are in X20/runs.
No inferred characteristic-zero upper bound from modular rank alone.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
from flint import nmod_mat

sys.path.insert(0, 'swarm/X18')
from seeds import Cart, scalar, diagnostics
from linearize import jacobian, directional
from certify_ranks import pivots


def binomial_power(R, x, exponent, prime):
    """x(0)=1, rational exponent; ordinary truncated Taylor coefficients."""
    assert x[0] == 1
    one=R.zero(); one[0]=1
    delta=R.red(x-one); power=one.copy(); result=one.copy()
    coeff=Fraction(1)
    for k in range(1,max(map(sum,R.mons))+1):
        coeff *= (Fraction(exponent)-k+1)/k
        power=R.mul(power,delta)
        result=R.red(result+scalar(coeff,prime)*power)
    return result


def seed(L, prime=32003, *, lam='1', k='1', c='1', b='0', R0='3/5', z0='4/5'):
    """psi=-k rho-lam R^4/8-b R^2/2, P'=lam, I=c.

    Requires R0^2+z0^2=1 to use a rational binomial centre.
    B_R=-k z/(R rho), B_phi=c/R, B_z=k/rho+lam R^2/2+b.
    """
    assert Fraction(R0)**2+Fraction(z0)**2 == 1
    S=Cart(L,p=prime); R=S.R
    red,mul=R.red,R.mul
    one=R.zero();one[0]=1
    x=R.zero(); x[0]=scalar(R0,prime); x[R.idx[(1,0,0)]]=1
    y=R.zero(); y[R.idx[(0,1,0)]]=1
    z=R.zero(); z[0]=scalar(z0,prime); z[R.idx[(0,0,1)]]=1
    q=red(mul(x,x)+mul(y,y)); qi=R.inverse(q)
    rr=red(q+mul(z,z));rho=binomial_power(R,rr,Fraction(1,2),prime)
    rhoi=binomial_power(R,rr,Fraction(-1,2),prime)
    ll,kk,cc,bb=[scalar(t,prime) for t in (lam,k,c,b)]
    a=red(-kk*mul(z,mul(qi,rhoi))); t=red(cc*qi)
    B=[red(mul(a,x)-mul(t,y)),red(mul(a,y)+mul(t,x)),
       red(kk*rhoi+scalar(Fraction(lam)/2,prime)*q+bb*one)]
    psi=red(-kk*rho-scalar(Fraction(lam)/8,prime)*mul(q,q)
            -scalar(Fraction(b)/2,prime)*q)
    pp=red(ll*psi); pp[0]=0
    cv=np.zeros(L+1,dtype=S.dt);dv=np.zeros(L+1,dtype=S.dt)
    cv[0]=scalar(Fraction(lam)*Fraction(c),prime)
    return S,S.pack(pp,B,cv,dv)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--levels',default='9')
    ap.add_argument('--primes',default='32003')
    ap.add_argument('--lambdas',default='1,-1,2,-2,1/2,-1/2,4,-4')
    ap.add_argument('--c',default='1');ap.add_argument('--k',default='1')
    ap.add_argument('--b',default='0')
    ap.add_argument('--out',default='pressure_scan')
    args=ap.parse_args(); records=[]
    Path('swarm/X20/runs').mkdir(exist_ok=True)
    for lam in args.lambdas.split(','):
        for L in map(int,args.levels.split(',')):
            for prime in map(int,args.primes.split(',')):
                start=time.time()
                pars=dict(lam=lam,c=args.c,k=args.k,b=args.b)
                S,X=seed(L,prime,**pars);dg=diagnostics(S,X)
                assert dg['residual_max']==0,dg
                if not dg['G'] or not any(dg['invariant_cross']) or not dg['C0'] or not any(dg['gradp0']):
                    records.append(dict(L=L,prime=prime,parameters=pars,guard_failure=dg))
                    continue
                A=jacobian(S,X)
                rng=np.random.default_rng(L+2011)
                v=rng.integers(0,prime,S.nunk,dtype=np.int64)
                assert np.array_equal(A@v%prime,directional(S,X,v))
                cols=pivots(nmod_mat(A.tolist(),prime))
                rows=pivots(nmod_mat(A[:,cols].T.tolist(),prime))
                det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),prime).det())
                assert det
                rec=dict(L=L,prime=prime,parameters=pars,rank=len(cols),
                         expected_rank=S.nunk-(5*L+13),nullity=S.nunk-len(cols),
                         rows=rows,columns=cols,determinant_residue=det,
                         matrix_sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest(),
                         seed_checks=dg,dual_derivative_agrees=True,
                         seconds=round(time.time()-start,3))
                records.append(rec)
                print(json.dumps({key:value for key,value in rec.items() if key not in ('rows','columns','seed_checks')}),flush=True)
                Path(f'swarm/X20/runs/{args.out}.json').write_text(json.dumps(records,indent=2)+'\n')

if __name__=='__main__':main()
