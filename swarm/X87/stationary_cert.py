"""Exclude every stationary-slope full-speed pole, via a cubic and exact units."""
import sympy as sp
from flint import fmpq,fmpq_mpoly_ctx

from affine_full import AffinePole
from axis_unit import verify
from scaled import coeff
from stationary_full import Slope


def motions(a):
    """Rebuild the cubic. On the non-affine branch, its jets would force an affine parameter."""
    sl=Slope(a); r=sl.r;g=r.g
    ps=sl.rows(3)
    c0=lambda p:coeff(r,coeff(r,p,0,"h"),0,"p")
    assert sl.pivot(c0(ps["C32"]),"c30","C32") and sl.pivot(c0(ps["Q3"]),"j2","Q3")
    C=r.red(sl.image(ps["C32"])*a*r.ni**3)
    h,p,m,n=(g[s] for s in ("h","p","m","n"))
    affine=coeff(r,coeff(r,C,0,"h"),1,"p")*p+coeff(r,coeff(r,C,1,"h"),0,"p")*h
    rest=-2*p**2-2*p**3-3*m*h*p-2*n*h*p**2+m*(a-n/2)*h**2+(2-n**2/2)*h**2*p
    assert C==affine+rest
    rr=fmpq_mpoly_ctx.get(["m","n","K"]);m,n,K=rr.gens();zero=rr.constant(0)
    c=[zero,-m]
    for j in range(2,6):
        c.append(((n-2*a*(j-1))*c[j-1]+2*sum(((j-i)*c[i]*c[j-i] for i in range(1,j)),zero))/(2*j-3))
    p2=[sum((c[i]*c[j-i] for i in range(j+1)),zero) for j in range(6)]
    p3=[sum((p2[i]*c[j-i] for i in range(j+1)),zero) for j in range(6)]
    q=[K*c[j]+(K*m if j==1 else zero)-2*p2[j]-2*p3[j]-
       (3*m*c[j-1]+2*n*p2[j-1] if j else 0)+
       ((m*(a-n/2) if j==2 else 0)+(2-n*n/2)*c[j-2] if j>=2 else 0) for j in range(6)]
    assert q[2]==c[2]*(K+fmpq(1,2))
    M,N,S=sp.symbols("m n sat")
    polys=[]
    for j in range(3,6):
        v=q[j].compose(m,n,rr.constant(fmpq(-1,2)))
        polys.append(sp.sympify(str(v).replace("^","**")))
    guard=M*(2*M+2*a-N)
    # Characteristic-zero reduction, including both factors of the non-affine guard.
    assert list(sp.groebner(polys+[S*guard-1],S,M,N,order="grevlex"))==[1]
    print("sign",a,"C32 cubic and h^2..h^5 force m*(2*m+2*a-n)=0",flush=True)


class NonzeroLine(AffinePole):
    def __init__(self,a):
        sl=Slope(a);sl.flow()
        self.__dict__.update(sl.__dict__)
        r=self.r;g=r.g;J=self.J;h=g["h"];m=g["m"]
        assert self.pivot(g["n"]-2*a-2*m,"n","line")
        self.l=r.red(-J*(1+(a+m)*h))
        self.z=r.red((-a*m-1)*h)
        r.derivatives["h"]=r.red(-2*r.nu*self.l*h)


def check():
    for a in (-1,1):
        motions(a)
        for label,curve in [("zero",AffinePole(str(a),str(a))),("line",NonzeroLine(a))]:
            eqs=curve.run(5,upper_cap=7)
            tag=f"slope {a}, {label}"
            ok=verify(curve.r,eqs,tag+" through k^-4")
            if not ok:
                curve=AffinePole(str(a),str(a)) if label=="zero" else NonzeroLine(a)
                eqs=curve.run(5)
                assert verify(curve.r,eqs,tag+" full Laurent rows")
    print("ALL_FULL_SPEED_STATIONARY_SLOPES_EXCLUDED")


if __name__=="__main__":
    check()
