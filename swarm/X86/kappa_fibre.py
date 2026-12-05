"""Weighted first-factor chart, with the tangential r free through the exceptional fibre.

The pivots are W30 and projected H30 in (n,A), then W31/z in e, where
h=(1+r)/(3r-1)+e. No division by the exceptional polynomial p is made.
"""
import sys
import sympy as sp
from affine_graph import Scalars, sym
from kappa_chart import row_tables, reduce_rows, jets, leading


def main(engine):
    r,c,d,kap,e = sp.symbols("r c d kap e")
    h0 = (r+1)/(3*r-1)
    sc = Scalars({"h":h0+e})
    keys = ("W30","W31","H30","H41","H42")
    tab = row_tables(engine,3,sc,keys)
    reduce_rows(tab,sc,("H30","H41","H42"))
    t = jets(tab,sc,3)
    wn = t["W30"][(1,0,0,0)]
    bn = t["W31"][(1,0,0,0)]
    n1 = -t["W30"][(0,1,0,0)]/wn
    ser = [{1:n1},{1:sc.O},{},{}]
    def coef(key, k):
        return leading(sc,t[key],ser,k)
    def check(val,expected):
        delta = val-sc.from_expr(expected)
        assert not delta.n, sym(delta)
    check(n1,16*c/(3*r-1)-8*d)
    for key in tab:
        assert not coef(key,1).n, key
    for key in ("PH41","PH42"):
        assert not coef(key,2).n, key
    qa = coef("PH30",2)
    A2 = -qa/t["PH30"][(0,0,1,0)]
    q_expected = 64*(r-1)**2/(3*(3*r-1)*(7*r**2+4*r+1))
    check(qa,q_expected)
    check(A2,3*q_expected/(4*kap*((1-r*h0)/16)))
    ser[2][2] = A2
    rw,rb = coef("W30",2),coef("W31",2)
    ser[3][1] = sc.O
    ew,eb = coef("W30",2)-rw,coef("W31",2)-rb
    det = wn*eb-bn*ew
    check(det,-(h0+1)*(r+1)*(4*h0*r+h0+r)*(3*r-1)/(65536*c**3*d**2))
    ser[0][2],ser[3][1] = (ew*rb-eb*rw)/det, (bn*rw-wn*rb)/det
    for key in ("W30","W31","PH30","PH41","PH42"):
        assert not coef(key,2).n, key
    xx = 2*r*r+11*r-3
    def guard(label, value):
        expr = sym(value)
        num,den = sp.fraction(expr)
        assert sp.gcd(num,xx)==1 and sp.gcd(den,xx)==1
        print(label,expr,flush=True)
    guard("W30_n",wn)
    guard("transverse determinant in e",det)
    guard("radial A pivot",t["PH30"][(0,0,1,0)])
    guard("radial static quadratic",qa)
    guard("A/z^2",A2)
    for label,v in (("F_b",(1-r*h0)/16),("D2",4*r*h0+h0+r)):
        guard(label,sc.from_expr(v))
    g1 = sym(ser[3][1]*sc.from_expr(3*r-1))
    num, den = sp.fraction(g1)
    # Keep the full position field, reducing only the algebraic variable r.
    g1_at_x = -768*((22*r+127)*c+(3-2*r)*d)/23
    assert sp.gcd(den,xx)==1
    assert sp.rem(num-den*g1_at_x,xx,r).expand()==0
    assert sp.gcd(3-2*r,xx)==1
    print("g/z at the two roots",g1_at_x,flush=True)
    print("static projected H41,H42 quadratics vanish identically at (N,1,0) on g=0",flush=True)
    h41,h42 = coef("PH41",3),coef("PH42",3)
    common = 48*(r-1)**2/(c*d*(3*r-1)**2*(7*r**2+4*r+1))
    check(h41, common*(2*c+(3*r-1)*d))
    check(h42, common*(-2*c+(3*r-1)*d))
    guard("H41 cubic",h41)
    guard("H42 cubic",h42)
    guard("cubic difference",h41-h42)
    print("both roots: gcd with p is 1 for every displayed numerator and denominator",flush=True)
    print("complete",flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
