# Last updated 2026-11-26 23:59 by X47
"""Reconstruct the two one-parameter native stage-10 certificates. M55 verifies every coefficient over Q."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import random
import subprocess
import sys

import numpy as np
from flint import nmod_poly, fmpq, fmpq_poly
sys.path.insert(0,'swarm/M55')
import cert_line as cl

def command(*args,check=True):
    args=[sys.executable]+list(map(str,args))
    return subprocess.run(args,check=check).returncode

def initialise(folder):
    folder.mkdir(parents=True,exist_ok=True)
    raw=folder/'native10.pkl'
    red=folder/'res10.pkl'
    sup=folder/'support.json'
    command('swarm/X47/native.py',raw,10)
    command('swarm/X47/plane.py',raw,'--save',red)
    command('swarm/X47/supp.py','B',red,sup)
    command('swarm/X47/bcert.py','prepare',folder,'--core',red,'--sup',sup)

def worker(args):
    folder,order,i=args
    p=cl.PRIMES[i]
    dest=folder/order
    dest.mkdir(exist_ok=True)
    out=dest/('pp_%d.npz'%p)
    if out.exists():
        return
    prefix=str(dest/('tmp%d'%i))
    fn=Path(prefix+'_'+str(p)+'.npz')
    fn.unlink(missing_ok=True)
    cl.series(str(folder/'system.json'),str(folder/(order+'.json')),prefix,i,i+1,1200)
    with np.load(fn) as arr:
        z0=int(arr['t0']); X=arr['ser'].astype(np.int64); n=len(X)
    rng=random.Random(451)
    w=np.array([rng.randrange(1,p) for _ in range(X.shape[1])],dtype=np.int64)
    comb=(X@(w>>16)%p*65536+X@(w&65535)%p)%p
    den=cl.ratrec_poly(nmod_poly(comb.tolist(),p),nmod_poly([0]*n+[1],p),p,(n-20)//2)[1]
    scalar=pow(int(den[den.degree()]),-1,p)
    shift=nmod_poly([(-z0)%p,1],p)
    D=den.compose(shift)*scalar
    cs=[]
    for v in X.T:
        N=nmod_poly(v.tolist(),p).mul_low(den,n)
        if N.degree()>=n-20:
            raise RuntimeError('failed common-denominator check at %s'%p)
        cs.append((N.compose(shift)*scalar).coeffs())
    active=[j for j,c in enumerate(cs) if c]
    C=np.zeros((max(map(len,cs)),len(active)),dtype=np.int64)
    for j,k in enumerate(active): C[:len(cs[k]),j]=list(map(int,cs[k]))
    tmp=out.with_suffix('.writing.npz')
    np.savez_compressed(tmp,P=p,D=np.array(list(map(int,D.coeffs())),dtype=np.int64),C=C,cols=active)
    tmp.replace(out)
    fn.unlink()

def sampled_enough(folder,order,count):
    # Estimate the batch size only. Every coefficient subsequently undergoes exact identity verification.
    residues=[]
    for i in range(count):
        p=cl.PRIMES[i]
        with np.load(folder/order/('pp_%d.npz'%p)) as z:
            D=z['D']; C=z['C']
            ix=[len(D)//4,len(D)//2,3*len(D)//4]
            vals=list(D[ix])+[C[C.shape[0]//2,j*C.shape[1]//5] for j in range(1,5)]
            residues.append((len(D),p,list(map(int,vals))))
    highest=max(d for d,_,_ in residues)
    data=[(p,vs) for d,p,vs in residues if d==highest]
    pcheck,check=data[-1]
    M=1; rs=[0]*len(check)
    for p,vs in data[:-1]:
        inv=pow(M,-1,p)
        rs=[r+M*((v-r)*inv%p) for r,v in zip(rs,vs)]
        M*=p
    for v,r in zip(check,rs):
        q=cl.ratrec_int(r,M)
        if q is None or q[1]%pcheck==0 or (q[0]-v*q[1])%pcheck: return False
    return True

def solve(a):
    orders=('degasc_rev','degasc_r3')
    if a.prepare: initialise(a.folder)
    if a.smoke:
        for o in orders: worker((a.folder,o,0))
        print('SMOKE OK: both modular images')
        return
    pending=set(orders)
    start=0
    for count in (64,128,192,288,432,600):
        tasks=[(a.folder,o,i) for o in sorted(pending) for i in range(start,count)]
        with ProcessPoolExecutor(max_workers=a.workers) as pool:
            for _ in pool.map(worker,tasks,chunksize=3): pass
        start=count
        for o in sorted(pending):
            if count<600 and not sampled_enough(a.folder,o,count): continue
            cert=a.folder/(o+'-cert.json')
            rc=command('swarm/M55/recon_fast.py',a.folder/'system.json',a.folder/(o+'.json'),a.folder/o,cert,check=False)
            if rc==3: continue
            if rc: raise RuntimeError('reconstructor failed '+str(rc))
            if not cl.verify(str(a.folder/'system.json'),str(cert),control=True): raise RuntimeError('invalid exact identity')
            print('VERIFIED',o,'sha256',cl.sha256_file(str(cert)),flush=True)
            pending.remove(o)
        if not pending: break
    if pending: raise RuntimeError('more primes required for '+str(pending))
    ds=[fmpq_poly([fmpq(c) for c in json.loads((a.folder/(o+'-cert.json')).read_text())['D']]) for o in orders]
    g=ds[0].gcd(ds[1])
    print('Exact common denominator factors:',g.factor(),flush=True)
    for linear in ([0,1],[-1,8],[-1,24],[-1,32],[1,312],[-5,3]):
        f=fmpq_poly(linear)
        while not g%f: g=g//f
    print('Remaining gcd after six closed loci:',g,'degree',g.degree(),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--prepare',action='store_true')
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--smoke',action='store_true')
    try: solve(p.parse_args())
    except Exception as err:
        print('UNFINISHED',repr(err),flush=True)
        raise SystemExit(3)
