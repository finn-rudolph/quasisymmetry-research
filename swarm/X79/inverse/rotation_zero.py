"""All strength and profiles on the h=0 round rotational Jordan stratum.

Separate j=0 and j!=0, remove V0 by its forced relation, and (when j!=0)
use t=j²/g and l=k/j. Each row has a definite j parity. Finite truncation.
"""
import argparse
from fractions import Fraction as Q
from jordan import make,setup
from qslib import singular

def build(n,p,branch):
    orig,fs=make(n,Q(1),Q(0),Q(0),p)
    assert orig==['g','h3','p3','h4','p4']
    names=['g','t','l','s'] if branch=='nonzero' else ['g','k','s']
    cast,gs=setup(names,p)
    def coeff(c):return cast(int(c) if p else Q(int(c.p),int(c.q)))
    if branch=='nonzero':
        g,t,l,s=gs;v=-(t+2)*cast(Q(1,4));units=(g,t,t+2)
    else:
        g,k,s=gs;v=cast(Q(-1,2));units=(g,)
    out=[]
    for f in fs:
        z=cast(0)
        if branch=='nonzero':
            parity={(a+b)%2 for (_,a,_,b,_),_ in f.terms()};assert len(parity)==1
            for (A,a,c,b,r),coef in f.terms():
                z+=coeff(coef)*g**A*(g*t)**((a+b)//2)*v**c*l**b*s**r
        else:
            for (A,a,c,b,r),coef in f.terms():
                if not a:z+=coeff(coef)*g**A*v**c*k**b*s**r
        if not z:continue
        for unit in units:
            while True:
                q,rem=divmod(z,unit)
                if rem:break
                z=q
        out.append(z)
    print('branch',branch,'reduced polynomials',[(len(f),int(f.total_degree())) for f in out],flush=True)
    return names,out,units

def main():
    ap=argparse.ArgumentParser();ap.add_argument('branch',choices=['zero','nonzero']);ap.add_argument('--prime',type=int,default=0);ap.add_argument('--n',type=int,default=9);ap.add_argument('--seconds',type=int,default=15);args=ap.parse_args()
    names,fs,units=build(args.n,args.prime,args.branch)
    tostr=lambda f:singular.poly(f,variables=names,char=args.prime)
    code=singular.ring(args.prime,names+['iv'])
    guard=units[0]
    for u in units[1:]:guard*=u
    code+='\nideal I='+','.join(tostr(f) for f in fs)+',iv*('+tostr(guard)+')-1;\n'
    code+='option(redSB);ideal G=std(I);\n'+singular.emit('dimension','dim(G)')+singular.emit('unit','(reduce(1,G)==0)')
    result=singular.run(code,timeout=args.seconds,max_rss_gb=2)
    print(result.summary(),flush=True)
    if not result.ok:print('UNFINISHED: no complete Groebner output.');return 3
    print(result.values,flush=True)
    return 0
if __name__=='__main__':raise SystemExit(main())
