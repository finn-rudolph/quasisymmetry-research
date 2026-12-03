"""Exact Groebner check on a specified rotation-Jordan axis and shear slice."""
import argparse
from fractions import Fraction as Q
from jordan import make
from qslib import singular

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',default=9,type=int)
    ap.add_argument('--ell',type=Q,default=Q(1))
    ap.add_argument('--b',type=Q,default=Q(0))
    ap.add_argument('--h',type=Q,default=Q(0))
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--timeout',type=int,default=45)
    arg=ap.parse_args()
    names,polys=make(arg.n,arg.ell,arg.b,arg.h,arg.prime)
    code=singular.ring(arg.prime,names+['iv'])
    terms=[singular.poly(p,variables=names,char=arg.prime) for p in polys]
    terms.append('iv*g*p3-1')
    code+='\nideal I='+','.join(terms)+';\n'
    code+='option(redSB); ideal G=std(I);\n'
    code+=singular.emit('dimension','dim(G)')+singular.emit('count','size(G)')
    code+=singular.emit('unit','(reduce(1,G)==0)')
    result=singular.run(code,timeout=arg.timeout,max_rss_gb=2)
    print(result.summary(),flush=True)
    if not result.ok:
        print('UNFINISHED: Groebner computation did not give a complete answer.')
        return 3
    print(dict(result.values),flush=True)
    return 0

if __name__=='__main__':raise SystemExit(main())
