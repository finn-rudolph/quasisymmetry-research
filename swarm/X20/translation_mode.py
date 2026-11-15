"""Exact analytic tangent at the Gaussian pressure exception.

All formulas and the Poisson lift are proved in translation_pressure.md.
Uses ordinary Taylor coefficients and exact modular arithmetic. Imports
other lanes read-only; CLI writes only under X20/runs.
"""
from fractions import Fraction
from pathlib import Path
import argparse
import json
import sys
import numpy as np

from exceptional_seeds import translation_seed
from pressure_scan import scalar, jacobian, directional


def mode_data(S, X):
    """Return (Cartesian tangent, analytic witness, flux tangent, checks).

    The seed must be exceptional_seeds.translation_seed with nonzero mu.
    The profiles C(p), D(p) are held fixed in the tangent.
    """
    sys.path.insert(0, 'swarm/X17')
    from gaussian import series, holpoly
    R, prime, L = S.R, S.p, S.L
    red, mul = R.red, R.mul
    assert prime and prime <= 65521
    one = R.zero(); one[0] = 1
    z = R.zero(); z[R.idx[(0, 0, 1)]] = 1
    _, _, cv, dv = S.unpack(X)
    mu = int(dv[0]); assert mu
    mui = pow(mu, -1, prime)
    half = scalar(Fraction(1, 2), prime)

    ws, qs, _ = series(L)
    wp, qp = holpoly(ws), holpoly(qs)
    H, T, re, im = (R.zero() for _ in range(4))
    for m, c in wp.items():
        if m in R.idx:
            H[R.idx[m]] = scalar(c[0], prime)
            T[R.idx[m]] = scalar(c[1], prime)
    for m, c in qp.items():
        if m in R.idx:
            re[R.idx[m]] = scalar(c[0], prime)
            im[R.idx[m]] = scalar(c[1], prime)
    psi = red(one-T)
    I = red(one+mu*psi)
    Ii = R.inverse(I)
    qnorm = red(mul(re,re)+mul(im,im))
    qni = R.inverse(qnorm)
    vx = red(-half*mul(red(mul(T,re)+mul(H,im)), qni))
    vy = red(half*mul(red(mul(T,im)-mul(H,re)), qni))
    logI = R.zero(); power = one.copy(); dI = red(I-one)
    for n in range(1, L+1):
        power = mul(power,dI)
        logI = red(logI+scalar(Fraction((-1)**(n+1), n),prime)*power)
    rr = red(one-mui*logI)
    v = [vx,vy,rr]
    B = [re,red(-im),I]

    # In this harmonic-flux family the scalar GS linearization is just Lap.
    rhs = red(-mul(I,red(mul(H,H)+mul(T,T)))-mul(qnorm,Ii)
              +2*mu*mul(I,rr))
    q0 = R.zero()
    # q0(x,0)=q0_y(x,0)=0. Process y degree upwards, so the x
    # derivative term in each Poisson coefficient has already been found.
    for j in range(L-1):
        for i in range(L-j-1):
            source = int(rhs[R.idx[(i,j,0)]])
            old = int(q0[R.idx[(i+2,j,0)]])
            q0[R.idx[(i,j+2,0)]] = ((source-(i+2)*(i+1)*old)
                                      *pow((j+2)*(j+1),-1,prime))%prime
    A = S.adv(v,psi)
    q = red(q0-mul(z,A))
    bracket = [red(S.adv(v,B[k])-S.adv(B,v[k])) for k in range(3)]
    b0 = [red(mul(I,vx)-mul(rr,B[0])-R.d(q0,1)),
          red(mul(I,vy)-mul(rr,B[1])+R.d(q0,0)),
          red(mu*q0-mul(B[0],vx)-mul(B[1],vy)-mul(I,rr))]
    b = [red(b0[k]-mul(z,bracket[k])) for k in range(3)]
    dp = red(-mu*mul(I,q))
    zero_profile = np.zeros(L+1,dtype=S.dt)
    tangent = S.pack(dp,b,zero_profile,zero_profile.copy())

    def lowzero(a,degree):
        return all(int(a[R.idx[m]])%prime == 0
                   for m in R.mons if sum(m)<=degree)
    assert lowzero(red(S.lap(q0)-rhs),L-2)
    assert lowzero(S.div(v),L-1)
    strainB = [red(sum(mul(red(R.d(v[i],j)+R.d(v[j],i)),B[j])
                      for j in range(3))) for i in range(3)]
    assert all(lowzero(x,L-1) for x in strainB)
    # Independently recover the one-system delta-u from the Cartesian data,
    # rather than merely reporting strain of the prescribed v.
    f=S.fields(X); dF=red(2*S.dot(f['B'],b))
    dC=mul(f['dC'],dp)
    cross1=S.cross(S.grad(dp),f['B']);cross2=S.cross(f['gp'],b)
    du=[mul(f['Fi'],red(mul(dC,f['B'][k])+mul(f['C'],b[k])
                       +cross1[k]+cross2[k]-mul(f['u'][k],dF)))
        for k in range(3)]
    expected=[red(-mu*mul(I,v[k])) for k in range(3)]
    expected[2]=red(expected[2]-int(mu*mu%prime)*q)
    assert all(lowzero(red(du[k]-expected[k]),L-2) for k in range(3))
    strain2=[[int(R.d(v[i],j)[0]+R.d(v[j],i)[0])%prime
              for j in range(3)] for i in range(3)]
    assert any(x for row in strain2 for x in row)
    return tangent, v, q, dict(normalized_strain_twice=strain2,
                              poisson_checked_through=L-2,
                              witness_checked_through=L-2)


def mode(S,X):
    """Cartesian all-order-mode truncation for root's rank/Hessian tools."""
    return mode_data(S,X)[0]


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--levels',default='9,10,11')
    ap.add_argument('--primes',default='32003,32009')
    ap.add_argument('--mu',default='1')
    args=ap.parse_args(); records=[]
    for L in map(int,args.levels.split(',')):
        for prime in map(int,args.primes.split(',')):
            S,X=translation_seed(L,prime,mu=args.mu)
            V,_,_,checks=mode_data(S,X)
            dual=directional(S,X,V)
            assert not np.any(dual),np.nonzero(dual)[0][:8]
            A=jacobian(S,X)
            assert not np.any(A@V%prime)
            record=dict(L=L,prime=prime,mu=args.mu,all_linear_rows_zero=True,
                        dual_jacobian_agree=True,**checks)
            records.append(record);print(json.dumps(record),flush=True)
    Path('swarm/X20/runs/translation_mode_checks.json').write_text(
        json.dumps(records,indent=2)+'\n')


if __name__=='__main__':main()
