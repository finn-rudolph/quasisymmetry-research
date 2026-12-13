"""Check the 5/2 onset for the local polynomial example in topology.md."""
import sys
import traceback

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def main():
    a=.437
    lead=8/(15*a**2.5)
    for delta in (.01,.001,.0001,1.e-5,1.e-6,1.e-7):
        # q=q_c-a v+t^3/3-vt, z=v-t^2>0. Integrate z exactly first.
        def g(t):
            return delta-a*t*t-2*t**3/3.
        l=brentq(g,-.3,0.,xtol=1.e-15)
        r=brentq(g,0.,.3,xtol=1.e-15)
        def integrand(t):
            return .5*(g(t)/(a+t))**2
        value,err=quad(integrand,l,r,epsabs=1.e-28,epsrel=1.e-12)
        ratio=value/(lead*delta**2.5)
        print(delta,l,r,value,err,ratio)
    if abs(ratio-1)>1.e-5:
        raise ValueError("Check local onset coefficient")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
