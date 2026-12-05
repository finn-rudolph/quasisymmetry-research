"""Low normal coefficients for an order bound uniform over 0<m<1/2 at equal rates."""
from affine_graph import Free, Q
from axial_free import expr
from functools import lru_cache
import sympy as s
import sys


def main(engine):
    ch=Free(engine,3)
    ring=ch.r
    W,B,H=(ch.row(k) for k in ("W30","W31","H30"))
    J=3*ch.E(H)+B
    fs={"W":W,"B":B,"H":H,"J":J}
    R,K,U,V,L,c,d=s.symbols("r h U V L c d")
    zer=dict.fromkeys(ring.small,0)
    vals={U:(1+R)/16,V:(1+K)/16,L:1}
    eq={R:1,K:1}
    @lru_cache(None)
    def get(key,der="",equal=False):
        v=fs[key]
        for i in der:v=v.derivative(i)
        v=v.subs(zer)
        if equal:v=v.subs({"L":1,"U":Q(1,8),"V":Q(1,8)})
        return s.factor(s.sympify(expr(ch,v)).subs(vals))
    M=s.Matrix([[get("W",x),get("B",x)] for x in ("n","z")])
    def co(key,pre):
        return tuple(s.factor(x) for x in M.inv()*s.Matrix([get(key,pre+y) for y in "nz"]))
    rat=co("H","")
    short=co("J","A")
    for key,pre,coeff in (("H","",rat),("J","A",short)):
        assert not get(key,pre)
        print(key,pre,"static covector denominators",[v.as_numer_denom()[1] for v in coeff])
        assert all(v.as_numer_denom()[1].subs(eq)!=0 for v in coeff)
        first=s.factor(get(key,pre+"A")/(2 if pre else 1)-sum(u*get(k,"A") for u,k in zip(coeff,("W","B"))))
        assert first==0
    n_z=-get("W","z",True)/get("W","n",True)
    def quad(key,pre):
        return (get(key,pre+"nn",True)*n_z**2+2*get(key,pre+"nz",True)*n_z+get(key,pre+"zz",True))/2
    def projected(key,pre,coeff):
        return s.factor(quad(key,pre)-sum(u.subs(eq)*quad(k,"") for u,k in zip(coeff,("W","B"))))
    hzz=projected("H","",rat)
    jzz=projected("J","A",short)
    ht=s.factor(get("H","T",True)-sum(x.subs(eq)*get(k,"T",True) for x,k in zip(rat,("W","B"))))
    assert not get("J","T")
    jt=s.factor(get("J","Tz",True)+get("J","Tn",True)*n_z)
    print("after W30: H quadratic z coefficient",hzz,"H time coefficient",ht)
    print("after W30: J_A quadratic z coefficient",jzz,"J_T linear z coefficient",jt)
    assert (hzz,ht,jzz,jt)==(0,-s.Rational(1,6),-64,0)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
