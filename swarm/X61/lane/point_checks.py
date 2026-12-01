"""Differentiate I and evaluate the original polynomial around both rejected returns."""
import json
from decimal import Decimal as D,getcontext
from pathlib import Path
import mpmath as mp
from precision import series,sample,phat
from precision_b import integrate

def Iprime(Y,p):
    k,m,x,y,S,A=Y[:6];a,g,c=p;u=1/(k*k)
    J=series(Y[:6],p,D(1),2)
    xp,yp=J[2][1],J[3][1]
    R1=2*(x*xp+y*yp)
    R2=2*(xp*xp+yp*yp+2*x*J[2][2]+2*y*J[3][2])
    return -2*u*x*R1+u*R2+xp/2-2*a*u*y
def main():
    mp.mp.dps=60;getcontext().prec=66
    for mode in ['A','B']:
        fn='precision.json' if mode=='A' else 'precision_b.json'
        P=json.loads(Path('runs',fn).read_text())['P']
        Z,p=(sample(P,192,52,nkeep=64) if mode=='A' else integrate(P,384,58,nkeep=64))
        A=[phat(z,p) for z in Z];f=(-A[0].real/4 if mode=='A' else mp.mpf(0))
        obs=[v.real+4*f for v in A]
        print(json.dumps(dict(case=mode,points=len(Z),f=mp.nstr(f,23),
             Iprime_max=str(max(abs(Iprime(z,p)) for z in Z)),
             imag_max=mp.nstr(max(abs(v.imag) for v in A),13),
             real_min=mp.nstr(min(obs),16),real_max=mp.nstr(max(obs),16))))
if __name__=='__main__':main()
