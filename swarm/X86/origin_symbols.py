"""Quadratic forms with every linear term removed at nearby unrestricted rates."""
from affine_graph import Scalars,tables,sym
from functools import lru_cache
import sympy as s
import sys


def main(engine):
    r,h,c,d,z,A,Z,o,eta=s.symbols("r h c d z A Z o eta")
    sc=Scalars({"kap":0,"rho":0})
    keys=("W30","J","W31","H30","H41","H42","DW30","DW31","DH41","DH42",
          "I","B","DJ","DI","DB","DDJ","DDI","DDB","H31","H32")
    t=tables(engine,1,sc,keys)
    here={r:0,h:0}
    def at(p):return s.factor(p.subs(here))
    chi=Scalars({"kap":0,"rho":0,"r":0,"h":0})
    t0=tables(engine,2,chi,keys)
    eta_old=s.symbols("lFF")+s.symbols("hF")*(s.symbols("lGG")+s.symbols("omG")**2)
    def compact(p):
        p=s.factor(p)
        v=s.factor(p.subs(s.symbols("lFF"),eta-eta_old+s.symbols("lFF")))
        assert s.factor(v.subs(eta,eta_old)-p)==0
        return v
    @lru_cache(None)
    def get(k,idx):return sym(t[k].get(idx,sc.Z))
    n1,zz,a1=(1,0,0),(0,1,0),(0,0,1)
    def linear(k,idx):
        return s.factor(get(k,idx)-get(k,n1)*get("H30",idx)/get("H30",n1))
    nz=-at(get("H30",zz)/get("H30",n1));na=-at(get("H30",a1)/get("H30",n1))
    assert nz==0
    z1=-(h*r**2-16*h*r+7*h-3*r**2-8*r+19)/(32*(3*h*r-h-r-1))
    @lru_cache(None)
    def lz(k):return linear(k,zz)
    @lru_cache(None)
    def grad(k):
        p=lz(k);assert not at(p)
        return s.Matrix([at(p.diff(r)),at(p.diff(h))])
    @lru_cache(None)
    def qb(k):
        return sum((sym(v)*na**i*Z**j for (i,j,a),v in t0[k].items() if i+j+a==2),s.S.Zero)
    @lru_cache(None)
    def q(k):
        return s.factor(qb(k)-at(get(k,n1)/get("H30",n1))*qb("H30"))
    M=grad("W30").row_join(grad("J"))
    print("cotangent determinant",s.factor(M.det()),flush=True)
    inv=M.inv()
    for k in keys:
        if s.factor(linear(k,a1)+z1*lz(k)):
            print(k,"not zero on the common first displacement",flush=True)
            continue
        a,b=(s.factor(v) for v in inv*grad(k))
        val=compact(q(k)-a*q("W30")-b*q("J"))
        print(k,"quadratic",val,flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1])
