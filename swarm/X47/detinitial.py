# Last updated 2026-11-27 02:11 by X47
"""Price the initial determinant of the exact piece-A Cramer matrix along boundary weights."""
import argparse
from collections import defaultdict
from pathlib import Path
import json
import sys
import time
import pickle
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import bellman_ford
from flint import nmod_mat
sys.path.insert(0,'swarm/M55')
import cert_line as cl

P=65521

def entries(core,folder):
    st=json.loads((folder/'struct.json').read_text())
    fs=pickle.loads(Path(core).read_bytes())['polys']
    data=[]
    for f in fs:
        byjet=defaultdict(lambda:defaultdict(int))
        for (x,z,w,h,s,g),(n,d) in f.items():
            byjet[tuple(map(int,(x,z,w,g)))][int(h),int(s)]=int(n)*pow(int(d),-1,P)%P
        data.append(byjet)
    rows={tuple(m):r for r,m in enumerate(st['pivot_monomials'])}
    A=[]
    for j,(i,mu) in enumerate(st['pivot_unknowns']):
        for m,p in data[i].items():
            r=rows.get(tuple(a+b for a,b in zip(m,mu)))
            if r is not None:A.append((r,j,p))
    return len(rows),A

def main(a):
    n,A=entries(a.core,a.folder)
    print('matrix',n,'nonzero polynomial entries',len(A),flush=True)
    ij=[(i,j) for i,j,p in A];r,c=np.array(ij).T
    for desc in a.weights:
        wt=tuple(map(int,desc.split(',')));start=time.monotonic()
        cost=[min(wt[0]*h+wt[1]*s for (h,s),v in p.items() if v) for i,j,p in A]
        C=np.full((n,n),10**7,dtype=np.int64);C[r,c]=cost
        I,J=linear_sum_assignment(C)
        assert all(C[I,J]<10**7)
        bycolumn=np.empty(n,dtype=np.int64);bycolumn[J]=I
        gap=np.array(cost)-C[bycolumn[c],c]
        data=np.concatenate((gap,np.zeros(n,dtype=np.int64)))
        source=np.concatenate((bycolumn[c],np.full(n,n,dtype=np.int64)))
        dest=np.concatenate((r,np.arange(n,dtype=np.int64)))
        G=csr_matrix((data,(source,dest)),shape=(n+1,n+1))
        d=bellman_ford(G,indices=n).astype(np.int64)[:n]
        e=C[bycolumn,np.arange(n)]-d[bycolumn]
        assert np.min(np.array(cost)-d[r]-e[c])==0
        initial=[]
        for i,j,poly in A:
            v=d[i]+e[j]
            q={m:co for m,co in poly.items() if co and wt[0]*m[0]+wt[1]*m[1]==v}
            if q:initial.append((i,j,q))
        ranks=[]
        for hi,si in [(1,177),(1,191)]:
            M=nmod_mat(n,n,P)
            for i,j,poly in initial:
                M[i,j]=sum(co*pow(hi,k,P)*pow(si,l,P) for (k,l),co in poly.items())%P
            ranks.append(M.rank())
        print('weight',wt,'assignment value',int(d.sum()+e.sum()),'initial entries',len(initial),'point ranks',ranks,'secs',round(time.monotonic()-start,1),flush=True)
        print('initial support sample constants',sum(len(q)==1 for _,_,q in initial),flush=True)
    return

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('core');p.add_argument('folder',type=Path);p.add_argument('weights',nargs='+')
    main(p.parse_args())
