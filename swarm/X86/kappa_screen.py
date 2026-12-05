"""Independent physical-engine certificates for the open K0 screening and P1,P2,P5,P6,P7."""
import sys
import sympy as sp
from affine_graph import Scalars, graph, sym
from kappa_chart import jets, reduce_rows
from kappa_physical import physical_tables

r,h,c,d,kap = sp.symbols("r h c d kap")
N,Z,A = (1,0,0),(0,1,0),(0,0,1)


def check(actual,expected):
    assert sp.cancel(actual-expected) == 0, (actual,expected)


def open_strata():
    fb = (1-r*h)/16
    for label,sub,piv,checks in (
        ("ordinary",{},("W30","W31"),(("H30",-4*kap*fb/3),("J",-4*kap*fb))),
        ("U0",{"r":-1},("H30","J"),(("W30",-kap*(h+1)*(3*h+1)/(128*d)),)),
        ("V0",{"h":-1},("H30","J"),(("W30",kap*(r+1)*(3*r+1)/(128*c)),)),
        ("D2",{"h":-r/(4*r+1)},("W30","H30"),(("J",-2*kap*fb),)),
        ("D2 alternate",{"h":-r/(4*r+1)},("W31","H30"),(("J",-2*kap*fb),)),
    ):
        sc = Scalars(sub)
        ks = tuple(dict.fromkeys((*piv,*(k for k,x in checks))))
        tab = physical_tables(1,sc,ks)
        assert all(not row.get((0,0,0),sc.Z).n for row in tab.values())
        det,_,out = graph(tab,sc,1,piv,clock=2)
        print(label,"pivot",sym(det),flush=True)
        for k,expected in checks:
            value = sym(out[1][k])
            check(value,expected.subs({sp.Symbol(k):v for k,v in sub.items()}))
            print(label,k,"coefficient of A",value,flush=True)


def points12():
    sc = Scalars({})
    keys = ("H30","J","W30","W31","DW30")
    tab = physical_tables(1,sc,keys)
    _,_,out = graph(tab,sc,1,("H30","J"),clock=2)
    first = {k:sym(out[1][k]) for k in keys[2:]}
    third = sp.Rational(-1,3)
    for label,pair in (("P1",(-1,third)),("P2",(third,-1))):
        at = dict(zip((r,h),pair))
        sc = Scalars(dict(zip(("r","h"),pair)))
        tab = physical_tables(2,sc,keys)
        det,_,out = graph(tab,sc,2,("H30","J"),clock=2)
        cols = []
        for k in keys[2:]:
            assert not out[1][k].n
            cols.append([sp.factor(first[k].diff(v).subs(at)) for v in (r,h)]+[sym(out[2][k])])
        slope = sp.factor(sp.Matrix([row[:2] for row in cols[:2]]).det())
        full = sp.factor(sp.Matrix(cols).det())
        if label == "P1":
            factor = 8*c**2*kap+48*c*d*kap-18*c-144*d**2*kap+25*d
        else:
            factor = 144*c**2*kap-48*c*d*kap-25*c-8*d**2*kap+18*d
        check(full,-kap**3*factor/(1179648*c**2*d**2))
        # Each slope minor is a nonzero rational monomial in c,d,kappa.
        assert not sp.cancel(slope*c*d/kap**2).free_symbols and slope!=0
        print(label,"normal pivot",sym(det),"two rate slopes minor",slope,flush=True)
        print(label,"(W30,W31,DW30) three-column minor",full,flush=True)


def origin():
    sc = Scalars({"r":0,"h":0})
    keys = ("H30","W30","W31","H41","H42")
    tab = physical_tables(2,sc,keys)
    reduce_rows(tab,sc,("H41","H42"))
    S = sp.Symbol("Z")
    H = tab["H30"]
    nf = -sym(H.get(A,sc.Z)/H[N])-S*sym(H.get(Z,sc.Z)/H[N])
    polys = []
    for k in ("PH41","PH42"):
        quad = sp.factor(sum((sym(v)*nf**i*S**j for (i,j,a),v in tab[k].items() if i+j+a==2),sp.S.Zero))
        print("P5",k,"quadratic",quad,flush=True)
        if k=="PH42":
            check(sp.expand(quad).coeff(S,2),1/(8*c**2))
        polys.append(sp.fraction(quad)[0])
    res = sp.resultant(*polys,S)
    coeffs = sp.Poly(res,c,d).coeffs()
    gcd = sp.Poly(sp.gcd_list(coeffs),kap).monic().as_expr()
    assert gcd == kap
    print("P5 monic gcd of position coefficients of the resultant",gcd,flush=True)


def field_witness(label,val,mod,zero=False):
    num,den = sp.fraction(sp.cancel(sym(val)))
    def reduced(expr):
        return sp.Poly(sp.rem(expr,mod,r).expand(),c,d)
    pn,pd = reduced(num),reduced(den)
    def witness(poly):
        for (i,j),q in poly.terms():
            terms = sp.Poly(q,kap).terms()
            if len(terms)==1:
                (k,),v = terms[0]
                if not v or v.free_symbols-{r}:
                    continue
                if sp.gcd(v,mod)==1:
                    return (i,j),sp.factor(v*kap**k)
        raise AssertionError(("no all-kappa position witness",label,poly))
    denom_witness = witness(pd)
    if zero:
        assert pn.is_zero
        print(label,"zero at both roots; denominator witness",denom_witness,flush=True)
    else:
        print(label,"position monomial and coefficient in numerator",witness(pn),
              "denominator",denom_witness,flush=True)


def points67():
    e = sp.Symbol("e")
    h0 = (1+r)/(3*r-1)
    sc = Scalars({"h":h0+e})
    keys = ("W30","H30","W31","J")
    t = jets(physical_tables(2,sc,keys),sc,2)
    get = lambda k,m: t[k].get(m,sc.Z)
    n1 = sc.from_expr(16*c/(3*r-1)-8*d)
    wn,hn = (get(k,(1,0,0,0)) for k in keys[:2])
    wa,ha = (get(k,(0,0,1,0)) for k in keys[:2])
    det = wn*ha-wa*hn
    es,qs = {},{}
    for k in keys:
        assert not (get(k,(1,0,0,0))*n1+get(k,(0,1,0,0))).n
        es[k] = get(k,(1,0,0,1))*n1+get(k,(0,1,0,1))
        qs[k] = get(k,(2,0,0,0))*n1**2+get(k,(1,1,0,0))*n1+get(k,(0,2,0,0))
    def corrected(col,k):
        dn = wa*col["H30"]-ha*col["W30"]
        da = hn*col["W30"]-wn*col["H30"]
        return det*col[k]+get(k,(1,0,0,0))*dn+get(k,(0,0,1,0))*da
    qpoly = 7*r*r+4*r+1
    field_witness("P6/P7 normal determinant",det,qpoly)
    field_witness("P6/P7 determinant times transverse slope of J/z",corrected(es,"J"),qpoly)
    field_witness("P6/P7 determinant times transverse slope of W31/z",corrected(es,"W31"),qpoly,zero=True)
    field_witness("P6/P7 determinant times W31 quadratic",corrected(qs,"W31"),qpoly)


if __name__ == "__main__":
    funcs = {"open":open_strata,"p12":points12,"p5":origin,"p67":points67}
    for name in sys.argv[1:] or funcs:
        funcs[name]()
    print("complete",flush=True)
