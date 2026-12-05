"""Full zero-quadrupole class over C, including the exceptional lower parameters."""
import argparse
from flint import fmpq
from affine_full import AffinePole
from boozer import AxisRing,STRENGTH,PROFILES
from scaled import ScaledGeometry,coeff


class G0Curve(AffinePole):
    def __init__(self,amplitude,zero_current=False):
        self.r=r=AxisRing(["X","ni","nu","J","h","A"])
        g=r.g
        self.J=J=g["J"]
        h,X=g["h"],g["X"]
        A=g["A"] if amplitude=="A" else r.ctx.constant(fmpq(amplitude))
        r.nu,r.ni=g["nu"],g["ni"]
        r.k=r.ki=r.one
        r.sigma,r.tau=r.zero,g["I2"]-r.nu
        r.rules=[X**2+2*A*h-h**2-1,r.nu*r.ni-1,J**2+1]
        r.derivatives.update(h=2*J*r.nu*X*h,X=-2*J*r.nu*h*(A-h))
        self.val=dict(g)
        self.val["c21"]=self.val["g23"]=r.zero
        if zero_current:self.val["I2"]=r.zero
        self.pivots=[]
        self.constraints={}
        self.odd={s for group in STRENGTH.values() for s in group[1::2]}
        self.x=J*X;self.l=-self.x;self.z=-h
        assert r.red(r.ni*r.D(self.x)-1-self.x**2-h**2-2*h*self.z)==0

    def equations(self,m):
        r=self.r;g=r.g
        profiles={s:(self.J if s in self.odd else 1)*self.val[s] for s in PROFILES}
        r.tau=profiles["I2"]-r.nu
        geo=ScaledGeometry(r,self.l,self.val["I2"]+r.nu*self.z,profiles,tilt=self.x)
        for j in range(2,m+1):
            rows=geo.level(j)
        out={}
        for nm,p in rows.items():
            for i,j in sorted({(mon[r.idx["h"]],mon[r.idx["X"]]) for mon in p.monoms()}):
                assert j in (0,1)
                v=self.image(coeff(r,coeff(r,p,i),j,"X"))
                if v:
                    if v.degrees()[r.idx["J"]]>0:
                        assert all(mon[r.idx["J"]]==1 for mon in v.monoms())
                        v=r.red(-self.J*v)
                    out[f"{nm}h{i}X{j}"]=v
        return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("amplitude")
    p.add_argument("--zero-current",action="store_true")
    p.add_argument("--order",type=int,default=5)
    p.add_argument("--tag",default="complex_g0")
    o=p.parse_args()
    G0Curve(o.amplitude,o.zero_current).run(o.order,o.tag)
