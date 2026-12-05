"""Absolute Euler coefficients at a fast-speed pole with bounded tilt and torsion."""
import argparse,hashlib,json
from boozer import Geometry,Sources
from euler_pullback import prepare,pullback
from euler_rows import SCRATCH,euler_ring
from pole_series import PoleSeries
from scaled import FilteredRing,coeff
from spin_faces import converted_rows


class FastPole(PoleSeries):
    def __init__(self,depth):
        self.depth=depth
        jets=[f"{s}{j}" for s in ("X","L","Z") for j in range(depth+1)]
        self.r=r=FilteredRing(["t","ni","nu","J","K"]+jets)
        g=r.g
        self.J,self.t=g["J"],g["t"]
        r.nu,r.ni=g["nu"],g["ni"]
        r.k=r.ki=r.one
        r.sigma,r.tau=r.zero,g["I2"]-r.nu
        self.rules=[r.nu*r.ni-1,self.J**2+1]
        self.cut(depth)
        self.val=dict(g)
        self.val["L0"]=self.J*r.ni/2
        self.pivots=[]
        self.constraints={}

    def axes(self):
        return tuple(sum((self.val[f"{s}{i}"]*self.t**i for i in range(self.depth+1)),self.r.zero)
                     for s in ("X","L","Z"))

    def compute(self,order,output):
        r=self.r;d=self.depth;t=self.t
        axes=self.axes()
        src,jets,converted=converted_rows()
        geo=Geometry(src,Sources(src))
        rows=geo.level(2)
        rows.update(geo.level(3))
        # The ordinary and divided rows may use any finite jet depth sufficient for their derivation.
        if order>=4:
            more,js=euler_ring("spin",order)
            gen=Geometry(more,Sources(more))
            for m in range(2,order+1):
                raw=gen.level(m)
                if m>=4:
                    rows.update({nm:(more,p) for nm,p in raw.items()})
        pulled={}
        for nm,v in {**rows,**converted}.items():
            rr,p=v if isinstance(v,tuple) else (src,v)
            blk=prepare(rr,p,r)
            print(nm,"weight",blk[0],"pulling",flush=True)
            poly=pullback(r,blk,axes,d)
            pulled[nm]=(blk[0],{j:q for j in range(d+1) if (q:=coeff(r,poly,j,"t"))})
        X,L,Z=axes
        ric=r.red(-L*t*X.derivative(r.idx["t"])-t*(1+X**2+t**4+2*t**2*Z))
        for j in range(1,d+1):
            self.impose(f"Ric{j}",coeff(r,ric,j,"t"),[f"X{j}"])
            self.impose(f"Q2_{j}",pulled["Q2"][1].get(j,r.zero),[f"L{j}"])
            self.impose(f"realC_{j}",pulled["C32r"][1].get(j,r.zero),[f"Z{j}"])
        self.constraints={s:p for s,v in self.constraints.items() if (p:=self.image(v))}
        kept={}
        for nm,(w,vs) in pulled.items():
            kept[nm]={j:q for j,p in vs.items() if (q:=self.image(p))}
            print(nm,"residual orders",[(j,len(p)) for j,p in kept[nm].items()],flush=True)
        if d>=2:
            g=r.g
            x,l,K=g["X0"],g["L1"],g["K"]
            relation=(8-4*x*x)*K-12*g["b11"]*x+12*g["b20"]-4*l*l-18*l*x+6*g["pp"]-12*x*x-1
            kvalue=g["b02"]-2*g["b20"]-g["pp"]/2
            sub=[kvalue if s=="K" else g[s] for s in r.names]
            assert r.red(relation.compose(*sub)+6*r.ni**2*kept["Q2"][2])==0
            print("Fast t^2 pressure relation:",relation,flush=True)
        data={"depth":d,"names":r.names,"pivots":self.pivots,"solved":{s:str(p) for s,p in self.val.items() if p!=r.g[s]},
              "weights":{s:w for s,(w,vs) in pulled.items()},
              "constraints":{s:str(p) for s,p in self.constraints.items()},
              "rows":{s:{str(j):str(p) for j,p in vs.items()} for s,vs in kept.items()}}
        path=SCRATCH/(output+".json")
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(data,sort_keys=True,separators=(",",":")))
        print("sha256",hashlib.sha256(path.read_bytes()).hexdigest(),path.name)
        print("FAST_JET_TABLE_BUILT")
        return kept


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("depth",type=int)
    p.add_argument("--order",type=int,default=4)
    opts=p.parse_args()
    FastPole(opts.depth).compute(opts.order,f"fast_{opts.depth}_{opts.order}")
