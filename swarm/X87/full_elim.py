"""Eliminate lower jets, then upper constants, on specified slope charts."""
import argparse
import json
from hashlib import sha256
from flint import fmpq_mpoly

from pole_paths import SCRATCH
from full_jets import FullPole


class LocalPole(FullPole):
    def __init__(self,depth,settings=None,invert_x=False,invert_discriminant=False):
        super().__init__(depth,settings,("ix","idisc"))
        r=self.r;g=r.g
        self.invert_x=invert_x
        self.invert_disc=invert_discriminant
        if invert_x and invert_discriminant:
            self.rules.append(g["ix"]*g["idisc"]-g["ix"]-g["X1"]*g["idisc"])
        if invert_x:
            self.rules.append(g["ix"]*g["X1"]-1)
        if invert_discriminant:
            self.rules.append(g["idisc"]*g["X1"]**2-g["idisc"]+1)
        r.truncate_at("h",depth,self.rules)
        self.presentation()

    def invert_unit(self,p):
        v=super().invert_unit(p)
        if v is not None:return v
        r=self.r;g=r.g
        if any(p.degrees()[r.idx[s]]>0 for s in r.names if s not in ("X1","ix","idisc","nu","ni","J")):
            return None
        x=g["X1"];u=g["ix"];v=g["idisc"]
        allowed=[(g["nu"],g["ni"]),(g["ni"],g["nu"]),(g["J"],-g["J"])]
        if self.invert_x:
            allowed.extend([(x,u),(u,x)])
        if self.invert_disc:
            allowed.extend([(1-x,(1+x)*v),(1+x,(1-x)*v),(v,1-x*x)])
        inv=r.one
        den=p
        for f,fi in allowed:
            while den:
                q,rem=divmod(den,f)
                if rem:break
                den=q
                inv=r.red(inv*fi)
        if not den.is_constant() or den==0:return None
        inv=r.red(inv/den.leading_coefficient())
        assert r.red(inv*p)==r.one,(p,inv)
        return inv

    def fetch(self,path,n):
        data=json.loads((SCRATCH/(path+".json")).read_text())
        r=self.r
        assert all(s[:1] in ("X","P","T") and s[1:].isdigit() and int(s[1:])>n
                   for s in set(data["names"])-set(r.names))
        sub=[self.base[s] for s in r.names]
        out={}
        for label,expr in data["raw"].items():
            nm,j=label.split("_h");j=int(j)
            if j<=n:
                val=fmpq_mpoly(expr,r.ctx)
                if any(self.base[s]!=r.g[s] for s in r.names):
                    val=r.red(val.compose(*sub))
                out[nm,j]=val
        return out

    def compact(self):
        self.constraints={s:p for s,v in self.constraints.items() if (p:=self.image(v))}

    def drain(self,allowed,lower):
        r=self.r
        while True:
            self.compact()
            group=[(s,v) for s,v in self.constraints.items() if (s[0] in ("C","Q") and s[1]=="5")!=lower]
            success=False
            for label,p in sorted(group,key=lambda item:len(item[1])):
                if any(self.pivot(p,s,label) for s in allowed):
                    success=True
                    break
            if not success:
                break

    def complete(self,source,n,upper=True,keep=None):
        r=self.r
        raw=self.fetch(source,n)
        for j in range(n+1):
            self.solve_at(raw,j)
            if j>=4:
                self.drain(["c12","c03","e13","e04","pp2"],True)
                if upper:self.drain(["g50","g41","g32","g14","g05","j4","I6"],False)
            self.compact()
            print("after",j,"pivots",self.pivots,"remainder",[(s,len(p)) for s,p in self.constraints.items()],
                  flush=True)
            if keep:
                self.store(keep+str(j))
        return raw

    def store(self,name):
        r=self.r
        res={"names":r.names,"depth":self.depth,"solved":{s:str(p) for s,p in self.val.items() if p!=r.g[s]},
             "pivots":self.pivots,"remaining":{s:str(p) for s,p in self.constraints.items()}}
        p=SCRATCH/(name+".json")
        p.write_text(json.dumps(res,sort_keys=True,separators=(",",":")))
        print("sha",sha256(p.read_bytes()).hexdigest(),p.name,p.stat().st_size,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("depth",type=int)
    a.add_argument("--source",default="full7")
    a.add_argument("--tag",default="el")
    a.add_argument("--ix",action="store_true")
    a.add_argument("--disc",action="store_true")
    a.add_argument("--set",action="append",default=[])
    a.add_argument("--no-upper",action="store_true")
    o=a.parse_args()
    cfg=dict(p.split("=") for p in o.set)
    cfg["g23"]="0"
    calc=LocalPole(o.depth,cfg,o.ix,o.disc)
    calc.complete(o.source,o.depth,not o.no_upper,o.tag)
