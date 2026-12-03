"""Rational certificates for the variable center on a regular zero-sum divisor."""
from flint import fmpq as Q
from regular_faces import polys
from regular_transverse import Normal


def parabolic():
    names,C,g,par,rows,_=polys("parabolic")
    x,b,o=g["x"],g["b"],g["omG"]
    def sub(f,vals):
        return f.compose(*(C.constant(vals[n]) if isinstance(vals.get(n),int) else vals.get(n,g[n]) for n in names))
    def coef(f,j):
        return C.from_dict({(0,*e[1:]):c for e,c in f.terms() if e[0]==j})
    H=rows["H30"]
    assert coef(H,3)==-Q(8,3)*(g["lFG"]+2*o)
    assert coef(H,2)==-4*(g["lFF"]+4)
    assert coef(H,0)==-Q(4,3)*g["hFFF"]
    vals=dict(lFG=-2*o,lFF=-4,hFFF=0)
    W=sub(rows["W30"]-Q(35,4)*rows["L4_W11"],vals)
    assert W==4*b*(x**3*(3*g["lGG"]*o+g["mGGG"]+o**3)+x*x*(13*g["lGG"]+3*g["mFGG"]+o**2)
                  +3*x*(g["mFFG"]-6*o)+g["mFFF"]-8)
    vals.update(mGGG=-3*g["lGG"]*o-o**3,mFGG=-(13*g["lGG"]+o**2)/3,mFFG=6*o,mFFF=8)
    assert sub(rows["H40"],vals)==Q(2,3)*(x**4*(g["lGG"]+o**2)-g["hFFFF"])
    vals.update(lGG=-o**2,mGGG=2*o**3,mFGG=4*o**2,hFFFF=0)
    assert sub(rows["L4_W11"],vals)==2*x*(g["P1"]+2*b*o)-2*g["P2"]
    print("Parabolic leading H3,W3,H4 and trace determine the stated profiles and D²Y=x(P+2 beta omega_G).")


def first():
    for par in (False,True):
        n=Normal(par)
        x,y,P,b,h,o=n.ring.gens()[:6]
        H3,H4,C,W,T=map(n.row,("H30","H40","C3","W30","L4_W11"))
        f=H3-Q(38,3)*C
        q=H4-Q(93,2)*C-Q(13,2)*f
        assert q==-Q(8,3)*x**2*y**2
        mix=W-Q(35,4)*T
        s=n.v["s0"]
        if par:
            assert mix==8*x*y*(x*y**2-y*P-y*b*o+s)
        else:
            assert mix==8*x*y*(x*y**2-y*P+s)+2*b*h
        print("parabolic" if par else "nonzero h_F", "first transverse H4-H3-C3 =",q,"; mixed-trace =",mix)

if __name__=="__main__":
    parabolic()
    first()
