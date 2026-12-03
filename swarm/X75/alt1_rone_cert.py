"""Layered exact face obstruction at min(ord x,ord ell)=1 in u=1/k."""
import sympy as s
from alt1_rone import face


NAMES=("C3","L4_W11","W30","W31",*[f"H{n}{j}" for n in (3,4) for j in range(n+1)])


def main():
    X,L,o,g,l=s.symbols("X L omF omG lFG")
    base=[face(n)[1] for n in ("C3","H30","H40")]
    H=s.groebner(base,X,L,o,domain=s.QQ)
    print("base degrees",[(p.degree(X),p.degree(L),p.degree(o)) for p in H.polys],flush=True)
    f,h=[face(n)[1] for n in ("L4_W11","W30")]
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
    for n in NAMES:
        degree,row,_=face(n,stage=2)
        if not (row.free_symbols-{X,L,o}): 
            rem=H.reduce(row)[1]
            if rem:
                q=s.groebner([*base,rem],X,L,o)
                print("new row",n,degree,row,"unit",q.polys[0].as_expr()==1,flush=True)
                if q.polys[0].as_expr()==1:
                    print("ALL r=1 ENDS CONTRADICT THE LEADING ROWS",flush=True)
                    return
        else:
            print(n,degree,row,flush=True)


if __name__=="__main__":main()
