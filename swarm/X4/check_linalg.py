"""Validate the new flint wrappers against the original exact implementation."""
import sys
import numpy as np
sys.path.insert(0,'swarm/M14')
import tj
import finite_linalg as f
rng=np.random.default_rng(8);p=f.P
for m,n,r in [(17,23,12),(20,10,10),(8,14,6)]:
    A=(rng.integers(0,p,size=(m,r),dtype=np.int64)@rng.integers(0,p,size=(r,n),dtype=np.int64))%p
    r0,c0,R0=tj.rref(A.copy());r1,c1,R1=f.rref(A)
    assert r0==r1 and c0==c1 and np.array_equal(R0,R1)
    K=f.kernel(A);assert not np.any(A@K%p)
    B=rng.integers(0,p,size=(m,4),dtype=np.int64)
    X,E,rr=f.solve_many(A,B)
    assert np.array_equal((B-A@X)%p,E)
    assert f.rank(np.hstack([A,B]))-rr==f.rank(E)
print('flint RREF matches legacy exactly; kernels and multi-RHS cokernel maps pass, prime',p)
