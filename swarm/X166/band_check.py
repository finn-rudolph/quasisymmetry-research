"""Analytic end checks for the adaptive band algorithm. See topology.md."""
from __future__ import annotations
import sys
import traceback

import numpy as np

from well_band import search,from_real


def test(N,P,w,m,k,r,alpha,beta,nt=256,nu=128,tol=2.e-4):
    """Strength 1-h cos(t)+r h cos(m t+k phi+beta), t=theta-N phi-alpha."""
    h=.1
    rows=[[0,0,1.,0.],[1,N,-h*np.cos(alpha),-h*np.sin(alpha)]]
    if r:
        phase=beta-m*alpha
        rows.append([m,m*N-k,h*r*np.cos(phase),-h*r*np.sin(phase)])
    a=r*abs(m+k/w)
    print("N P w m k r alpha beta",N,P,w,m,k,r,alpha,beta,"slope ratio",a)
    d=search(from_real(rows),w+N,N,P,tol=tol,nt=nt,nu=nu)
    print("status",d["status"],"steps",len(d["history"]))
    if a>1. or r>1.:
        if not d["status"].startswith("blocked"):
            raise ValueError("Missed blocked anchor")
        return
    if d["status"]!="bracket" or a>=1. or r>=1.:
        raise ValueError("No bracket found")
    if r>=a*a:
        lo=r/2
    else:
        x=(a**4-r*r)/(a*a-r*r)
        lo=(1.-np.sqrt(1.-x)+r*np.sqrt(1.-x/(a*a)))/2.
    l,u=d["outside"]
    b,c=d["inside"]
    print("outer",l,u,"exact",lo,1.-lo,"inner",b,c)
    if not (l-1.e-12<=lo<=b+1.e-12 and c-1.e-12<=1.-lo<=u+1.e-12
            and 0<=l<=b<.5<c<=u<=1. and max(b-l,u-c)<=tol):
        raise ValueError("Bracket disagrees with analytic interval")


def main():
    test(0,1,.5,-2,1,0.,0.,0.)
    test(0,1,.5,-2,1,.29,0.,.5)
    test(4,4,-2.,8,4,.1,.5,.71)
    test(4,4,-2.,8,4,.1,-.17,-.315,tol=5.e-5)
    test(-3,3,1.5,-12,3,.097,.202,-.219,tol=5.e-5)
    test(0,1,.5,-2,1,1.4,0.,.11)
    test(0,1,.5,12,1,.09,.211,.135)
    test(0,1,1./np.sqrt(5.),128,1,6*np.pi/(128+np.sqrt(5.)),0.,.1,nt=512)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
