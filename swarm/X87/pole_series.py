"""Unramified local coefficient equations for the two bounded-spin bounded-speed poles.

The integer-power and parity reductions used here are proved in bounded.md.
Keep every undetermined scalar. Only Laurent monomials in nu and J are units.
"""
import argparse
import json

from flint import fmpq

from boozer import PROFILES
from euler_rows import SCRATCH
from scaled import FilteredRing,ScaledGeometry,coeff


class PoleSeries:
    def __init__(self,mult,depth):
        self.mult=mult
        self.depth=depth
        jets=[f"{s}{i}" for s in ("x","l","z") for i in range(1,depth+1)]
        self.r=r=FilteredRing(["t","ni","nu","J","z0"]+jets)
        g=r.g
        self.t,self.J=g["t"],g["J"]
        r.nu,r.ni=g["nu"],g["ni"]
        r.k=r.ki=r.one
        r.sigma,r.tau=r.zero,g["I2"]-r.nu
        self.rules=[r.nu*r.ni-1,self.J**2+1]
        self.cut(depth+2)
        self.val=dict(g)
        self.val["b02"]=g["b20"]+g["J"]*g["b11"]+fmpq(1,2)-fmpq(1,mult)
        self.val["x1"]=self.val["l1"]=self.val["z1"]=r.zero
        if mult==2:
            for j in range(1,depth+1,2):
                for s in ("x","l","z"):
                    self.val[f"{s}{j}"]=r.zero
        self.constraints={}
        self.pivots=[]

    def cut(self,degree):
        self.r.truncate_at("t",degree,self.rules)

    def image(self,p):
        r=self.r
        return r.red(p.compose(*[self.val[s] for s in r.names]))

    def invert_unit(self,p):
        if len(p)!=1:
            return None
        r=self.r
        (m,c),=p.to_dict().items()
        if any(d for s,d in zip(r.names,m) if s not in ("J","ni","nu")):
            return None
        return r.red((-self.J)**m[r.idx["J"]]*r.nu**m[r.idx["ni"]]*r.ni**m[r.idx["nu"]]/c)

    def pivot(self,p,name,label):
        r=self.r
        p=self.image(p)
        g=r.g[name]
        if self.val[name]!=g or p.degrees()[r.idx[name]]!=1:
            return False
        a=p.derivative(r.idx[name])
        inv=self.invert_unit(a)
        if inv is None:
            return False
        v=r.red(-(p-g*a)*inv)
        assert v.degrees()[r.idx[name]]<=0
        sub=[v if s==name else r.g[s] for s in r.names]
        self.val={s:r.red(w.compose(*sub)) if w.degrees()[r.idx[name]]>0 else w for s,w in self.val.items()}
        self.pivots.append((label,name))
        return True

    def state(self,n,bare=False):
        r,t=self.r,self.t
        vals={s:(r.g[s] if bare and len(p)>1 else p) for s,p in self.val.items()}
        x,l,z=self.J,-self.J/self.mult,vals["z0"]
        for j in range(1,n+1):
            x+=vals[f"x{j}"]*t**j
            l+=vals[f"l{j}"]*t**j
            z+=vals[f"z{j}"]*t**j
        r.derivatives["t"]=r.red(-r.nu*l*t)
        geo=ScaledGeometry(r,l,vals["I2"]+r.nu*z,{s:vals[s] for s in PROFILES},h=t*t,tilt=x)
        ric=r.red(-t*l*x.derivative(r.idx["t"])-(1+x*x+t**4+2*t*t*z))
        return geo,ric

    def impose(self,label,p,pivots):
        p=self.image(p)
        if p:
            if not any(self.pivot(p,name,label) for name in pivots):
                self.constraints[label]=p

    def lower(self):
        r=self.r
        for n in range(2,self.depth+1):
            if self.mult==2 and n%2:
                continue
            self.cut(n+2)
            geo,ric=self.state(n,bare=True)
            q=geo.level(2)["Q2"]
            row=geo.level(3)
            self.impose(f"Ric{n}",coeff(r,ric,n,"t"),[f"x{n}",f"z{n-2}"])
            self.impose(f"Q2_{n}",coeff(r,q,n+2,"t"),[f"l{n}"])
            c=coeff(r,row["C32"],n+2,"t")
            q3=coeff(r,row["Q3"],n+2,"t")
            self.impose(f"C32_{n}",c,["c30"] if n==2 else [f"z{n-2}"])
            self.impose(f"Q3_{n}",q3,["j2"] if n==2 else [])
            print("jet",n,"last pivots",self.pivots[-4:],"pending",len(self.constraints),flush=True)
        self.constraints={s:p for s,v in self.constraints.items() if (p:=self.image(v))}

    def raw(self,maxm):
        r=self.r
        self.cut(self.depth+2)
        geo,ric=self.state(self.depth,bare=True)
        out={}
        for m in range(2,maxm+1):
            for nm,p in geo.level(m).items():
                vals={j:c for j in range(self.depth+3) if (c:=self.image(coeff(r,p,j,"t")))}
                out[nm]=vals
                print(nm,"retained",[(j,len(c)) for j,c in vals.items()],flush=True)
        return out

    def save(self,tag,rows):
        data={"names":self.r.names,"depth":self.depth,"mult":self.mult,
              "pivots":self.pivots,"solved":{s:str(p) for s,p in self.val.items() if p!=self.r.g[s]},
              "constraints":{s:str(p) for s,p in self.constraints.items()},
              "rows":{s:{str(j):str(p) for j,p in ps.items()} for s,ps in rows.items()}}
        path=SCRATCH/(tag+".json")
        path.write_text(json.dumps(data,sort_keys=True,separators=(",",":")))
        print("saved",path.name,path.stat().st_size,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("mult",type=int,choices=(1,2))
    parser.add_argument("depth",type=int)
    parser.add_argument("--order",type=int,default=5)
    parser.add_argument("--tag")
    o=parser.parse_args()
    calc=PoleSeries(o.mult,o.depth)
    calc.lower()
    rows=calc.raw(o.order)
    calc.save(o.tag or f"bounded_{o.mult}_{o.depth}",rows)
