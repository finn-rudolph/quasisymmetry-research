"""Covectors of the A and T derivatives of the raw short identity on every affine rate."""
from affine_graph import Free
from axial_free import expr
import sympy as s
import sys


def main(engine):
    ch=Free(engine,2)
    r=ch.r
    U,V,L,R,H,c,d=s.symbols("U V L r h c d")
    to={U:(1+R)/16,V:(1+H)/16,L:1}
    zero=dict.fromkeys(r.small,0)
    def col(p,*inds):
        for k in inds:p=p.derivative(k)
        return s.factor(s.sympify(expr(ch,p.subs(zero))).subs(to))
    W,B=[ch.row(k) for k in ("W30","W31")]
    q=3*ch.E(ch.row("H30"))+B
    M=s.Matrix([[col(W,k),col(B,k)] for k in ("n","z")])
    for var in ("A","T"):
        print("affine constant",var,col(q,var))
        vals=s.Matrix([col(q,var,k) for k in ("n","z")])
        coeffs=[s.factor(x) for x in M.inv()*vals]
        print(var,"covector denominators",[p.as_numer_denom()[1] for p in coeffs],flush=True)
        print(var,"at equal", [s.factor(p.subs({R:1,H:1})) for p in coeffs],flush=True)
        print(var,"normal excess after W30 at equal",s.factor((vals[1]-M[1,0]*vals[0]/M[0,0]).subs({R:1,H:1})),flush=True)
    va=s.Matrix([col(q,"A",k) for k in ("n","z")])
    ca,cb=(s.factor(x) for x in M.inv()*va)
    print("A-only remaining linear term of divided row",
          s.factor(col(q,"A","A")/2-ca*col(W,"A")-cb*col(B,"A")))
    print("complete")


if __name__=="__main__":main(sys.argv[1])
