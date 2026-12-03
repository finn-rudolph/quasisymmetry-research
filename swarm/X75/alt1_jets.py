"""Frobenius jets of bounded-spin alternative 1 in u=1/k, X=1."""
import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

from alt1_faces import PARAMS, raw
from jet_ideal import compress_beta,trim_polys
from qslib import singular
from triangular import eliminate


class Jets:
    fast=False
    def __init__(self,n,R,symmetric=False):
        self.n=n
        names=["b","xa"]+[f"v{i}" for i in range(1,n+1)]
        names += [f"z{i}" for i in range(n+1)]+sorted(PARAMS)
        self.ring=C=fmpq_mpoly_ctx.get(tuple(names))
        self.vars=g=dict(zip(names,C.gens()))
        zero,one=C.constant(0),C.constant(1)
        b=g["b"]
        v=[C.constant(R)]+[g[f"v{i}"] for i in range(1,n+1)]
        z=[b*g[f"z{i}"] for i in range(n+1)]
        if R==2:z[0]=zero
        x=[one]
        self.conditions=[]
        for j in range(1,n+1):
            h=b*z[j-1]+sum((v[l]*(j-l)*x[j-l]-x[l]*x[j-l] for l in range(1,j)),zero)
            if R*j==2:
                if h:self.conditions.append(("kin",h))
                x.append(g["xa"])
            else:x.append(h*fmpq(1,2-R*j))
        self.env=env={"x":x}
        for name in PARAMS:
            env[name]=[g[name]]
        env["hF"]=[one]
        if symmetric:
            env["omG"]=env["lFG"]=[zero]
        # Frenet expression: Q=(2x-l+z+bu)/4, Qb=(2x-l-z-bu)/4.
        for base,sign in (("Q",1),("Qb",-1)):
            q=[(2*x[j]-v[j]+sign*(z[j]+(b if j==1 else zero)))*fmpq(1,4) for j in range(n+1)]
            spin=[sign*((b if j==1 else zero)-z[j]) for j in range(n+1)]
            for j in range(7):
                env[f"{base}{j}"]=q
                der=self.mul(v,[-i*a for i,a in enumerate(q)])
                twist=self.mul(spin,q)
                q=[a+c for a,c in zip(der,twist)]

    def mul(self,p,q):
        return [sum((p[j]*q[i-j] for j in range(max(0,i-len(q)+1),min(i+1,len(p)))),self.ring.constant(0))
                for i in range(min(self.n+1,len(p)+len(q)-1))]

    def row(self,name):
        poly=raw(name)
        def degree(k):
            return k[0] + (sum((1+int(v.lstrip("Qb")))*p for v,p in k[3] if v.startswith("Q")) if self.fast else 0)
        mx=max(map(degree,poly))
        out=[self.ring.constant(0) for _ in range(self.n+1)]
        @lru_cache(None)
        def prod(factors):
            if not factors:return [self.ring.constant(1)]
            return self.mul(prod(factors[:-1]),self.env[factors[-1]])
        grouped=defaultdict(lambda:self.ring.constant(0))
        for key,co in poly.items():
            kp,xp,bp,mon=key
            delta=mx-degree(key)
            assert self.fast or delta%2==0
            shift=delta*self.den if self.fast else delta//2
            if shift>self.n:continue
            factor=self.ring.constant(fmpq(co.numerator,co.denominator))*self.vars["b"]**bp
            rest=["x"]*xp
            for var,power in mon:
                if var=="I":
                    if power//2%2:factor=-factor
                elif var in PARAMS:factor*=self.env[var][0]**power
                else:rest.extend([var]*power)
            grouped[shift,tuple(sorted(rest))]+=factor
        for (shift,rest),coef in grouped.items():
            if coef:
                for j,c in enumerate(prod(rest)[:self.n+1-shift]):
                    out[j+shift]+=coef*c
        return out


