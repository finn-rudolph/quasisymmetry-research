"""Exact low coefficients in the two highest-weight inverse data."""
import argparse
from hodograph import context,generate

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,default=11)
    ap.add_argument('--ell',default='sym')
    ap.add_argument('--prime',type=int,default=0)
    args=ap.parse_args()
    from fractions import Fraction as Q
    names,t,cast=context(args.prime,None if args.ell=='sym' else Q(args.ell))
    rows,_=generate(args.n,t,cast,verify=False)
    for n,j,row,s in rows:
        print('row',n,j)
        C=row.context()
        coeff={}
        for e,v in row.to_dict().items():
            key=e[4:6]
            m=e[:4]+(0,0)+e[6:]
            coeff.setdefault(key,{})[m]=v
        for k,p in sorted(coeff.items()):
            if sum(k)<1:continue
            f=C.from_dict(p)
            if len(f)<42:
                print('coefficient',k,f.factor(),flush=True)
            else:print('coefficient',k,'terms',len(f),flush=True)
