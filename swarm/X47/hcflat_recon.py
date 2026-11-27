# Last updated 2026-11-27 06:32 by X47
"""Reconstruct an order-four coefficient basis, and verify the flatness hypotheses separately."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import pickle
import random
import sys

from hcflat import NAMES, P, key, originals, snapshot
from qslib import singular

sys.path.insert(0,'swarm/M55')
from cert_line import PRIMES, ratrec_int

def image(args, p):
    path=args.folder/f'mod_{p}.pkl'
    if not path.exists():
        ok=snapshot(args.coefficients,args.folder,p,args.threads,args.seconds,args.gb)
        if not ok:raise SystemExit(3)
    return pickle.loads(path.read_bytes())

def merge(crt, new, n, p):
    inverse=pow(n,-1,p)
    for lm, coeffs in crt.items():
        row=new[lm]
        for m, a in coeffs.items():
            coeffs[m]=a+n*((row.get(m,0)-a)*inverse%p)
        for m,b in row.items():
            if m not in coeffs:coeffs[m]=n*(b*inverse%p)

def reduce_fraction(q,p):
    n,d=q
    return n*pow(d,-1,p)%p if d%p else None

def reconstruct(args):
    p0=image(args,P)
    p1=image(args,65519)
    thin=args.folder/f'thin_{P}.pkl'
    if thin.exists():
        assert p0==pickle.loads(thin.read_bytes())
        print('independent p image and thin H=0 basis agree coefficientwise',flush=True)
    assert p0.keys()==p1.keys()
    crt=None
    n=1
    count=0
    checkpoints={4,8,12,16,24,32,48,64,96,128,160,192,224,args.primes}
    for q in PRIMES[:args.primes]:
        cur=image(args,q)
        if cur.keys()!=p0.keys():
            print('incompatible leading monomials at q',q,flush=True)
            continue
        count+=1
        if crt is None:crt=cur
        else:merge(crt,cur,n,q)
        n*=q
        if count not in checkpoints:continue
        rng=random.Random(701)
        samples=[]
        for lm,values in crt.items():
            if len(values)<2:continue
            keys=rng.sample(list(values),min(len(values),3))
            samples.extend((lm,m,values[m]) for m in keys)
        def match(lm,m,value):
            return value is not None and reduce_fraction(value,P)==p0[lm].get(m,0) and reduce_fraction(value,65519)==p1[lm].get(m,0)
        n_ok=sum(match(lm,m,ratrec_int(a,n)) for lm,m,a in samples)
        print('CRT',count,'images, modulus bits',n.bit_length(),'probe agreement',n_ok,'/',len(samples),flush=True)
        if n_ok!=len(samples):continue
        recovered={}
        height=0
        for lm,values in crt.items():
            row={}
            for m,a in values.items():
                value=ratrec_int(a,n)
                if not match(lm,m,value):
                    print('full reconstruction still unsettled at',count,'images',flush=True)
                    break
                u,v=value
                if u:
                    row[m]=value
                    height=max(height,abs(u).bit_length()+v.bit_length())
            else:
                recovered[lm]=row
                continue
            break
        if recovered.keys()!=p0.keys():continue
        out=args.folder/'Q_basis.pkl'
        data=pickle.dumps({'basis':recovered,'modulus':n,'images':count})
        out.write_bytes(data)
        print('FULL rational candidate',len(recovered),'leading monomials, max rational height',height,
              'bytes',len(data),'sha256',sha256(data).hexdigest(),flush=True)
        return
    print('NO RECONSTRUCTION with the supplied prime count',flush=True)
    raise SystemExit(3)

def verify(args):
    qdata=(args.folder/'Q_basis.pkl').read_bytes()
    D=pickle.loads(qdata)['basis']
    pp=image(args,P)
    assert all(max(row,key=key)==m and row[m]==(1,1) for m,row in D.items())
    assert all(d%P for row in D.values() for n,d in row.values())
    modulo={m:{e:v for e,q in row.items() if (v:=reduce_fraction(q,P))} for m,row in D.items()}
    assert modulo==pp
    print('p equality passes, Q basis SHA256',sha256(qdata).hexdigest(),flush=True)
    Q=[{e:Fraction(*q) for e,q in D[m].items()} for m in sorted(D,key=key)]
    sc=[singular.ring(0,NAMES),singular.ideal(Q,NAMES,name='B')]
    if args.mode=='gb':
        sc.append(singular.emit('verify','system("verifyGB",B)'))
    else:
        sc+=['attrib(B,"isSB",1);',singular.ideal(originals(args.coefficients),NAMES),
             singular.emit('verify','size(reduce(I,B))==0')]
    ans=singular.run('\n'.join(sc),timeout=args.seconds,max_rss_gb=args.gb)
    print(args.mode,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok or ans.values['verify']!='1':raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['reconstruct','gb','inclusion'])
    p.add_argument('coefficients');p.add_argument('folder',type=Path);p.add_argument('--primes',type=int,default=24)
    p.add_argument('--threads',type=int,default=4);p.add_argument('--seconds',type=int,default=150)
    p.add_argument('--gb',type=float,default=2.6);a=p.parse_args()
    (reconstruct if a.mode=='reconstruct' else verify)(a)