class FastJets(Jets):
    fast=True

    def __init__(self,n,R,symmetric=False,den=1,residue=None):
        self.n=n
        self.den=den
        names=["b","xa"]+[f"v{i}" for i in range(1,n+1)]
        names += [f"z{i}" for i in range(n+1)]+sorted(PARAMS)
        self.ring=C=fmpq_mpoly_ctx.get(tuple(names))
        self.vars=g=dict(zip(names,C.gens()))
        zero,one=C.constant(0),C.constant(1)
        b=g["b"]
        # Compose frame reflection with t -> -t; rescale its odd jets by beta.
        odd=lambda j:b if j%2 and den==1 and residue is None else one
        allowed=lambda j:any((j-3*i)%den==0 for i in range(j//3+1))
        v=[C.constant(R)]+[(odd(i)*g[f"v{i}"] if allowed(i) else zero) for i in range(1,n+1)]
        z=[(odd(i)*g[f"z{i}"] if allowed(i) else zero) for i in range(n+1)]
        if R!=2:z[0]=2*one
        if residue is not None:z[0]=C.constant(residue)
        x=[one]
        self.conditions=[]
        for j in range(1,n+1):
            h=(b*z[j-den] if j>=den else zero)+sum((v[l]*fmpq(j-l,2*den)*x[j-l]-x[l]*x[j-l] for l in range(1,j)),zero)
            d=2-R*fmpq(j,2*den)
            if not d:
                if h:self.conditions.append(("kin",h))
                x.append(odd(j)*g["xa"])
            else:x.append(h/d)
        self.env=env={"x":x,**{name:[g[name]] for name in PARAMS}}
        env["hF"]=[one]
        if symmetric:env["omG"]=env["lFG"]=[zero]
        for base,sign in (("Q",1),("Qb",-1)):
            q=[(sign*(z[i]+(b if i==3*den else zero))+(2*x[i-den]-v[i-den] if i>=den else zero))*fmpq(1,4) for i in range(n+1)]
            spin=[sign*((b if i==3*den else zero)-z[i]) for i in range(n+1)]
            for j in range(7):
                env[f"{base}{j}"]=q
                der=self.mul(v,[fmpq(den*(1+j)-i,2*den)*c for i,c in enumerate(q)])
                twist=self.mul(spin,q)
                q=[c+(der[i-den] if i>=den else zero) for i,c in enumerate(twist)]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("R",choices=("1","2","4/3"))
    p.add_argument("order",type=int)
    p.add_argument("--symmetric",action="store_true")
    p.add_argument("--fast",action="store_true")
    p.add_argument("--den",type=int,choices=(1,2,5),default=1)
    p.add_argument("--Z",type=int,choices=(1,2))
    p.add_argument("--char",type=int,default=0)
    p.add_argument("--time",type=int,default=40)
    p.add_argument("--save",type=Path)
    p.add_argument("--rows",nargs="+",default=("C3","L4_W11","W30","W31","H30","H31","H40","H41"))
    a=p.parse_args()
    R=fmpq(a.R) if a.fast else int(a.R)
    e=FastJets(a.order,R,a.symmetric,a.den,a.Z) if a.fast else Jets(a.order,R,a.symmetric)
    eqs=e.conditions.copy()
    for name in a.rows:
        for j,pol in enumerate(e.row(name)):
            if pol:eqs.append((name+f"_{j}",pol))
    compressed=[]
    for name,f in eqs:
        if a.den!=1 or a.Z is not None:
            compressed.append((name,f))
            continue
        parity=next(iter(f.terms()))[0][0]%2
        # Each polarized equation is even or odd under reflection; beta is a unit.
        compressed.append((name,compress_beta(f,parity,0)))
    print("input",len(compressed),"rows",flush=True)
    eq=eliminate(e,compressed)
    variables,eq=trim_polys(e,eq)
    polys=[f for _,f in eq]
    if "b" in variables:
        variables.append("ib")
        polys.append("b*ib-1")
    if a.fast and R==2 and "z0" in variables:
        variables.append("iz")
        polys.append("z0*iz-1")
    print("variables",variables,"sizes",[len(q) for q in polys],flush=True)
    if not variables:
        print("constant residuals",eq)
        return
    script=singular.ring(a.char,variables)+"\nideal I="+",\n".join(polys)+";\n"
    if a.save:a.save.write_text(script)
    if a.time:
        script+="ideal G=std(I);\n"+singular.emit("size","size(G)")+"\n"+singular.emit("unit","reduce(1,G)==0")
        run=singular.run(script,timeout=a.time)
        print(run.summary(),flush=True)
        if not run.ok:
            print(run.error_lines,flush=True)
            raise SystemExit(3)
        print("basis size",run.value("size"),"unit",run.value("unit"),flush=True)


if __name__=="__main__":
    main()
