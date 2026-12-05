"""Rational parameterizations and exceptional rank loci of the angular equations."""
from pathlib import Path
from itertools import combinations
import sys
import sympy as sp


def source(name):
    lines=Path(__file__).with_name(name).read_text().splitlines()
    assert lines[-1]=="complete"
    return [(line.split(" ",1)[0],sp.sympify(line.split(" position coefficients ",1)[1])) for line in lines if " position coefficients " in line]


def second():
    r,o,eta,chi=sp.symbols("r o eta chi")
    rows=source("second_angular.txt")
    H=rows[0][1][0]
    o0=sp.factor(-H.subs(o,0)/H.diff(o))
    print("omega",o0)
    polys=[]
    for _,fs in rows[1:]:
        for p in fs:
            f=sp.Poly(p,eta,chi)
            assert f.total_degree()<=1
            polys.append(tuple(sp.cancel(f.coeff_monomial(m).subs(o,o0)) for m in (eta,chi,1)))
    gcd=None
    params=None
    for (a,b,c),(d,e,f) in combinations(polys,2):
        det=sp.cancel(a*e-b*d)
        if det:
            num=det.as_numer_denom()[0]
            gcd=num if gcd is None else sp.gcd(gcd,num)
            if params is None:
                params=sp.factor((b*f-e*c)/det),sp.factor((d*c-a*f)/det)
            if gcd.is_number:break
    assert params
    g=sp.factor(gcd)
    print("common rank drop",g)
    ee,xx=params
    remainders=[sp.factor(a*ee+b*xx+c) for a,b,c in polys]
    print("eta",ee)
    print("chi",xx)
    print("nonzero remaining equations",sum(bool(x) for x in remainders))
    if any(remainders):print("gcd",sp.factor(sp.gcd_list([p.as_numer_denom()[0] for p in remainders])))
    return r,{"r":r,"h":-r/(4*r+1),"o":o0,"chi":xx,"eta":ee},g


if __name__=="__main__":
    second()
    print("complete")
