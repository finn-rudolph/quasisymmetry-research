"""Exact rational symmetric MHS germs for X18.

Every write by the optional CLI stays in X18.  Imports are read-only.
The variables returned by ``seed`` use M19 Cart's ordinary Taylor convention.
For rational a,b,c,h,z0 every coefficient is rational; modular evaluation is
the reduction of those coefficients, with denominators explicit in series.
"""
from fractions import Fraction
from pathlib import Path
import argparse
import json
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'M19'))
from cart import Cart


def scalar(q, prime):
    q = Fraction(q)
    return (q.numerator * pow(q.denominator, -1, prime)) % prime if prime else float(q)


def seed(L, prime=32003, *, h=0, c=2, a=1, b=0, z0=0):
    """Return (Cart, X) for an exact screw-symmetric MHS germ.

    Cylindrical coordinates, near (R,phi,z)=(1,0,z0), l=log R,
    w=z-h phi, K=partial_phi+h partial_z:

      B_R = a (R+2h²l/R)
      B_phi = -hR/2+(c+2ahw-hb)/R
      B_z = R²/2-2aw+b
      p = a(R²+2h²l)w-R⁴/8-h²R²/4+hc l-bR²/2-bh²l - const.

    Then curl B=-K, div B=0, B.K=c, B cross K=grad p.
    Consequently u=K, C(p)=c, D(p)=0 solves the full one-system.
    """
    S = Cart(L, p=prime)
    R = S.R
    red, mul = R.red, R.mul
    one = R.zero(); one[0] = 1
    xx = one.copy(); xx[R.idx[(1,0,0)]] = 1
    yy = R.zero(); yy[R.idx[(0,1,0)]] = 1
    zz = R.zero(); zz[0] = scalar(z0, prime); zz[R.idx[(0,0,1)]] = 1
    aa, bb, cc, hh = (scalar(q, prime) for q in (a,b,c,h))
    half, quarter, eighth = (scalar(q,prime) for q in ('1/2','1/4','1/8'))
    q = red(mul(xx,xx)+mul(yy,yy)); qi = R.inverse(q)
    dq = red(q-one)
    logq = R.zero(); power = one.copy()
    for k in range(1,L+1):
        power = mul(power,dq)
        logq = red(logq+scalar(Fraction((-1)**(k+1),k),prime)*power)
    ell = red(half*logq)
    tan = mul(yy,R.inverse(xx)); tan2 = mul(tan,tan)
    phi = R.zero(); power = tan.copy()
    for k in range((L+1)//2):
        phi = red(phi+scalar(Fraction((-1)**k,2*k+1),prime)*power)
        power = mul(power,tan2)
    w = red(zz-hh*phi)
    # Reduce scalar products individually to avoid int64 overflow at large p.
    h2 = int(hh)*int(hh)%prime if prime else hh*hh
    ah = int(aa)*int(hh)%prime if prime else aa*hh
    hb = int(hh)*int(bb)%prime if prime else hh*bb
    hc = int(hh)*int(cc)%prime if prime else hh*cc
    bh2 = int(bb)*int(h2)%prime if prime else bb*h2
    radial = red(aa*red(one+2*h2*mul(ell,qi)))
    azimuthal = red(-hh*half*one+mul(red((cc-hb)*one+2*ah*w),qi))
    B = [red(mul(radial,xx)-mul(azimuthal,yy)),
         red(mul(radial,yy)+mul(azimuthal,xx)),
         red(half*q-2*aa*w+bb*one)]
    pp = red(aa*mul(red(q+2*h2*ell),w)-eighth*mul(q,q)
             -scalar(Fraction(h)**2/4,prime)*q+hc*ell
             -scalar(Fraction(b)/2,prime)*q-bh2*ell)
    pp[0] = 0
    cv = np.zeros(L+1,dtype=S.dt); cv[0] = cc
    dv = np.zeros(L+1,dtype=S.dt)
    X = S.pack(pp,B,cv,dv)
    return S,X


def diagnostics(S,X):
    f = S.fields(X)
    F = f['F']; G = S.adv(f['B'],F)
    cross = S.cross(S.grad(F),S.grad(G))
    p = S.p
    strain = [[S.R.d(f['u'][j],i)[0]+S.R.d(f['u'][i],j)[0]
               for j in range(3)] for i in range(3)]
    if p:
        strain = [[int(v)%p for v in row] for row in strain]
    return dict(residual_max=int(np.max(S.residual(X))) if p else float(np.max(np.abs(S.residual(X)))),
                G=int(G[0]) if p else float(G[0]),
                invariant_cross=[int(v[0]) if p else float(v[0]) for v in cross],
                strain_twice=strain,
                B0=[int(v[0]) if p else float(v[0]) for v in f['B']],
                gradp0=[int(v[0]) if p else float(v[0]) for v in f['gp']],
                C0=int(f['C'][0]) if p else float(f['C'][0]))


def scaled_seed(L, prime=32003, *, c=1, amplitude_x=1, amplitude_y=2):
    """Translation-symmetric equilibrium with a non-Killing witness on U.

    psi=A exp(x)+B exp(y), Bfield=(-B exp(y),A exp(x),c),
    p=((A+B)^2-psi^2)/2, u=-psi partial_z,
    C(p)=-c(A+B) sqrt(1-2p/(A+B)^2), D=0.
    At A=1,B=2, G(0)=4 and grad F cross grad G=(0,0,24).
    """
    S=Cart(L,p=prime); R=S.R; red,mul=R.red,R.mul
    one=R.zero(); one[0]=1
    ex=R.zero(); ey=R.zero(); factorial=1
    for k in range(L+1):
        if k: factorial*=k
        ex[R.idx[(k,0,0)]]=scalar(Fraction(amplitude_x)/factorial,prime)
        ey[R.idx[(0,k,0)]]=scalar(Fraction(amplitude_y)/factorial,prime)
    psi=red(ex+ey); half=scalar('1/2',prime)
    pp=red(-half*mul(psi,psi)); pp[0]=0
    Bfield=[red(-ey),ex,scalar(c,prime)*one]
    cv=np.zeros(L+1,dtype=S.dt); dv=np.zeros(L+1,dtype=S.dt)
    ss=Fraction(amplitude_x)+Fraction(amplitude_y)
    coeff=-Fraction(c)*ss
    for n in range(L+1):
        if n:
            coeff*=Fraction(3-2*n,2*n)*(-2/ss**2)
        cv[n]=scalar(coeff,prime)
    X=S.pack(pp,Bfield,cv,dv)
    return S,X


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--L',type=int,default=7)
    ap.add_argument('--primes',default='32003,32009')
    args=ap.parse_args(); records=[]
    cases=[dict(h=0),dict(h=1),dict(h='1/2',c=2,a='3/2',b='1/3',z0='1/5')]
    for prime in map(int,args.primes.split(',')):
        for pars in cases:
            S,X=seed(args.L,prime,**pars); d=diagnostics(S,X)
            assert d['residual_max']==0,d
            assert d['G'] and any(d['invariant_cross']),d
            assert not any(v for row in d['strain_twice'] for v in row),d
            rec=dict(L=args.L,prime=prime,parameters=pars,**d)
            records.append(rec); print(json.dumps(rec),flush=True)
        S,X=scaled_seed(args.L,prime); d=diagnostics(S,X)
        assert d['residual_max']==0,d
        assert d['G'] and any(d['invariant_cross']),d
        assert any(v for row in d['strain_twice'] for v in row),d
        print(json.dumps(dict(L=args.L,prime=prime,seed='flux_scaled',**d)),flush=True)
    print('EXACT MODULAR MHS SEED CHECKS PASSED',flush=True)


if __name__=='__main__':
    main()
