"""Exact finite-field MHS generation blocks, using read-only M19/X18 libraries.

Usage: transfer_experiment.py PRIME SEED NMIN NMAX GENS
All output written by the caller inside X24/runs. No global rank inference.
"""
import json
import sys
import time
from fractions import Fraction
import numpy as np
sys.path.insert(0, 'swarm/M19')
from cart import Cart, rank, nullspace, solve_affine, inv
sys.path.insert(0, 'swarm/X18')
from linearize import jacobian, directional

prime, seed, nmin, nmax, gens = map(int, sys.argv[1:6])
fixed = json.load(open(sys.argv[6])) if len(sys.argv)>6 else None
rng = np.random.default_rng(seed)
t0 = time.time()
S0 = Cart(max(gens+1,fixed['level'] if fixed else 0), prime)
X0 = np.zeros(S0.nunk, dtype=np.int64)
for i,(name,lev,comp,m) in enumerate(S0.cols):
    if lev == 1:
        if name == 'B': X0[i] = int(comp == 2)
        elif name == 'p': X0[i] = int(S0.R.mons[m] == (1,0,0))
        elif name == 'c': X0[i] = 2
assert 1 <= gens <= 5
groups = ([[2], [3,4]] + ([list(range(4,gens+2))] if gens>3 else [])) if gens >=3 else [[level] for level in range(2, gens+2)]
if fixed:
    for i,v in enumerate(fixed['values']):
        qv=Fraction(v);X0[i]=qv.numerator*inv(qv.denominator,prime)%prime
    assert not S0.residual(X0)[S0.rowlev<=fixed['level']].any()
    groups=[]
for levels in groups:
    level=max(levels)
    rows = np.flatnonzero(np.isin(S0.rowlev,levels))
    cols = np.flatnonzero(np.isin(S0.collev,levels))
    X0[cols]=0
    A = jacobian(S0, X0)[np.ix_(rows, cols)]
    v, K = solve_affine(A, -S0.residual(X0)[rows] % prime, prime)
    assert v is not None
    X0[cols] = (v+K@rng.integers(0,prime,K.shape[1])) % prime
    assert not S0.residual(X0)[S0.rowlev<=level].any()
f=S0.fields(X0);R=S0.R
gF=np.array([R.d(f['F'],j)[0] for j in range(3)])
G=S0.adv(f['B'],f['F'])
gG=np.array([R.d(G,j)[0] for j in range(3)])
W=int((gF[0]*gG[1]-gF[1]*gG[0])%prime)
U=np.array([[R.d(f['u'][i],j)[0] for j in range(3)] for i in range(3)])
u=np.array([v[0] for v in f['u']]);g=np.array([1,0,0]);
lam=int((f['dC'][0]-f['D'][0])*inv(2,prime)%prime)
H=(U+U.T-lam*(np.outer(u,g)+np.outer(g,u)))%prime
data=dict(prime=prime,seed=seed,G=int(G[0]),W=W,H_twice=H.tolist(),
          low_columns=[list(c[:3])+[list(R.mons[c[3]]) if c[0] in ('B','p') else c[3]] for c in S0.cols],
          low_values=X0.tolist())
print(json.dumps({'low_data':data}),flush=True)
results=[]
for n in range(nmin,nmax+1):
    S=Cart(n+gens,prime);X=np.zeros(S.nunk,dtype=np.int64)
    # Polynomial-index slots change with truncation but ordered unknowns do not.
    X[:len(X0)]=X0
    J=jacobian(S,X)
    # Independent dual-number check on one mixed direction, no rank inference from floats.
    v=rng.integers(0,prime,S.nunk,dtype=np.int64)
    assert np.array_equal((J@v)%prime,directional(S,X,v))
    entry=dict(n=n,levels=[])
    for gnum in range(gens+1):
        rr=np.flatnonzero((S.rowlev>=n)&(S.rowlev<=n+gnum))
        cc=np.flatnonzero((S.collev>=n)&(S.collev<=n+gnum))
        M=J[np.ix_(rr,cc)]
        K=nullspace(M,prime)
        surv=rank(K[S.collev[cc]==n],prime)
        item=dict(generations=gnum,surviving=surv,total_kernel=K.shape[1],shape=list(M.shape))
        if surv == 1:
            kn=K[S.collev[cc]==n]
            kv=kn[:,np.flatnonzero(np.any(kn,axis=0))[0]]
            kv=kv*inv(kv[np.flatnonzero(kv)[0]],prime)%prime
            item['surviving_vector']=[{'col':list(S.cols[c][:3])+[list(S.R.mons[S.cols[c][3]]) if S.cols[c][0] in ('B','p') else S.cols[c][3]],'value':int(val)} for c,val in zip(S.level_cols(n),kv) if val]
        entry['levels'].append(item)
    results.append(entry)
    print(json.dumps({'result':entry,'elapsed':round(time.time()-t0,2)}),flush=True)
print(json.dumps({'complete':True,'results':results,'seconds':time.time()-t0}),flush=True)
