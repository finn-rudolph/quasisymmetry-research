"""Entrywise two-prime checks against fresh high-tail AD, including new data."""
import time
import numpy as np
from exact_tower import Tower
from cached_extension import remap
from inflection_cache import make_cache,high_matrix

start=time.monotonic()
for p in (65537,786433):
    ref=Tower(4,43,p,True,True);x=ref.random(97)
    cache=make_cache(ref,x)
    for K in (43,60,75):
        tw=Tower(4,K,p,True,True);xx=remap(ref,x,tw)
        rng=np.random.default_rng(K+p)
        for nm,sz in tw.lay:
            if sz==K+1 and np.any(tw.free[tw.sl[nm]]):
                xx[tw.sl[nm].start+29:tw.sl[nm].stop]=rng.integers(0,p,K-28)
        tw.residual(xx)
        idx,J=high_matrix(tw,cache,K-14)
        D=np.zeros((tw.nfull,len(idx)),dtype=int);D[idx,np.arange(len(idx))]=1
        r,exact=tw.residual(xx,D)
        assert np.all(tw.r.red(J-exact)==0),(p,K,'Jacobian mismatch')
        delta=rng.integers(0,p,len(idx));trial=xx.copy();trial[idx]=tw.r.red(trial[idx]+delta)
        rr,_=tw.residual(trial)
        # A 60-term modular dot product stays safely below2^53 at these primes.
        assert np.all(tw.r.red(rr-r-tw.r.red(J@delta))==0),(p,K,'affine mismatch')
        print('PASS',dict(prime=p,K=K,rows=len(r),columns=len(idx),seconds=time.monotonic()-start),flush=True)
