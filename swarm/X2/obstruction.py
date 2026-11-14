"""Audit depth-three obstruction, exact mod M12_PRIME; no writes outside X2.

swarm/sw run X2 swarm/X2/obstruction.py N seed:A|sol:seed|random:seed
"""
import sys
import json
import time
import pickle
from pathlib import Path
import numpy as np
sys.path.insert(0, 'swarm/M12')
sys.path.insert(0, 'swarm/P1')
from m12lib import P, S3, build, rank, kernel, rref, jets_from, seed_background, random_background


def solve(A, B):
    """Particular solution to A X=B; return None if inconsistent."""
    n = A.shape[1]
    rr, piv, R = rref(np.concatenate([A, B], axis=1))
    if any(p >= n for p in piv):
        return None
    X = np.zeros((n, B.shape[1]), dtype=np.int64)
    for i, p in enumerate(piv):
        X[p] = R[i, n:]
    assert not ((A @ X - B) % P).any()
    return X


def audit(N, mode):
    start = time.time()
    typ, name = mode.split(':')
    cache=Path(f'swarm/X2/runs/bg_{mode.replace(":","_")}_N{N}_p{P}.pkl')
    if cache.exists():
        with cache.open('rb') as f:
            funcs=pickle.load(f)
    elif typ == 'seed':
        funcs = seed_background(N, name)
    elif typ == 'sol':
        from soljets import background, residual, eq_vector
        funcs, cf = background(2, N, np.random.default_rng(int(name)), form='c')
        for lev in range(-1, 3):
            assert not eq_vector(residual(cf, 5), lev).any()
    else:
        funcs = random_background(N+3, np.random.default_rng(int(name)))
    if not cache.exists():
        with cache.open('wb') as f:
            pickle.dump(funcs,f)
    M, meta, rows = build(jets_from(funcs), N)
    deg = np.array([sum(mo) for _, mo in meta])
    td = np.array([mo[2] for _, mo in meta])
    level = np.array([sum(mo)+(1 if eq == 5 else 2) for eq, mo in rows])
    isray = np.array([eq == 5 for eq, mo in rows])
    rtd = np.array([mo[2] for eq, mo in rows])
    m = N-2
    c0 = np.where((deg == m) & (td == 0))[0]
    c1 = np.where((deg == m+1) & (td <= 2))[0]
    c2 = np.where((deg == m+2) & (td <= 4))[0]
    r0 = np.where(level == m)[0]
    r1 = np.where(level == m+1)[0]
    r2s = np.where((level == m+2) & ~isray)[0]
    r2r = np.where((level == m+2) & isray)[0]
    X = kernel(M[np.ix_(r0,c0)]).T
    H1 = solve(M[np.ix_(r1,c1)], -(M[np.ix_(r1,c0)] @ X) % P)
    assert H1 is not None, 'D2 fails'
    H2 = solve(M[np.ix_(r2s,c2)], -(M[np.ix_(r2s,c0)] @ X + M[np.ix_(r2s,c1)] @ H1) % P)
    assert H2 is not None, 'curvature extension fails'
    R = (M[np.ix_(r2r,c0)] @ X + M[np.ix_(r2r,c1)] @ H1 + M[np.ix_(r2r,c2)] @ H2) % P
    # The freedom in the middle level, followed by a second-order extension.
    K1 = kernel(M[np.ix_(r1,c1)]).T
    K2 = solve(M[np.ix_(r2s,c2)], -(M[np.ix_(r2s,c1)] @ K1) % P)
    assert K2 is not None, 'curvature extension of symbol fails'
    O = (M[np.ix_(r2r,c1)] @ K1 + M[np.ix_(r2r,c2)] @ K2) % P
    t = rtd[r2r]
    # Homogeneous top-level curvature kernel has Raychaudhuri image all t-affine polynomials.
    Ktop = kernel(M[np.ix_(r2s,c2)]).T
    Itop = (M[np.ix_(r2r,c2)] @ Ktop) % P
    assert not Itop[t >= 2].any()
    assert rank(Itop) == 2*N-1
    out = {'prime':P,'N':N,'background':mode,'Xdim':X.shape[1],
           'top123':[int((deg>N-k).sum())-rank(M[:,deg>N-k]) for k in (1,2,3)],
           'rankR_by_t':{str(k):rank(R[t==k]) for k in sorted(set(t))},
           'rankO_by_t':{str(k):rank(O[t==k]) for k in sorted(set(t))}}
    for k in (2,3,4,5):
        A=O[t>=k]; B=R[t>=k]
        out['t_ge_'+str(k)]={'rankO':rank(A),'rankOR':rank(np.concatenate([A,B],axis=1))}
    out['survivors']=X.shape[1]-(rank(np.concatenate([O[t>=2],R[t>=2]],axis=1))-rank(O[t>=2]))
    # Is the t^3 coefficient harmonic for a constant binary quadratic operator?
    # Return its annihilator in the order (d_pp,d_ps,d_ss), and compare to the transverse metric.
    if N >= 6:
        rr3={mo[:2]:i for i,(eq,mo) in enumerate([rows[q] for q in r2r]) if mo[2]==3}
        d=N-4
        Ds=[]
        for ap,ass in ((2,0),(1,1),(0,2)):
            vals=[]
            for i in range(d-1):
                j=d-2-i
                fp=np.prod(range(i+1,i+ap+1),dtype=np.int64)
                fs=np.prod(range(j+1,j+ass+1),dtype=np.int64)
                vals.append(R[rr3[(i+ap,j+ass)]]*int(fp*fs)%P)
            Ds.append(np.concatenate(vals))
        Qmat=np.stack(Ds,axis=1)
        E0=int(funcs['E'].a[0,0,0]);F0=int(funcs['F'].a[0,0,0]);b0=int(funcs['b'].a[0,0,0])
        H0=(b0+F0*F0)*pow(E0,P-2,P)%P
        q=np.array([E0,2*F0%P,H0],dtype=np.int64)
        out['t3_quadratic_annihilator']=kernel(Qmat).tolist()
        out['t3_transverse_harmonic']=not bool(((Qmat@q)%P).any())
    print(json.dumps(out,sort_keys=True),flush=True)
    # Verify the advertised order of dependence directly by truncating backgrounds.
    for order in (2,3,4):
        trunc = {}
        for key, val in funcs.items():
            a = val.a.copy()
            a[np.indices(a.shape).sum(axis=0)>order] = 0
            trunc[key] = S3(a,val.n)
        Mt, _, _=build(jets_from(trunc),N)
        out['background_trunc_'+str(order)+'_same_top3']=bool(np.array_equal(M[:,deg>=m],Mt[:,deg>=m]))
    out['seconds']=round(time.time()-start,2)
    print(json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=='__main__':
    audit(int(sys.argv[1]),sys.argv[2])
