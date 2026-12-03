"""Directional series on subdominant-center faces."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx
from irregular_jets import NAMES,exact_rows,deriv,x as jx,s as js
import argparse

VARS=("X","s","y","z","b",*NAMES[NAMES.index("y10")+1:])
C=fmpq_mpoly_ctx.get(VARS); V=dict(zip(VARS,C.gens()))
X,s,y,z,b=[V[k] for k in VARS[:5]]
zero=C.constant(0);one=C.constant(1)
def add(f,k,c):
    if c:f[k]=f.get(k,zero)+c

class Ray:
    def __init__(self,e,p,m,four,cap):
        self.e,self.p,self.m,self.cap=e,p,m,cap
        self.four=four
    def E(self,f,A,B,wt):
        out={};ee,p,m,cap=self.e,self.p,self.m,self.cap
        for k,v in f.items():
            j=k-wt*p
            if k<=cap:add(out,k,z*v.derivative(2))
            if k+p-m<=cap:add(out,k+p-m,-fmpq(2*j,ee)*X*v-(1+fmpq(2*m,ee))*X**2*v.derivative(0))
            if k+p<=cap:add(out,k+p,fmpq(2*j,ee)*s*v+fmpq(2*m,ee)*s*X*v.derivative(0))
            if k+p+m<=cap:add(out,k+p+m,V["hF"]*v.derivative(0))
            if k+p+m+ee<=cap:add(out,k+p+m+ee,2*b*y*v.derivative(0))
            if k+p+m+2*ee<=cap:add(out,k+p+m+2*ee,-b*b*v.derivative(0))
            for i,a in A.items():
                if k+i<=cap:add(out,k+i,a*v.derivative(1))
            for i,a in B.items():
                if k+i<=cap:add(out,k+i,a*v.derivative(3))
        return {k:v for k,v in out.items() if v}
    def raw(self,row,off):
        e,p,m=self.e,self.p,self.m
        groups=defaultdict(lambda:zero)
        for exp,co in row.terms():
            k=int(exp[0])*e-int(exp[1])*m+off*p
            v=C.constant(co)*X**int(exp[1]);fac=[]
            for name,d in zip(NAMES[2:],exp[2:]):
                if not d:continue
                d=int(d)
                if name[0] in ("s","y") and name[1:].isdigit():fac.extend([name]*d); k-=p*int(name[1:])*d
                else:v*=(4 if name=="omF" and self.four else V[name])**d
            if k<=self.cap:groups[k,tuple(fac)]+=v
        groups={key:v for key,v in groups.items() if v}
        assert all(k>=0 for k,fac in groups),(off,min(k for k,f in groups))
        return groups
    def eval(self,fs,A,B):
        output_cap=self.cap
        first=min((k for f in fs for k,fac in f),default=0)
        jet_cap=output_cap-first
        self.cap=jet_cap
        env={}
        for key,f in (("s",A),("y",{0:z})):
            for i in range(1,7):
                env[key+str(i)]=f
                f=self.E(f,A,B,i)
        self.cap=output_cap
        @lru_cache(None)
        def prod(fac):
            if not fac:return {0:one}
            out={}
            for i,a in env[fac[0]].items():
                for j,bb in prod(fac[1:]).items():
                    if i+j<=jet_cap:add(out,i+j,a*bb)
            return {k:v for k,v in out.items() if v}
        result=[]
        for gen in fs:
            out={}
            for (j,f),co in gen.items():
                for i,a in prod(f).items():
                    if i+j<=self.cap:add(out,i+j,a*co)
            result.append({k:v for k,v in out.items() if v})
        return result
    def solve(self,c,w):
        A,B={},{}
        for step in range(self.cap+2):
            c1,w1=self.eval([c,w],A,B)
            if not c1 and not w1:return A,B
            n=min([*c1,*w1])
            if n in c1:add(A,n,c1[n])
            if n in w1:add(B,n,w1[n]/2)
        raise RuntimeError("coefficient diagonal failed to converge")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("e",type=int,nargs="?");ap.add_argument("p",type=int,nargs="?");ap.add_argument("m",type=int,nargs="?")
    ap.add_argument("--four",action="store_true")
    ap.add_argument("--cap",type=int)
    ap.add_argument("--all",type=int,nargs=2,metavar=("ELOW","EHIGH"))
    args=ap.parse_args()
    field,(c,w,sm,di)=exact_rows()
    pol=di-deriv(c,field)+(2*js+2*jx)*c
    mix=sm-fmpq(35,4)*w
    if args.all:
        from math import gcd
        nc=0
        for e in range(args.all[0],args.all[1]+1):
            ne=0
            for p in range(2,e):
                for m in range(1,p):
                    if gcd(gcd(e,p),m)>1:continue
                    for four in ([True] if 2*m>p else [False,True]):
                        hh=V["hF"]*V["omG"]
                        if four:
                            expected=[(-2*m,-(8*s+6*hh)*X**2),
                                      (e-m-2*p,-4*X*z**2),
                                      (e-4*m,-(720*s+480*hh)*X**4),
                                      (2*e-3*m-2*p,-302*X**3*z**2)]
                        else:
                            expected=[(-3*m,4*(4-V["omF"])*X**3),(e-m-2*p,-4*X*z**2)]
                        least=min(k for k,_ in expected)
                        target=sum((v for k,v in expected if k==least),zero)
                        cap=3*p+least
                        ray=Ray(e,p,m,four,cap)
                        pp=ray.raw(pol,3)
                        # Any jet correction beyond cap-min support cannot contribute.
                        ray.cap=cap-min(k for k,fac in pp)
                        c0,w0=ray.raw(c,1),ray.raw(w,2)
                        A,B=ray.solve(c0,w0)
                        ray.cap=cap
                        got,=ray.eval([pp],A,B)
                        if got!={cap:target}:
                            print("unexpected",e,p,m,four,cap,got,"expected",target,flush=True)
                            raise SystemExit(3)
                        nc+=1;ne+=1
            print("e",e,"directions / profile tests",ne,flush=True)
        print("exact first coefficients",nc,"EXIT 0")
        return
    tests=[(args.e,args.p,args.m)] if args.e else [(20,p,m) for m,p in ((1,3),(1,7),(1,10),(1,12),(1,15),(1,18),(4,5),(4,8),(4,12),(4,15),(4,18),(8,9),(8,12),(8,16),(8,18),(10,15),(10,19))]
    for e,p,m in tests:
        ray=Ray(e,p,m,args.four or 2*m>p,args.cap if args.cap is not None else 3*p-2*m)
        c0,w0,p0,m0=[ray.raw(f,off) for f,off in ((c,1),(w,2),(pol,3),(mix,3))]
        A,B=ray.solve(c0,w0)
        for key,terms in zip(("P","M"),ray.eval([p0,m0],A,B)):
            print(e,p,m,"four",ray.four,key,[(i,str(terms[i])[:250]) for i in sorted(terms)[:2]],flush=True)
    print("EXIT 0")
if __name__=="__main__":main()
