"""Partially homogenized row-module test for the high-coordinate coefficient matrix.

At most three powers in (v1,s2) are retained, removing the projective
boundary in these two coordinates before testing lower parameters. Each
module column has an explicit filtration shift. The shifts affect only
which polynomial multiples are generated and can never exclude a shear.
"""

import argparse
import json

from flint import nmod_mat

from head_macaulay import build, exponents, wt


def rows(eqs, D):
    high=list(exponents([1,1],D))
    idx={v:i for i,v in enumerate(high)}
    data=[]
    for z,(sup,values) in enumerate(eqs):
        deg=max(e[-2]+e[-1] for e in sup)
        for a,b in exponents([1,1],D-deg):
            srow=[set() for _ in high]
            vrow=[{} for _ in high]
            for e in sup:
                srow[idx[e[-2]+a,e[-1]+b]].add(e[:-2])
            for e,v in values.items():
                vrow[idx[e[-2]+a,e[-1]+b]][e[:-2]]=v
            data.append((srow,vrow))
    return high,data


def test(high,data,weights,shifts,D,p,limit):
    cs=[wt(h,shifts) for h in high]
    rs=[max(wt(k,weights)+c for c,ss in zip(cs,s) for k in ss) for s,v in data]
    maps=[]
    carrier=set()
    nr=0
    for (ss,vv),r in zip(data,rs):
        mults=list(exponents(weights,D-r))
        nr+=len(mults)
        for e in mults:
            for j,s in enumerate(ss):
                carrier.update((j,tuple(x+y for x,y in zip(v,e))) for v in s)
        maps.append(mults)
    idx={c:i for i,c in enumerate(sorted(carrier))}
    nc=len(idx)
    if not nc or nr<nc:
        print('D',D,'shape',nr,nc,'deficit',nc-nr,flush=True)
        return False
    if nr*nc>limit:
        print('BOUND','D',D,'shape',nr,nc,flush=True)
        return None
    M=nmod_mat(nr,nc,p)
    i=0
    for (_,coeff),mults in zip(data,maps):
        for e in mults:
            for j,col in enumerate(coeff):
                for v,q in col.items():
                    M[i,idx[j,tuple(x+y for x,y in zip(v,e))]]=q
            i+=1
    r=M.rank()
    print('D',D,'shape',nr,nc,'rank',r,'corank',nc-r,flush=True)
    return r==nc


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,default=13)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--names',default='f3,f4,s1')
    ap.add_argument('--weights',default='1,2,2')
    ap.add_argument('--shifts',default='3,4')
    ap.add_argument('--high-degree',type=int,default=3)
    ap.add_argument('--min-degree',type=int,default=12)
    ap.add_argument('--max-degree',type=int,default=30)
    ap.add_argument('--step',type=int,default=2)
    ap.add_argument('--max-cells',type=int,default=1500000)
    ap.add_argument('--exact-support',default='swarm/X79/axis/generic_support.json')
    args=ap.parse_args()
    names=args.names.split(',')
    weights=list(map(int,args.weights.split(',')))
    shifts=list(map(int,args.shifts.split(',')))
    eqs=build(args.n,names+['v1','s2'],args.prime,False,args.exact_support)
    high,data=rows(eqs,args.high_degree)
    print('names',names,'weights',weights,'shifts',shifts,'base matrix',len(data),len(high),flush=True)
    for D in range(args.min_degree,args.max_degree+1,args.step):
        done=test(high,data,weights,shifts,D,args.prime,args.max_cells)
        if done:
            print('PASS: full column rank of the filtered high-coordinate module.');return 0
        if done is None:
            break
    return 3


if __name__=='__main__':
    raise SystemExit(main())
