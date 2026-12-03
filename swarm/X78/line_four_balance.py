"""Reduce velocity-fibre equations using the reciprocal of their univariate guard."""
import argparse
from hashlib import sha256
from pathlib import Path
from random import Random

from flint import nmod_mpoly_ctx
from line_four_raw import extract
from qslib import msolve


def build(path,span=0,offset=0):
    R,p,fs,g=extract(path)
    names=R.names()
    assert names[-1]=='y' and all(not any(m[:-1]) for m in g.to_dict())
    assert g.degrees()[-1]>0
    B=nmod_mpoly_ctx.get(('z',*names),modulus=p)
    z=B.gen(0)
    def embed(f):return B.from_dict({(0,*m):v for m,v in f.terms()})
    gb=embed(g);guard=z*gb-1
    eq=[guard]
    rng=Random(78413)
    tests=[]
    for _ in range(2):
        vals=tuple(rng.randrange(1,p) for nm in names)
        gg=int(g(*vals))
        assert gg
        tests.append((vals,pow(gg,-1,p)))
    print('source',path.name,'sha256',sha256(path.read_bytes()).hexdigest(),'guard degree',g.total_degree(),flush=True)
    for i,f in enumerate(fs):
        coeffs=[];q=f
        while q:
            q,r=divmod(q,g)
            coeffs.append(r)
        assert sum((c*g**j for j,c in enumerate(coeffs)),R.constant(0))==f
        rs=[embed(c) for c in coeffs]
        out=[]
        for k in range(len(rs)):
            h=sum((c*(gb**(j-k) if j>=k else z**(k-j)) for j,c in enumerate(rs)),B.constant(0))
            out.append(h)
        low=min(h.total_degree() for h in out)
        chosen=[j for j,h in enumerate(out) if h.total_degree()<=low+span]
        if offset:
            j=min(range(len(out)),key=lambda k:(out[k].total_degree(),len(out[k])))
            chosen=sorted(set(chosen)|set(range(max(0,j-offset),min(len(rs),j+offset+1))))
        for k in chosen:
            h=out[k]
            for vals,giv in tests:
                assert int(h(giv,*vals))==int(f(*vals))*pow(giv,k,p)%p
            eq.append(h)
        print(i,'original deg',f.total_degree(),'guard-adic length',len(rs),'minimal deg',low,'selected shifts',chosen,flush=True)
    dest=path.with_suffix(f'.balanced{span}x{offset}.in')
    msolve.write_input(dest,eq,p,variables=B.names(),keep_unused=True)
    print('input',dest.name,'rows',len(eq),'sha256',sha256(dest.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path);ap.add_argument('--span',type=int,default=0);ap.add_argument('--offset',type=int,default=0)
    args=ap.parse_args();build(args.input,args.span,args.offset)
