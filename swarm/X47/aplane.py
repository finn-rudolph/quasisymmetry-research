# Last updated 2026-11-27 00:32 by X47
"""A two-parameter version of the verified K65 left-relations circuit. The nonzero Cramer minor specializes to the tested line."""
import argparse
import hashlib
import json
import pickle
import time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx
import aleftq as aq

def run(a):
    src=Path(a.core).read_bytes()
    exact=pickle.loads(src)
    L,st,Aline,rels=aq.prepare(a.folder,a.probe)
    R=fmpq_mpoly_ctx.get(('h','s'),ordering='degrevlex')
    aq.ZERO=R.constant(0);aq.ONE=R.constant(1)
    F=[]
    for polynomial in exact['polys']:
        d={}
        for m,c in polynomial.items():
            x,z,w,h,s,g=map(int,m)
            d.setdefault((x,z,w,g),{})[h,s]=fmpq(*c)
        F.append({m:R.from_dict(q) for m,q in d.items()})
    _,line=aq.cl.load_system(str(a.folder/'system.json'))
    for f,expected in zip(F,line):
        got={}
        for m,q in f.items():
            for (i,j),value in q.terms():
                key=(int(j),m)
                got[key]=got.get(key,0)+3**int(i)*value
        assert {(j,m):(int(c.p),int(c.q)) for (j,m),c in got.items() if c}=={key:(c.numerator,c.denominator) for key,c in expected.items()}
    print('all 17 bivariate rows specialize coefficientwise at h=3 to the exact K65 line system',flush=True)
    A={r:{} for r in Aline}
    allrows=set()
    for j in st['pivots']:
        i,mu=L.cols[j]
        for e,q in F[i].items():
            m=tuple(a+b for a,b in zip(e,mu))
            assert m in L.rowidx,('new output monomial',m)
            r=L.rowidx[m];allrows.add(r)
            if r in A:A[r][j]=q
    print('full core hash',hashlib.sha256(src).hexdigest(),'matrix',len(L.rows),len(st['pivots']),'touched rows',len(A),flush=True)
    assert all(rows.keys()==Aline[r].keys() for r,rows in A.items())
    start=time.monotonic()
    def val(q):return q(3,177)
    def deg(q):return int(q.total_degree())
    digest=hashlib.sha256();n=0;last=-1
    for r,supp in sorted(rels,key=lambda v:len(v[1])):
        if not a.minimum<=len(supp)<=a.maximum:continue
        sol=aq.solve(A,r,supp,2147483647,177,degree=deg,evaluate=val)
        D,co=aq.verify(A,r,supp,sol,L.rhs)
        h=hashlib.sha256()
        for j,q in [(r,D)]+sorted(co.items()):
            h.update(repr((j,[(tuple(map(int,m)),str(c)) for m,c in q.terms()])).encode())
        print('verified bivariate row',r,'support',len(supp),'total degrees',deg(D),max(map(deg,co.values())),'secs',round(time.monotonic()-start,1),'hash',h.hexdigest()[:16],flush=True)
        digest.update(h.digest());n+=1;last=r
    print('exact relations',n,'hash',digest.hexdigest(),flush=True)
    if n==77:
        print('VERIFIED generic piece A over Q(h,s): Cramer circuit D(h,s)*g1², nonzero determinant on h=3 by aleftq.txt. Exceptional curve open.',flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('folder',type=Path);ap.add_argument('probe')
    ap.add_argument('--minimum',type=int,default=0);ap.add_argument('--maximum',type=int,default=200)
    run(ap.parse_args())
