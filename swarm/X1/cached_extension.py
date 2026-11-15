"""Tail Jacobians from fixed low differential-operator coefficients."""
import math
import numpy as np
from operator_jacobian import operator_jacobian,differential_orders


def remap(old,xf,new):
    out=np.full(new.nfull,new.r.scalar(0),dtype=object if xf.dtype==object else float)
    for nm,sl in old.sl.items():
        if nm in new.sl:
            ns=new.sl[nm];size=min(sl.stop-sl.start,ns.stop-ns.start)
            out[ns.start:ns.start+size]=xf[sl.start:sl.start+size]
    return out


def make_cache(tw,xf,order=10):
    operator_jacobian(tw,xf,include_constants=False,orders=differential_orders(tw))
    out={}
    for (tag,harm,nm),A in tw.operator_coeffs.items():
        R=min(len(A)-1,2*int(tag[3:])-1)
        if A.shape[1]<order+1:raise ValueError('reference degree too short')
        out[tag,harm,nm]=A[:R+1,:order+1].copy()
    return out


def high_matrix(tw,cache,h):
    funcs=[nm for nm,sz in tw.lay if sz==tw.K+1 and np.any(tw.free[tw.sl[nm]])]
    idx=np.array([tw.sl[nm].start+k for nm in funcs for k in range(h,tw.K+1)])
    ncol=len(idx);obj=next(iter(cache.values())).dtype==object;ring=tw.r
    J=np.full((len(tw.labels),ncol),ring.scalar(0),dtype=object if obj else float)
    col=0
    for nm in funcs:
        for k in range(h,tw.K+1):
            off=0
            for tag,size,v in tw.groups:
                assert tag.startswith('phi')
                nh=size//v if v else 0
                for hh in range(nh):
                    A=cache[tag,hh,nm];R=min(A.shape[0]-1,k)
                    for d in range(R+1):
                        sh=k-d
                        upper=min(v-sh,A.shape[1])
                        if upper>0:
                            fac=math.factorial(k)//math.factorial(k-d)
                            fac=ring.scalar(fac%tw.p if tw.p else fac)
                            sl=slice(off+hh*v+sh,off+hh*v+sh+upper)
                            J[sl,col]=ring.red(J[sl,col]+ring.red(fac*A[d,:upper]))
                off+=size
            col+=1
    # F=ds Phi; divide each row by its original Phi coefficient index.
    factor=ring.invscalar(np.array([lab[2] for lab in tw.labels]))
    J=ring.red(J*factor[:,None])
    return idx,J
