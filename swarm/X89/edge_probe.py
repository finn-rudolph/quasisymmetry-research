"""Eliminate the remaining profile terms by constant linear combinations of edge equations."""
import argparse
from collections import defaultdict

import sympy as sp
from collision_faces import forms


def eliminate(pos,ids,verbose=True):
    r,f,fs=forms("second",pos,(0,3,6,1,*ids))
    y,g=sp.symbols("y g")
    line=defaultdict(list)
    pure=[]
    for i,p in [(0,f),*fs.items()]:
        expression=0
        for ex,c in p.terms():
            z,h=map(int,ex[:2])
            assert 2*z+3*h==(24 if i==0 else 21)
            d=tuple(map(int,ex[2:]))
            gi=r.ring.names().index("g")-2
            power=(h-(0 if i==0 else 1))//2
            q=sp.Rational(int(c.p),int(c.q))
            if sum(d)==d[gi]:
                expression+=q*y**power*g**d[gi]
            else:
                line[power,d].append((i,q))
        pure.append(expression)
    keys=[0,*fs]
    A=sp.zeros(len(line),len(keys))
    for j,row in enumerate(line.values()):
        for i,q in row:
            A[j,keys.index(i)]=q
    ker=A.nullspace()
    P=[]
    for vec in ker:
        val=sp.Poly(sum(v*p for v,p in zip(vec,pure)),y,g)
        if val:
            P.append(val.clear_denoms(convert=True)[1].primitive()[1].as_expr())
            if verbose:
                print("comb",[(i,str(v)) for i,v in zip(keys,vec) if v],"poly",sp.factor(P[-1]))
    GB=sp.groebner(P,y,g,order="lex")
    print("position",pos,"univariate",[(str(sp.factor(p))) for p in GB if not p.has(y)],flush=True)
    if verbose:
        print("basis",[(str(sp.factor(p))) for p in GB],flush=True)
    return P,GB


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--position",nargs=3,type=int,default=(1,3,5))
    ap.add_argument("--rows",nargs="+",default=[2,4,5,7,8],type=int)
    args=ap.parse_args()
    eliminate(args.position,args.rows)
