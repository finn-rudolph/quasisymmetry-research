"""Approach QS on fixed, signed spectra, including the radial derivative.

Angular data only. This does not generate a family of equilibria.
"""
from __future__ import annotations

import argparse
import copy
import sys
import traceback

import trace as tr
import numpy as np
from precession import Surface,SIZES,library
from design_input import initial
import bounce


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--grid",choices=SIZES,default="small")
    p.add_argument("--s",type=float,default=.41)
    p.add_argument("--n",type=int,default=6)
    a=p.parse_args()
    lib,fn=tr.library(),library()
    g=SIZES[a.grid]
    print("grid",g,"flux fraction",a.s)
    for tag in ["QA0","QH0"]:
        field,bound=initial(tag,lib,True)
        ring=field.solve(flux=a.s*bound[1],prev=bound)
        ref=Surface(field,ring,bound[1],g)
        print(tag,"columns eps G2 G2/R G2/Rmesh G1 G1_slope_ratio Gauss/G2 G2/P error_root")
        previous=None
        off=ref.k!=0
        for i in range(a.n):
            eps=4.**(-i)
            f=copy.copy(ref)
            f.c=ref.c.copy()
            f.bp=ref.bp.copy()
            f.c[:,off]*=eps
            f.bp[:,off]*=eps
            # The direct path consumes the same signed spectrum via the
            # packed tuple. Changing f.c alone leaves that tuple unscaled.
            f.spec=(f.P,f.w,f.m,f.k,f.c,f.spec[-1])
            f.samples=None
            # Use the actual mean inverse square of the scaled finite series.
            f.inv2=np.mean((1.+bounce.angular(f.c,f.m,f.k,(384,384)))**(-2))
            if i==0 and abs(f.inv2/ref.inv2-1)>1.e-8:
                raise ValueError("Inconsistent normalization")
            t=f.test(fn)
            G=t["G2"]
            R=t["estimate"]
            U=t["angular_grid_estimate"]
            # G1/eps has asymptotic slope R/(2 ln 2 eps) in ln(1/eps).
            slope=None if previous is None else (t["G1"]-eps*previous)/U
            print(eps,G,G/R,G/U,t["G1"],slope,t["G2_"+str(g.ref)]/G,G/t["P"],t["root_err"],flush=True)
            if i==0:
                D0=t["D"]
            if not .8<t["D"]/(eps*D0)<1.2:
                raise ValueError("Direct radial drift did not scale with the test perturbation")
            previous=t["G1"]/eps
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

