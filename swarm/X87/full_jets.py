"""Even local coefficient equations in P/nu=l+x and T/nu=z+h at r=-1."""
import argparse
import json
from hashlib import sha256
from flint import fmpq, fmpq_mpoly

from boozer import PROFILES,STRENGTH
from pole_paths import SCRATCH
from pole_series import PoleSeries
from scaled import FilteredRing,ScaledGeometry,coeff


class FullPole(PoleSeries):
    def __init__(self,depth,settings=None,extra=()):
        self.depth=depth
        self.mult=1
        jets=[f"{v}{j}" for j in range(1,depth+1) for v in ("X","P","T")]
        self.r=r=FilteredRing(list(extra)+["h","ni","nu","J","d"]+jets)
        g=r.g
        self.J=J=g["J"]
        r.nu,r.ni=g["nu"],g["ni"]
        r.k=r.ki=r.one
        r.sigma,r.tau=r.zero,g["I2"]-r.nu
        self.rules=[r.nu*r.ni-1,J**2+1]
        r.truncate_at("h",depth,self.rules)
        self.val=dict(g)
        self.base=dict(g)
        self.odd={s for group in STRENGTH.values() for s in group[1::2]}
        for name,value in (settings or {}).items():
            self.base[name]=r.ctx.constant(fmpq(value))
            if name=="nu":
                self.base["ni"]=r.ctx.constant(1/fmpq(value))
        self.val.update(self.base)
        self.constraints={}
        self.pivots=[]

    def presentation(self):
        r=self.r;v=self.val
        # D=2*j2/nu. This change has a constant determinant in the ring nu!=0.
        pp=r.red(v["nu"]**2*(v["P1"]+v["d"]*v["X1"]-v["I2"]**2)+2*v["nu"]*v["I2"])
        v["pp"]=pp
        v["b20"]=r.red((v["d"]-pp+v["b11"]+1)/2)
        v["b02"]=r.red(v["b20"]-v["b11"]-fmpq(1,2))
        v["c30"]=r.red(v["c12"]+v["c21"]-v["c03"]+fmpq(1,6))
        v["j2"]=r.red(v["nu"]*v["d"]/2)
        # The five transformations are also checked by plugging into every raw h^0..h^2 row.

    def state(self,n,profile_images=False):
        r=self.r;g=r.g;h=g["h"];J=self.J
        # base specializes a parameter before constructing rows if its value is scalar.
        v=self.base
        x=J*(1+sum((v[f"X{j}"]*h**j for j in range(1,n+1)),r.zero))
        p=J*sum((v[f"P{j}"]*h**j for j in range(1,n+1)),r.zero)
        z=-h+sum((v[f"T{j}"]*h**j for j in range(1,n+1)),r.zero)
        l=r.red(p-x)
        r.derivatives["h"]=r.red(-2*r.nu*l*h)
        constants=self.val if profile_images else self.base
        profiles={s:r.red(constants[s]*(J if s in self.odd else 1)) for s in PROFILES}
        r.tau=profiles["I2"]-r.nu
        geo=ScaledGeometry(r,l,constants["I2"]+r.nu*z,profiles,tilt=x)
        ric=r.red(r.ni*r.D(x)-1-x*x-h*h-2*h*z)
        return geo,ric

    def raw_rows(self,order):
        r=self.r
        geo,ric=self.state(self.depth)
        out={}
        def add(nm,p):
            for j in range(self.depth+1):
                v=coeff(r,p,j)
                if v:
                    if v.degrees()[r.idx["J"]]>0:
                        assert all(mon[r.idx["J"]]==1 for mon in v.monoms()),(nm,j)
                        v=r.red(-self.J*v)
                    if self.val["nu"]!=r.nu:
                        env=dict(r.g,nu=self.val["nu"],ni=self.val["ni"])
                        v=r.red(v.compose(*[env[s] for s in r.names]))
                    if v:out[nm,j]=v
        add("Ric",ric)
        for m in range(2,order+1):
            for nm,p in geo.level(m).items():
                add(nm,p)
                print("raw",nm,[(j,len(v)) for (s,j),v in out.items() if s==nm],flush=True)
        return out

    def solve_at(self,raw,j,extra_profiles=True):
        r=self.r
        def take(nm,n,cols):
            p=raw.get((nm,n),r.zero)
            lab=f"{nm}_h{n}"
            self.impose(lab,p,cols)
            if lab in self.constraints:
                return self.constraints[lab]
            return r.zero
        if j>=3:
            take("Ric",j-1,[f"X{j-1}"])
        take("Q2",j,[f"P{j-1}"] if j>=3 else [])
        take("C32",j,[f"T{j-2}"] if j>=3 else [])
        take("Q3",j,["I4"] if extra_profiles and j==3 else [])
        for nm,col in [("C42","e40"),("C43","e31"),("Q4","e22")]:
            take(nm,j,[col] if extra_profiles and j==3 else [])
        for nm in ("C52","C53","C54","Q5"):
            take(nm,j,[])
        print("reduced",j,self.pivots,"constraints",[(s,len(v)) for s,v in self.constraints.items() if s.endswith(f"_h{j}")],flush=True)

    def save(self,raw,tag):
        r=self.r
        data={"names":r.names,"depth":self.depth,"raw":{f"{nm}_h{j}":str(p) for (nm,j),p in raw.items()},
              "solved":{s:str(p) for s,p in self.val.items() if p!=r.g[s]},"pivots":self.pivots,
              "constraints":{s:str(p) for s,p in self.constraints.items()}}
        path=SCRATCH/(tag+".json")
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(data,sort_keys=True,separators=(",",":")))
        print("sha256",sha256(path.read_bytes()).hexdigest(),path.name,path.stat().st_size,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("depth",type=int)
    a.add_argument("--order",type=int,default=5)
    a.add_argument("--reduce",type=int,default=3)
    a.add_argument("--set",action="append",default=[])
    a.add_argument("--tag",default="full_jets")
    o=a.parse_args()
    calc=FullPole(o.depth,dict(pair.split("=") for pair in o.set))
    calc.presentation()
    rows=calc.raw_rows(o.order)
    for j in range(min(o.depth,o.reduce)+1):
        calc.solve_at(rows,j)
    calc.save(rows,o.tag)
