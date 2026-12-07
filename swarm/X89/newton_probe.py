"""Discover candidate positive valuations for h from the scalar norms and minors."""
import argparse
from fractions import Fraction
from itertools import combinations

import sympy as sp
from flint import fmpq

from radial import Radial, sample, front


def slopes(f):
    pts=front(f)
    ans=[]
    for (x,y),(X,Y) in combinations(pts,2):
        r=Fraction(int(X-x),int(y-Y))
        if all(int(i)+r*int(j)>=int(x)+r*int(y) for i,j in pts):
            ans.append(r)
    return sorted(set(ans))


def initial(f,r):
    order=min(int(m[0])+r*int(m[1]) for m,c in f.terms())
    X=sp.Symbol("H")
    coeffs={}
    for m,c in f.terms():
        if int(m[0])+r*int(m[1])==order:
            assert not any(m[2:])
            coeffs[(int(m[1]),)]=sp.Rational(int(c.p),int(c.q))
    p=sp.Poly.from_dict(coeffs,X,domain=sp.QQ)
    while p.TC()==0:
        p=p.exquo(sp.Poly(X,X,domain=sp.QQ))
    return order,p.monic()


def probe(name,degree,weights):
    r=Radial(degree,weights,sample(name),indices=(0,3,6,1,2,4,5,7,9,12,15,18,21))
    vals,rem=r.solve()
    s0,s1=vals[2]
    tests={}
    for i,(a,b) in rem.items():
        tests[i]=a*a+a*b*s1-b*b*s0
    for (i,(a,b)),(j,(c,d)) in combinations(rem.items(),2):
        tests[i,j]=a*d-b*c
    print("case",name,"norm(1) front",front(tests[1]),flush=True)
    for rate in slopes(tests[1]):
        order,g=initial(tests[1],rate)
        print("rate",rate,"norm(1) order",order,sp.factor(g.as_expr()))
        for key,f in tests.items():
            if f:
                o,p=initial(f,rate)
                d=g.gcd(p)
                if d!=g:
                    print(" witness",key,"order",o,sp.factor(p.as_expr()),"gcd left",sp.factor(d.as_expr()))
                    g=d
                    if g.degree()==0:
                        break
        print(" remaining",sp.factor(g.as_expr()),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cases",nargs="+")
    ap.add_argument("--degree",type=int,default=16)
    ap.add_argument("--weights",nargs=2,type=int,default=(1,1))
    args=ap.parse_args()
    for name in args.cases:
        probe(name,args.degree,args.weights)
