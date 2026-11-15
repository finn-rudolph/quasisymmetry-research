"""Exact regular screw-axis symmetric seeds. No runs or writes on import.

All Python execution must use swarm/sw run X17. Parent schedules runs.
Coefficients use rational Bessel/Taylor recurrences, no special functions.
"""
from fractions import Fraction
from math import comb, factorial
import sys
import numpy as np
sys.path.insert(0, 'swarm/M16')
from vj import Stage


def potential_coefficients(L, q=1, c=1, cos=(1, 1), sin=(0, 1)):
    """Return Taylor coefficients at screw axis for chi_z's unit drift.

    K=(-c*q*y,c*q*x,c), K chi=1. cos[m-1],sin[m-1] multiply
    normalized regular screw harmonics of azimuthal order m.
    """
    q, c = Fraction(q), Fraction(c)
    if not c:
        raise ValueError('nonzero axial component required')
    out = {(0, 0, 1): 1/c}
    for m in range(1, max(len(cos), len(sin))+1):
        aa = Fraction(cos[m-1]) if m <= len(cos) else Fraction(0)
        bb = Fraction(sin[m-1]) if m <= len(sin) else Fraction(0)
        if not aa and not bb:
            continue
        radial = Fraction(1)
        for j in range((L-m)//2 + 1):
            if j:
                radial *= Fraction(m*m)*q*q/Fraction(4*j*(m+j))
            for k in range(L-m-2*j+1):
                fac = radial*(m*q)**k/factorial(k)
                for b in range(m+1):
                    phase = (b-k)%4
                    weight = (aa, bb, -aa, -bb)[phase]
                    if not weight:
                        continue
                    angular = fac*comb(m,b)*weight
                    for ell in range(j+1):
                        mon = (m-b+2*(j-ell),b+2*ell,k)
                        out[mon] = out.get(mon,Fraction(0))+angular*comb(j,ell)
    return {m:a for m,a in out.items() if a}


def seed(L, q=1, c=1, cos=(1,1), sin=(0,1), p=32003, stage=None):
    S = stage or Stage(L,p)
    R = S.R
    def scalar(a):
        a=Fraction(a)
        return a.numerator*pow(a.denominator,-1,p)%p if p else float(a)
    chi=R.zero()
    for m,a in potential_coefficients(L,q,c,cos,sin).items():
        chi[R.idx[m]]=scalar(a)
    u=[R.zero(),R.zero(),R.zero()]
    u[0][R.idx[(0,1,0)]]=scalar(-Fraction(c)*Fraction(q))
    u[1][R.idx[(1,0,0)]]=scalar(Fraction(c)*Fraction(q))
    u[2][0]=scalar(c)
    X=S.pack(chi,u)
    reconstructed,_=S.fields(X)
    if p:
        assert np.array_equal(chi%p,reconstructed%p), 'harmonic assembly mismatch'
        assert not np.any(S.residual(X)), 'screw witness residual'
    return S,X
