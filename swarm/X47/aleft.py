# Last updated 2026-11-27 00:25 by X47
"""Represent non-pivot output rows of A's K65 line using the pivot rows. Exact low-support relations certify the determinantal formula."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import time
from flint import nmod_mat
sys.path.insert(0,'swarm/M55')
import cert_line as cl

def left(folder,p,at,output):
    sysfile=str(folder/'system.json');S,fs=cl.load_system(sysfile)
    st=json.loads((folder/'struct.json').read_text())
    ss=json.loads((folder/'support.json').read_text())
    L=cl.Linear(fs,ss['support'],st['order'],cl.load_rhs(S))
    A=L.dense_modp(at,p)
    piv=st['pivot_rows'];cols=st['pivots']
    # Column rank is witnessed at the struct point. Over Q(s) only the identically verified left relations matter.
    other=[i for i in range(len(A)) if i not in set(piv)]
    B=nmod_mat([[A[r][j] for r in piv] for j in cols],p)
    C=nmod_mat([[A[r][j] for r in other] for j in cols],p)
    X=B.solve(C)
    R=[]
    for i,r in enumerate(other):
        coeff={j:int(X[k,i]) for k,j in enumerate(piv) if X[k,i]}
        assert sum(v*L.rhs.get(j,0) for j,v in coeff.items())%p==L.rhs.get(r,0)%p
        R.append((r,coeff))
    print('at',at,p,'relation sizes',sorted(Counter(len(c) for _,c in R).items()),flush=True)
    print('total left entries',sum(len(c) for _,c in R),'unique involved rows',len({r for _,c in R for r in c}),flush=True)
    print('largest row relation',max((len(c),r) for r,c in R),flush=True)
    Path(output).write_text(json.dumps(R))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path);ap.add_argument('output');ap.add_argument('--p',type=int,default=2147483647);ap.add_argument('--at',type=int,default=177)
    a=ap.parse_args();left(a.folder,a.p,a.at,a.output)
