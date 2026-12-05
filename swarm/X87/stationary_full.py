"""Polynomial lower flow and algebraic rows when one slope is constant at a full pole."""
import argparse
from flint import fmpq
from boozer import AxisRing,STRENGTH,PROFILES
from pole_series import PoleSeries
from scaled import ScaledGeometry
from euler_rows import SCRATCH
import json
from hashlib import sha256


class Slope(PoleSeries):
    def __init__(self,sign):
        self.sign=a=sign
        self.r=r=AxisRing(["ni","nu","J","h","p","p1","p2","p3","m","n"])
        g=r.g;h,p,J,nu=(g[s] for s in ("h","p","J","nu"))
        self.J=J
        r.k=r.ki=r.one
        r.nu,r.ni=nu,g["ni"]
        r.sigma,r.tau=r.zero,g["I2"]-nu
        r.rules=[nu*r.ni-1,J**2+1]
        self.x=J*(1+a*h)
        self.ell=J*(p-1-a*h)
        self.z=a*p-h
        r.derivatives.update(h=2*J*nu*(1+a*h-p)*h,p=J*nu*g["p1"],p1=J*nu*g["p2"],p2=J*nu*g["p3"])
        r.last_jets.append("p3")
        assert r.red(r.ni*r.D(self.x)-1-self.x**2-h*h-2*h*self.z)==0
        self.odd={s for group in STRENGTH.values() for s in group[1::2]}
        self.val=dict(g)
        self.val["b02"]=g["b20"]-g["b11"]-fmpq(1,2)
        self.val["c21"]=self.val["g23"]=r.zero
        self.pivots=[];self.constraints={}

    def geometry(self):
        r=self.r
        profiles={s:(self.J if s in self.odd else 1)*self.val[s] for s in PROFILES}
        r.tau=profiles["I2"]-r.nu
        return ScaledGeometry(r,self.ell,profiles["I2"]+r.nu*self.z,profiles,tilt=self.x)

    def flow(self):
        r=self.r;g=r.g;h,p,m,n=(g[s] for s in ("h","p","m","n"))
        q=self.geometry().level(2)["Q2"]
        lead=q.derivative(r.idx["p1"])
        print("lead",lead,flush=True)
        assert q.degrees()[r.idx["p2"]]<=0 and q.degrees()[r.idx["p1"]]==1
        assert lead==-fmpq(2,3)*r.nu**2*h
        rhs,rem=divmod(r.red(fmpq(3,2)*r.ni**2*(q-g["p1"]*lead)),h)
        assert rem==0
        rhs=r.red(rhs)
        print("original flow",rhs,flush=True)
        diff,rem=divmod(rhs-3*p,h)
        assert rem==0 and diff.degrees()[r.idx["h"]]<=0 and diff.degrees()[r.idx["p"]]<=1
        n0=diff.derivative(r.idx["p"]);m0=r.red(diff-p*n0)
        assert any(self.pivot(m-m0,x,"m") for x in ("pp","b20","b11"))
        assert any(self.pivot(n-n0,x,"n") for x in ("b20","b11","pp"))
        rhs=self.image(rhs)
        assert rhs==3*p+h*(m+n*p)
        r.derivatives["p"]=r.red(self.J*r.nu*rhs)
        print("param m,n",self.pivots,flush=True)

    def rows(self,order):
        self.flow()
        r=self.r;g=r.g
        geo=self.geometry()
        assert geo.level(2)["Q2"]==r.zero
        ans={}
        for m in range(3,order+1):
            for nm,row in geo.level(m).items():
                v=row
                if v.degrees()[r.idx["J"]]>0:
                    assert all(mon[r.idx["J"]]==1 for mon in v.monoms())
                    v=r.red(-self.J*v)
                hmin=min(mon[r.idx["h"]] for mon in v.monoms())
                v,rem=divmod(v,g["h"]**hmin)
                assert rem==0
                ans[nm]=v
                print(nm,"factor h^",hmin,"degrees h,p",int(v.degrees()[r.idx["h"]]),int(v.degrees()[r.idx["p"]]),"terms",len(v),flush=True)
        return ans

    def save(self,rows,name):
        data={"rows":{s:str(p) for s,p in rows.items()},"names":self.r.names,
              "solved":{s:str(p) for s,p in self.val.items() if p!=self.r.g[s]}}
        p=SCRATCH/(name+".json");p.write_text(json.dumps(data,sort_keys=True,separators=(",",":")))
        print("sha256",sha256(p.read_bytes()).hexdigest(),p.name,p.stat().st_size,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("sign",type=int,choices=[-1,1])
    a.add_argument("--order",type=int,default=3)
    a.add_argument("--tag",default="slope")
    o=a.parse_args()
    sl=Slope(o.sign)
    sl.save(sl.rows(o.order),o.tag)
