# Last updated 2026-11-26 23:57 by X47
"""Price K65 on the reduced one-parameter chart. The exact identity sought is D(z)*t = sum C_i F_i."""
import sys, argparse, json, random
from pathlib import Path
from supp import data_b
sys.path.insert(0,'swarm/M55')
import cert_line as cl
import numpy as np
from flint import nmod_poly
def prepare(src,supp,folder,orders):
    names,rows,rhs=data_b(src)
    folder.mkdir(parents=True,exist_ok=True)
    sysfile=str(folder/'system.json')
    spfile=str(folder/'supp.json')
    sha=cl.write_system(sysfile,'z',names,rows,[str(i) for i in range(len(rows))],{'core':cl.sha256_file(src)},rhs={rhs:1})
    Path(spfile).write_text(json.dumps({'system_sha256':sha,'support':json.loads(Path(supp).read_text())}))
    print('system',sha,flush=True)
    for order in orders:
        cl.struct(sysfile,spfile,str(folder/(order+'.json')),order=order)
def denominator(fn):
    with np.load(fn) as d:
        P=int(d['P']); X=d['ser'].astype(np.int64); z0=int(d['t0'])
    n=len(X); margin=20
    wgen=random.Random(451)
    w=np.array([wgen.randrange(1,P) for _ in range(X.shape[1])],dtype=np.int64)
    dot=(X@(w>>16)%P*65536+X@(w&65535)%P)%P
    den=cl.ratrec_poly(nmod_poly(dot.tolist(),P),nmod_poly([0]*n+[1],P),P,(n-margin)//2)[1]
    if not all(nmod_poly(col.tolist(),P).mul_low(den,n).degree()<n-margin for col in X.T):
        raise ValueError('insufficient series length for a common denominator')
    den=den.compose(nmod_poly([(-z0)%P,1],P))
    return den*pow(int(den[den.degree()]),-1,P)
def probe(folder,orders,N):
    ds=[]
    for order in orders:
        prefix=str(folder/order)
        cl.series(str(folder/'system.json'),str(folder/(order+'.json')),prefix,0,1,N)
        d=denominator(prefix+'_'+str(cl.PRIMES[0])+'.npz')
        print(order,'common denominator degree',d.degree(),flush=True)
        ds.append(d)
    g=ds[0]
    for d in ds[1:]: g=g.gcd(d)
    p=cl.PRIMES[0]
    for a in [0,8,24,32]:
        f=nmod_poly([-1,a],p) if a else nmod_poly([0,1],p)
        v=0
        while not g%f:
            g=g//f;v+=1
        print('factor',str(f),v)
    print('residual gcd degree',g.degree(),'polynomial',g.monic() if hasattr(g,'monic') else g*pow(int(g[g.degree()]),-1,p),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['prepare','probe']);ap.add_argument('folder',type=Path)
    ap.add_argument('--core',default='swarm/X47/scratch/res10.pkl')
    ap.add_argument('--sup',default='swarm/X47/scratch/Bsup.json')
    ap.add_argument('--orders',default='degasc_rev,degasc_r3')
    ap.add_argument('--N',type=int,default=2500)
    a=ap.parse_args()
    try:
        if a.mode=='prepare': prepare(a.core,a.sup,a.folder,a.orders.split(','))
        else: probe(a.folder,a.orders.split(','),a.N)
    except (ValueError,AssertionError) as err:
        print('unfinished:',err,flush=True)
        raise SystemExit(3)
