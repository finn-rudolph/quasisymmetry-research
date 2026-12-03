"""Macaulay consistency for rotation-Jordan round-axis constraints.

For a universal full-column certificate, extract support over Q before evaluating
the parameter coordinates. Rows are weight-bounded multiples of the equations.
Full column rank, or reaching the augmented structural rank bound after adding
the constant row, puts the constant in the ideal over the parameter field.
"""
from collections import defaultdict
import argparse
from fractions import Fraction as Q
from flint import nmod_mat
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import structural_rank
from jordan import make
from rotation_round import build


def multiples(weights,cap):
    if not weights:
        yield ()
        return
    for i in range(cap//weights[0]+1):
        for tail in multiples(weights[1:],cap-i*weights[0]):
            yield (i,)+tail

def remove_pressure(polys):
    ctx=polys[0].context()
    h,g,j,v,k,s=ctx.gens()
    C=g*(h*h+8)-2*h*j
    e=g*h+2*j
    num=-(C+e*e)
    den=2*C
    result=[]
    for poly in polys:
        groups=defaultdict(dict)
        for exp,coeff in poly.terms():
            i=exp[3]
            groups[i][tuple(exp[:3])+(0,)+tuple(exp[4:])]=coeff
        top=max(groups)
        reduced=sum((ctx.from_dict(f)*num**i*den**(top-i) for i,f in groups.items()),ctx.constant(0))
        if not reduced:continue
        for unit in (C,g,h*h+4):
            while True:
                q,r=divmod(reduced,unit)
                if r:break
                reduced=q
        result.append(reduced)
    assert len(result)==len(polys)-1
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--fixed-h',type=Q)
    ap.add_argument('--n',default=9,type=int)
    ap.add_argument('--prime',default=40009,type=int)
    ap.add_argument('--parameters',default='h=1,g=3')
    ap.add_argument('--weights',default='1,1,2,2')
    ap.add_argument('--limit',type=int,default=12)
    ap.add_argument('--eliminate-v',action='store_true')
    args=ap.parse_args()
    if args.fixed_h is None:
        names,rows=build(args.n,0)
        polys=[q.num for q in rows]
    else:
        names,polys=make(args.n,Q(1),Q(0),args.fixed_h,0)
    prime=args.prime
    params=dict(s.split('=') for s in args.parameters.split(',') if s)
    pars={v:Q(s) for v,s in params.items()}
    if args.eliminate_v:
        assert args.fixed_h is None and 'v' not in pars
        polys=remove_pressure(polys)
        pars['v']=Q(0)  # v has already been removed from all polynomials.
    unk=[i for i,v in enumerate(names) if v not in pars]
    w=tuple(int(s) for s in args.weights.split(','))
    assert len(w)==len(unk)
    zeros=(0,)*len(w)
    print('unknowns',[names[i] for i in unk],'weights',w,'params',pars,flush=True)
    def wt(m):return sum(i*j for i,j in zip(m,w))
    def mod(q):return int(q.p)*pow(int(q.q),-1,prime)%prime
    data=[]
    for poly in polys:
        row=defaultdict(int)
        for exp,c in poly.terms():
            val=mod(c)
            for i,v in enumerate(names):
                if v in pars:
                    x=pars[v]
                    val=(val*pow(x.numerator*pow(x.denominator,-1,prime)%prime,int(exp[i]),prime))%prime
            m=tuple(int(exp[i]) for i in unk)
            # Keep the full universal support even when specialization cancels.
            row[m]=(row[m]+val)%prime
        data.append((max(map(wt,row)),row))
    print('weighted degrees',[d for d,_ in data],flush=True)
    for D in range(min(q[0] for q in data),args.limit+1):
        mat=[]; mons=set()
        for d, f in data:
            if d>D:continue
            for mum in multiples(w,D-d):
                line={tuple(a+b for a,b in zip(exp,mum)):v for exp,v in f.items()}
                mat.append(line)
                mons.update(line)
        cs=sorted(mons)
        if zeros not in cs:continue
        ci={mon:i for i,mon in enumerate(cs)}
        indices=[(i,ci[m]) for i,row in enumerate(mat) for m in row]+[(len(mat),ci[zeros])]
        ii,jj=zip(*indices)
        sup=csr_matrix(([1]*len(ii),(ii,jj)),shape=(len(mat)+1,len(cs)))
        upper=int(structural_rank(sup))
        if len(mat)<upper:continue
        M=nmod_mat([[row.get(x,0) for x in cs] for row in mat],prime)
        rk=M.rank()
        print('D',D,'rows',len(mat),'cols',len(cs),'rank',rk,'augmented rank upper bound',upper,flush=True)
        if rk==upper:
            print('PASS: generic parameter fibres lack solutions by a nonzero minor and a matching rank upper bound.')
            return 0
    print('UNFINISHED: chosen monomial bounds did not certify generic emptiness.')
    return 3

if __name__=='__main__':raise SystemExit(main())
