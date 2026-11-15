"""Numerically minimize the affine order4 block for fixed lower S5 data.

This is a search aid only. It changes the supplied decimal coordinate vector
in place, then reevaluates every residual. Joint affinity and the gauge/rank
bound are proved in order4_affinity.md. No equation is discarded from the
search merit or final residual test.
"""
from decimal import Decimal
import numpy as np
from flint import arb,arb_mat,ctx
from decimal_linear import solve
from exact_tower import harms

def columns(tw):
    assert tw.N==5 and tw.planar and not tw.infl and tw.K>=14
    idx=list(range(tw.sl['g4'].start+1,tw.sl['g4'].start+tw.K-8+1))
    idx += [tw.sl['c4'].start+j for j,h in enumerate(harms(4,kmin=1)) if h[1]=='s']
    idx += [tw.sl['P3'].start]
    assert len(idx)==tw.K-5
    return np.array(idx)

def project_order4(tw,x,weights,digits,target=None):
    idx=columns(tw);D=np.zeros((tw.nfull,len(idx)),dtype=int)
    D[idx,np.arange(len(idx))]=1
    r,J=tw.residual(x,D)
    def dec(v):
        return Decimal(v.mid().str(digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v))
    def arr(v):return np.array([dec(a) for a in v.ravel()],dtype=object).reshape(v.shape)
    r,J=arr(r),arr(J)
    if target is not None:r=r-target
    selected=np.array([i for i,label in enumerate(tw.labels) if label[0] in ('phi5','phi6')])
    A=J[selected]*weights[selected,None];b=r[selected]*weights[selected]
    norms=np.array([max(abs(v) for v in col) for col in A.T],dtype=object)
    scales=np.array([1/v if v else Decimal(1) for v in norms],dtype=object);A=A*scales[None,:]
    _,rank,piv=solve(A,-b,return_pivots=True,threshold=Decimal('1e-40'))
    if rank:
        ctx.dps=digits+30
        aq=arb_mat([[arb(str(row[j])) for j in piv] for row in A]);at=aq.transpose()
        q=(at*aq).solve(at*arb_mat([[arb(str(-v))] for v in b]))
        delta=np.array([dec(q[k,0])*scales[j] for k,j in enumerate(piv)],dtype=object)
        x[idx[piv]]+=delta
    checked,_=tw.residual(x)
    checked=arr(checked)
    return checked-target if target is not None else checked
