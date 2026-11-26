# Last updated 2026-11-26 18:52 by X43
"""Compute and factor the separating-coordinate discriminant. Keep every large stage in job scratch."""
import argparse
from pathlib import Path
from flint import ctx, nmod_mpoly_ctx,nmod_mpoly
import sys
sys.path.insert(0,'swarm/X43/work')
from inputs import digest

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('file',type=Path);ap.add_argument('--threads',type=int,default=8);ap.add_argument('--control',action='store_true')
    a=ap.parse_args();ctx.threads=a.threads
    assert digest(a.file)=='c6b2e02f2cc89b4d7ee1475140d7991ec0e8ac3c94945169b501e0bf1f1000bf'
    p=65521
    B=nmod_mpoly_ctx.get(['x','b','y','m','h','g'],p)
    f=nmod_mpoly(a.file.read_text(),ctx=B)
    R=nmod_mpoly_ctx.get(['m','h','g'],p); f=R.from_dict({e[3:]:v for e,v in f.to_dict().items()})
    if a.control: f=f.subs({'g':6})
    delta=f.discriminant('m')
    # Weighted homogeneity bounds total degree by 38*66-20*19=2128; the generic line attains it.
    D=nmod_mpoly_ctx.get(['h','g'],p); delta=D.from_dict({e[1:]:c for e,c in delta.to_dict().items()})
    expected=1928 if a.control else 2128
    assert delta.total_degree()==expected
    loc=a.file.parent/('line_disc' if a.control else 'plane_disc')
    loc.mkdir(exist_ok=True)
    def save(poly,name):
        opt=loc/name;opt.write_text(str(poly))
        print('POLY',name,'degree',poly.total_degree(),'terms',len(poly),'sha256',digest(opt),flush=True)
    save(delta,'discriminant.txt')
    c,sq=delta.factor_squarefree(); total=D.constant(int(c))
    for s,j in sq:
        save(s,f'squarefree_{j}.txt');total*=s**j
    assert total==delta
    for s,j in sq:
        c,fac=s.factor();check=D.constant(int(c))
        for i,(d,k) in enumerate(fac):
            check*=d**k;save(d,f'factor_{j}_{i}_{k}.txt')
            if len(d)<25: print('SMALL',d,flush=True)
        assert s==check
    print('VERIFIED factor products',flush=True)
if __name__=='__main__':main()
