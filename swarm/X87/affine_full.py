"""Exact even affine axes at a full-speed bounded pole; raw rows on the whole orbit."""
import argparse
import json
from hashlib import sha256

from flint import fmpq

from boozer import AxisRing,PROFILES,STRENGTH
from euler_rows import SCRATCH
from pole_series import PoleSeries
from scaled import ScaledGeometry,coeff


class AffinePole(PoleSeries):
    def __init__(self,a,b,nu=None):
        self.r=r=AxisRing(["ni","nu","J","h","a","b"])
        g=r.g
        self.J=g["J"]
        r.nu,r.ni=g["nu"],g["ni"]
        r.k=r.ki=r.one
        r.sigma,r.tau=r.zero,g["I2"]-r.nu
        r.rules=[r.nu*r.ni-1,self.J**2+1]
        self.val=dict(g)
        if nu is not None:
            self.val["nu"],self.val["ni"]=r.ctx.constant(nu),r.ctx.constant(1/nu)
        self.a=g["a"] if a=="a" else r.ctx.constant(fmpq(a))
        self.b=g["b"] if b=="b" else (self.a if b=="a" else r.ctx.constant(fmpq(b)))
        self.pivots=[]
        self.constraints={}
        self.solved_rows={}
        self.odd={s for group in STRENGTH.values() for s in group[1::2]}
        self.val["c21"]=self.val["g23"]=r.zero  # flux-angle null vectors
        h=g["h"]
        self.x=r.red(self.J*(1+self.a*h))
        self.l=r.red(-self.J*(1+self.b*h))
        self.z=r.red((self.a**2-2*self.a*self.b-1)*h/2)
        r.derivatives["h"]=r.red(-2*r.nu*self.l*h)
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
            for i in sorted({mon[r.idx["h"]] for mon in p.monoms()}):
                v=self.image(coeff(r,p,i))
                if v:
                    if v.degrees()[r.idx["J"]]>0:
                        assert all(mon[r.idx["J"]]==1 for mon in v.monoms()),(nm,i)
                        v=r.red(-self.J*v)
                    out[f"{nm}h{i}"]=v
        return out

    def echelon(self,eqs,names):
        while True:
            eqs={s:v for s,p in eqs.items() if (v:=self.image(p))}
            eqs=dict(sorted(eqs.items(),key=lambda sv:len(sv[1])))
            found=False
            for lab,q in eqs.items():
                if any(self.pivot(q,s,lab) for s in names):
                    found=True
                    break
            if not found:
                return eqs

    def run(self,order,output=None,upper_cap=None):
        scale={2:["b02","pp","b20","b11"],3:["c30","j2","I4","c12","c03"],
               4:["e40","e31","e22","e04","e13","pp2"],
               5:["g50","g41","g32","g14","g05","j4","I6"]}
        names=[]
        residual={}
        for m in range(2,order+1):
            q=self.equations(m)
            if m==5 and upper_cap is not None:
                q={key:p for key,p in q.items() if int(key.split("h")[1].split("X")[0])<=upper_cap}
            names=scale[m]+names
            residual=self.echelon({**residual,**q},names)
            print("level",m+1,"equations",len(q),"unsolved",[(s,len(p)) for s,p in residual.items()],
                  "pivots",self.pivots,flush=True)
            for lab,p in residual.items():
                if len(p)<=12:
                    print(lab,p,flush=True)
        data={"names":self.r.names,"solved":{s:str(p) for s,p in self.val.items() if p!=self.r.g[s]},
              "pivots":self.pivots,"remaining":{s:str(p) for s,p in residual.items()}}
        if output:
            path=SCRATCH/(output+".json")
            path.parent.mkdir(exist_ok=True)
            path.write_text(json.dumps(data,sort_keys=True,separators=(",",":")))
            print("sha256",sha256(path.read_bytes()).hexdigest(),path.name,flush=True)
        return residual


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--order",type=int,default=5)
    p.add_argument("--nu")
    p.add_argument("--tag",default="affine_full")
    args=p.parse_args()
    AffinePole(args.a,args.b,fmpq(args.nu) if args.nu else None).run(args.order,args.tag)
