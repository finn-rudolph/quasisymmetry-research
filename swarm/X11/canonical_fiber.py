"""Reset unconstrained high-fiber components before the affine optimum.

At constant ranks the minimized stage-11 value depends only on the low jet.
The ordinary incremental optimum can retain arbitrary inactive high data.
This optional variant chooses the current structured particular solution
from zero high data, then optimizes the active fiber. It adds no penalty.
"""
import numpy as np
import exact_hessian as eh
from m15lib import RANKS


def feasible_optimal(Bk,y,nb=8,its=6,tol=3e-12):
    ranks=getattr(Bk,'ranks',RANKS)
    initial_low=y[Bk.cL].copy()
    for it in range(its+1):
        D=eh.structure(Bk,y,base_dim=nb,ranks=ranks)
        nc=np.hypot(np.linalg.norm(D['c_lo']),np.linalg.norm(D['c_hi']))
        if nc<tol or it==its:break
        y,_=eh.correct_c(Bk,y,D,its=1,tol=tol)
    old_value=float(D['obj']);old_norm=float(np.linalg.norm(y[np.r_[Bk.cH,Bk.cZ]]))
    yp=y.copy();yp[Bk.cH]=0.;yp[Bk.cZ]=0.
    F0=Bk.St.F(yp)
    yp[Bk.cH]=-D['V10']@((D['U10'].T@F0[Bk.rhi])/D['S10v'])
    Dp=eh.structure(Bk,yp,base_dim=nb,ranks=ranks)
    yn=eh.fiber_opt(Bk,yp,Dp)
    Dn=eh.structure(Bk,yn,base_dim=nb,ranks=ranks)
    nc=np.hypot(np.linalg.norm(Dn['c_lo']),np.linalg.norm(Dn['c_hi']))
    Dn['fiber_shift']=float(np.linalg.norm(yn-y))
    Dn['fiber_residual']=float(np.linalg.norm(Dn['Uf'].T@Dn['f']))
    Dn['canonical_fiber']=dict(old_high_norm=old_norm,
        low_correction_norm=float(np.linalg.norm(y[Bk.cL]-initial_low)),
        constraint_before_reset=float(np.hypot(np.linalg.norm(D['c_lo']),np.linalg.norm(D['c_hi']))),
        new_high_norm=float(np.linalg.norm(yn[np.r_[Bk.cH,Bk.cZ]])),
        previous_value=old_value,
        relative_value_change=float((Dn['obj']-old_value)/max(old_value,1e-300)))
    return yn,nc,Dn
