"""Exact uniform irreducibility test for the first level-four derivative.

Use X64's rational Laurent chart, eta=iJ/(Q Qbar). Only the highest homogeneous
parts in the six base variables are needed except for the unit coefficient of u.
"""
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"X64"/"lane"))
from universal_r4 import universal


def highest(poly):
    degree = max(sum(ex[:6]) for ex, _ in poly.terms())
    terms = [(ex,co) for ex,co in poly.terms() if sum(ex[:6])==degree]
    assert all(not any(ex[6:14]) for ex,co in terms)
    return degree, terms


def line(terms, point, delta, u):
    total = 0
    for ex,co in terms:
        value = sp.Rational(int(co.p),int(co.q))*delta**ex[-1]
        for j,v in enumerate(point):
            value *= (u if j==4 else v)**ex[j]
        total += value
    return sp.Poly(total,u,domain=sp.QQ)


def main():
    ring, polys = universal()
    A = polys[0][2]
    Au = A.derivative(4)
    assert Au == 48*ring.gen(0)**3*ring.gen(2)**3*ring.gen(3)**3
    assert not Au.derivative(4)
    print("Coefficient of u in A =", Au,flush=True)
    u,eta=sp.symbols("u eta")
    point = (1,2,3,5,None,7)
    delta = 1
    print("Highest coefficients on (t,a,c,d,u,v) =",point,"delta =",delta,flush=True)
    rows = []
    for order,poly in enumerate(polys[:2],1):
        pieces = [highest(f) for f in poly]
        coeffs = [line(terms,point,delta,u) for deg,terms in pieces]
        universal_degree = [deg for deg,terms in pieces]
        print("order",order,"total degrees",universal_degree)
        rows.append(coeffs)
    c,b,a = rows[0]
    root = -a.nth(0)/a.nth(1)
    print("root of A =",root,"B at that root =",b.eval(root),flush=True)
    assert b.eval(root) != 0
    disc=b*b-4*a*c
    factor = disc.sqf_list()
    print("Discriminant squarefree degrees and multiplicities",
          [(p.degree(),m) for p,m in factor[1]])
    assert any(m%2 and p.degree()>0 for p,m in factor[1])
    w = 1
    f,g = [sp.Poly(sum(co.eval(w)*eta**j for j,co in enumerate(row)),eta,domain=sp.QQ)
           for row in rows]
    print("At u =", w, "primitive eta polynomials", f.primitive()[1].as_expr(),
          g.primitive()[1].as_expr(), "gcd", f.gcd(g).as_expr())
    assert f.degree()==g.degree()==2 and f.gcd(g).degree()==0


if __name__=="__main__":
    main()
