"""Layered exact face obstruction at min(ord x,ord ell)=1 in u=1/k."""
import sympy as s
from alt1_rone import face
from alt2_certificate import certify_unit
from qslib import singular


def main():
    X,L,o,g,l=s.symbols("X L omF omG lFG")
    base=[face(n)[1] for n in ("C3","H30","H40")]
    H=s.groebner(base,X,L,o,domain=s.QQ)
    print("base degrees",[(p.degree(X),p.degree(L),p.degree(o)) for p in H.polys],flush=True)
    f,h=[face(n)[1] for n in ("L4_W11","W30")]
    assert s.expand(f-g*f.diff(g)-l*f.diff(l))==0
    assert s.expand(h-g*h.diff(g)-l*h.diff(l))==0
    det=f.diff(g)*h.diff(l)-f.diff(l)*h.diff(g)
    unit=s.groebner([*base,det],X,L,o)
    print("test odd-profile determinant",unit,flush=True)
    assert unit.polys[0].as_expr()==1
    q=s.groebner([*base,X*(X**2-1)],X,L,o)
    assert q.polys[0].as_expr()==1
    w=face("L4_W11",stage=1)[1]
    m=face("W31",stage=1)[1]
    assert w==4*s.Symbol("lGG")*(X-1)*(X+1)
    assert s.expand(m.subs(s.Symbol("lGG"),0)+8*X*s.Symbol("mFGG"))==0
    print("X and X²−1 nonzero; W11 and W31 force lGG=mFGG=0",flush=True)
    degree,row=face("L4_W11",stage=2)
    assert degree==4 and row.free_symbols<={X,L,o}
    q=s.groebner([*base,H.reduce(row)[1]],X,L,o)
    assert q.polys[0].as_expr()==1
    print("new row L4_W11",degree,row,"unit True",flush=True)
    variables=["X","L","omF"]
    for name,extra in (("odd-profile determinant",det),("X(X²−1)",X*(X**2-1)),("trace",row)):
        certify_unit("r=1 "+name,variables,[singular.poly(f,variables) for f in [*base,extra]])
    print("ALL r=1 ENDS CONTRADICT THE LEADING ROWS",flush=True)


if __name__=="__main__":main()
