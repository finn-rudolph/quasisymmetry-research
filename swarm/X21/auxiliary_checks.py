"""Independent derivative and original rotational-spectrum audit, X21 only."""
import json
import time
import sys
import numpy as np
from flint import nmod_mat
from independent_ranks import (ROOT,OUT,Vacuum,MHS,module,qm,ns,certificate,
                               mhs_seed,first_weights)


def derivatives():
    p=40009;started=time.time();S=MHS(10,p);x=mhs_seed(S,'generic_screw')
    r,J=S.evaluate(x);assert not np.any(r)
    rng=np.random.default_rng(210015);v=rng.integers(0,p,S.n,dtype=np.int64)
    # All rows are polynomials of total degree at most L+3. This evaluates
    # values only, then exactly extracts the t coefficient, independently
    # of the implementation of the returned dual derivative.
    interpolation=np.zeros(len(r),dtype=np.int64)
    for t,w in enumerate(first_weights(S.L+3,p)):
        rt,_=S.evaluate((x+t*v)%p)
        interpolation=(interpolation+w*rt)%p
    assert np.array_equal(interpolation,(J@v)%p)
    return dict(prime=p,L=10,seed='generic_screw',
                exact_value_interpolation_matches_dual_derivative=True,
                degree_bound=13,seconds=round(time.time()-started,3))


def rotation():
    p=40009;L=11;started=time.time();S=Vacuum(L,p)
    sys.path.insert(0,str(ROOT/'swarm/M16'));sys.path.insert(0,str(ROOT/'swarm/X17'))
    sm=module('x21_original_rotation','swarm/X17/rotation_seed.py')
    modes=[]
    for init in [(1,0),(0,1),'third']:
        chi,u,f,v=sm.seed_polys(L,initial=init)
        x=S.pack(chi,u);modes.append(S.pack(f,v))
    residual,J=S.evaluate(x);assert not np.any(residual)
    assert all(not np.any(J@e%p) for e in modes)
    T=ns(np.vstack((J,S.strain(order=1))),p);assert T.shape[1]==47
    _,J0=S.evaluate(np.zeros(S.n,dtype=np.int64))
    H=[(S.evaluate(e)[1]-J0)%p for e in modes]
    mixed=[h@T%p for h in H]
    pure=np.column_stack([H[i]@modes[j]%p for i in range(3) for j in range(i,3)])
    left=ns(J.T,p)
    quotient=[left.T@m%p for m in mixed]
    stack=np.vstack(quotient)
    common_rank=nmod_mat(stack.tolist(),p).rank();assert common_rank==20
    tests={
        'generic':[1,0,0], 'log':[0,0,1],
        'P2':['23/120',1,0], 'zero_base_strain':['2/3','40/9',1],
    }
    directions={}
    for name,values in tests.items():
        a=[qm(v,p) for v in values]
        mix=sum(a[i]*mixed[i] for i in range(3))%p
        he=sum(a[i]*H[i] for i in range(3))%p
        e=sum(a[i]*modes[i] for i in range(3))%p
        q=he@e%p
        directions[name]=dict(amplitudes=list(map(str,values)),
                              J_mixed=certificate(np.column_stack((J,mix)),p),
                              J_mixed_pure=certificate(np.column_stack((J,mix,q)),p))
    result=dict(prime=p,L=L,seed='original_rotation_k1',
                modes_verified=True,TN_dimension=47,
                J=certificate(J,p),
                J_mixed_union=certificate(np.column_stack([J]+mixed),p),
                J_mixed_union_six_pure=certificate(np.column_stack([J]+mixed+[pure]),p),
                stacked_mixed_quotient_rank=common_rank,
                common_mixed_kernel_dimension=47-common_rank,
                directions=directions,seconds=round(time.time()-started,3))
    assert result['J']['rank']==951
    assert result['J_mixed_union']['rank']==974
    assert result['J_mixed_union_six_pure']['rank']==980
    for name,inc in [('generic',20),('log',19),('P2',19),('zero_base_strain',18)]:
        assert directions[name]['J_mixed']['rank']==951+inc
        assert directions[name]['J_mixed_pure']['rank']==952+inc
    return result


if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    print('START independent polynomial interpolation derivative check',flush=True)
    d=derivatives();print(json.dumps(d),flush=True)
    (OUT/'derivative_check.json').write_text(json.dumps(d,indent=2)+'\n')
    print('START independent k1 Cartesian rotation assembly',flush=True)
    d=rotation();(OUT/'original_rotation_ranks.json').write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps({k:(v['rank'] if isinstance(v,dict) and 'rank' in v else v)
                      for k,v in d.items() if k!='directions'}),flush=True)
    print('ALL AUXILIARY CHECKS PASSED',flush=True)
