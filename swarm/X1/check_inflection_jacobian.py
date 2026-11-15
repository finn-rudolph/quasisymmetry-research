"""Every full Jacobian entry against direct AD at two exact primes."""
import time
import numpy as np
from exact_tower import Tower
from inflection_jacobian import inflection_jacobian
start=time.monotonic()
for p in (65537,786433):
    for K,planar in ((34,True),(75,True),(43,False)):
        tw=Tower(4,K,p,planar,True);x=tw.random(106)
        r,J=inflection_jacobian(tw,x)
        rr,JJ=tw.jacobian(x)
        assert np.all(tw.r.red(r-rr)==0)
        assert np.all(tw.r.red(J-JJ)==0),(p,K,planar)
        print('PASS',dict(prime=p,K=K,planar=planar,rows=len(r),columns=tw.nx,seconds=time.monotonic()-start),flush=True)
