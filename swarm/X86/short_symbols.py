"""Uniform lower-tie equations in z^2/T, (16U-2)z/A and 1."""
from affine_graph import Free,Q
from axial_free import expr
from functools import lru_cache
import sympy as s
import sys


def main(engine):
    ch=Free(engine,3)
    y=ch.r
    w,b,H,H41,H42=[ch.row(k) for k in ("W30","W31","H30","H41","H42")]
    fs={"W":w,"B0":b,"J":3*ch.E(H)+b,"I":ch.E(w)-2*H41,"B":ch.E(b)-4*H42}
    for k in ("I","B","J"):fs["D"+k]=ch.E(fs[k])
    U,V,L,R,K,c,d=s.symbols("U V L r h c d")
    to={U:(1+R)/16,V:(1+K)/16,L:1}
    eq={R:1,K:1}
    zero=dict.fromkeys(y.small,0)
    @lru_cache(None)
    def cf(k,inds="",here=False):
        p=fs[k]
        for h in inds:p=p.derivative(h)
        p=p.subs(zero)
        if here:p=p.subs({"U":Q(1,8),"V":Q(1,8),"L":1})
        return s.factor(s.sympify(expr(ch,p)).subs(to))
    M=s.Matrix([[cf("W",i),cf("B0",i)] for i in "nz"])
    nz=-M[1,0]/M[0,0]
    n0=s.factor(nz.subs(eq));nA=-cf("W","A",True)/cf("W","n",True)
    def directional(k,pre):
        return (cf(k,pre+"nn",True)*n0**2+2*cf(k,pre+"nz",True)*n0+cf(k,pre+"zz",True))/2
    mat=[]
    for k in ("J","I","B","DJ","DI","DB"):
        assert not y.red(fs[k].subs({"T":0,"A":0})),k
        assert not cf(k,"A") and not cf(k,"T"),k
        a,b=[s.factor(v) for v in M.inv()*s.Matrix([cf(k,"A"+i) for i in "nz"])]
        assert all(v.as_numer_denom()[1].subs(eq)!=0 for v in (a,b)),k
        p=s.factor(cf(k,"AA")/2-a*cf("W","A")-b*cf("B0","A"))
        if p:
            print(k,"additional A",p,flush=True);continue
        a,b=[v.subs(eq) for v in (a,b)]
        zz=s.factor(directional(k,"A")-a*directional("W","")-b*directional("B0",""))
        Lz=s.factor(cf(k,"Tn")*nz+cf(k,"Tz"))
        if s.factor(Lz.subs(eq)):
            print(k,"lower Bz coefficient",s.factor(Lz.subs(eq)),flush=True);continue
        vz=s.factor((Lz.diff(R)-Lz.diff(K)).subs(eq))
        T=s.factor(cf(k,"AT",True)+cf(k,"Tn",True)*nA-a*cf("W","T",True)-b*cf("B0","T",True))
        # Only J differentiates the radial source once. On the tied graph
        # 3(D_e S)/(AT) -> 3 S/T = -1/2. Its next derivative is o(AT).
        rhs=-s.Rational(1,2) if k=="J" else 0
        print(k,"z^2/T",zz,"v z/A",vz,"constant",T,"rhs",rhs,flush=True)
        mat.append([zz,vz,T-rhs])
    M=s.Matrix(mat)
    print("rank",M.rank(),"normal rank",M[:,:2].rank(),flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
