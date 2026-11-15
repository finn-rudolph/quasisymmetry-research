"""Exact GENERAL Jacobian on the planar input stratum (off solution)."""
import numpy as np
from exact_tower import Tower
from operator_jacobian import operator_jacobian,differential_orders
from rank_mod import rankmod
for p in (65537,786433):
    tw=Tower(4,75,p);pl=Tower(4,75,p,True);x=pl.random(4)
    r,J=operator_jacobian(tw,x,orders=differential_orders(tw));rk=rankmod(J,p)
    meta=[]
    for nm,sz in tw.lay:meta.extend((nm,j if sz==76 else -1) for j in range(sz))
    low=[j for j,i in enumerate(tw.ifree) if meta[i][1]<=10];high=[j for j,i in enumerate(tw.ifree) if meta[i][1]>10]
    rh=rankmod(J[:,high],p)
    print(dict(p=p,K=75,stratum='planar inputs, general Jacobian, off solution',rank=rk,null=tw.nx-rk,
        low_kernel_projection=len(low)-rk+rh,high_only_kernel=len(high)-rh),flush=True)
