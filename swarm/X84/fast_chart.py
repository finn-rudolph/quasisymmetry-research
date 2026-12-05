"""Rescale full Frenet differential polynomials with a formal constant speed e.
T=t, L=e/t, A=e*x, chi=A^2/T. Jets in the returned rows are e^j D^j.
"""
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
import sys
from flint import fmpq as Q, fmpq_mpoly_ctx
from super_faces import polys, group, R, NAMES
TOP={'C3':(1,2),'L4_W11':(1,3),'H30':(2,4),'H31':(1,4),'H32':(1,3),'H33':(1,4),'W30':(2,5),'W31':(2,5),'H40':(3,6),'H41':(2,6),'H42':(2,6),'H43':(2,6),'H44':(2,6)}
EXTRA=("H41D","H42D","H43sum","H44sum")
TOP.update({key:(2,5) for key in EXTRA})
@lru_cache(None)
def chart(name,o4=False):
    if name in EXTRA:
        from extra_faces import extra
        from irregular_jets import G
        shift={'H41D':(6,'y1'),'H42D':(-6,'s1'),'H43sum':(3,'y1'),'H44sum':(Q(-3,2),'s1')}
        coeff,jet=shift[name]
        f=extra()[name]+coeff*G[jet]*polys()['H30']
    else:f=polys()[name]
    if o4:f=f.subs({'omF':4})
    i0,j0=TOP[name]
    out={}
    for (i,a,j),v in group(f).items():
        l=j0-a-j
        h=i-i0+l
        assert l>=0
        if h<0: assert a+2*h>=0,(name,a,h)
        # Remove the x placeholder and let A and chi carry its exponents.
        out[h,l,a]=v.subs({'x':1})
    return out
def main():
    for name in TOP:
        for o4 in (False,True):
            fs=chart(name,o4)
            print(name,'o4',o4,'negative T',[(k,str(f) if len(f)<9 else len(f)) for k,f in fs.items() if k[0]<0],flush=True)
    print('complete')
if __name__=='__main__':main()
