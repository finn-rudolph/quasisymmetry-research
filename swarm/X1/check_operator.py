import sys,time
import numpy as np
from exact_tower import Tower
from operator_jacobian import operator_jacobian,differential_orders
for p,seed in [(65537,1),(786433,2)]:
    for N,K,pl in [(4,14,False),(4,75,False),(4,75,True),(5,40,True)]:
        tw=Tower(N,K,p,pl)
        if K>=40:
            d=np.load(f'swarm/X1/runs/J_N{N}_K{K}_p{p}_s{seed}_pl{int(pl)}_in0.npz');xf=d['xf'].astype(float);J=d['J'];r=d['r']
        else:xf=tw.random(seed);r,J=tw.jacobian(xf)
        t=time.monotonic();ra,Ja=operator_jacobian(tw,xf,orders=differential_orders(tw))
        assert np.all(ra==r) and np.all(Ja==J),(N,K,p,pl,np.count_nonzero(Ja!=J))
        print('EXACT OPERATOR JACOBIAN PASS',dict(N=N,K=K,p=p,planar=pl,shape=J.shape,seconds=round(time.monotonic()-t,3)),flush=True)
