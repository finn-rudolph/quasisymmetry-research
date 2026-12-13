"""Exact Laurent lifts in z=1/(Y k) with Y² rational.
Write x=X/z, L=V/z, T=U/z, D=-V d/dz. Supports resonances.
"""
from flint import fmpq_mpoly_ctx,fmpq
from collections import defaultdict
from functools import lru_cache
from top_inf import load
from zero_norm import coeff,sy,J
YS=[-fmpq(1,9),fmpq(5,583),-fmpq(3711,57904),-fmpq(1,4)]
class Infinity:
    def __init__(self,case=0,maxrows=3,source=None):
        if source is None:r,F=load(maxrows)
        else:r,F=source
        self.case=case
        self.h=H=YS[case]
        self.fast=case==3
        self.div=case==2
        self.rows={}
        self.names=names=["S","nu","ni","X","V","U","d","t","A","P","Z","R","H","W","Y","J"]+r.names[r.idx['b20']:]
        self.ctx=c=fmpq_mpoly_ctx.get(names)
        self.g=g=dict(zip(names,c.gens()))
        self.idx={s:i for i,s in enumerate(names)}
        self.zero=c.constant(0)
        self.one=c.constant(1)
        n,ni,S=g["nu"],g["ni"],g["S"]
        self.rules=[n*ni-1]
        self.ratio=fmpq(29,16)/H-4
        if self.div:self.rules.insert(0,S**2-self.ratio)
        self.D=g['d'] if self.fast else (8+20*(fmpq(29,16) if self.div else 4*H))*self.one
        self.const=dict(pp=2-4*g['b20']+2*g['b02']-self.D)
        if not self.fast:
            self.const['c03']=g['c21']+(12*g['b02']-12*g['b20']-self.D+2)*g['b11']/4
        self.jnames=['x']+[f"{s}{i}" for s in "PT" for i in range(9)]
        self.jw=[1]+[i+1 for s in "PT" for i in range(9)]
        self.sub={j:self.idx[q] for j,q in enumerate(r.names) if q in self.idx}
        self.wt=dict(Q=4,C=5,M=5 if self.fast else 4,C42=8,C43=7,Q4=10,N=7,A=8,B=10)
        for name,f in F.items():
            if name not in self.wt:continue
            tab=defaultdict(dict)
            for mon,val in f.to_dict().items():
                w=int(mon[r.idx['k']]-mon[r.idx['ki']])
                assert not w%2
                acc=self.wt[name]-w
                key=[]
                exp=[0]*len(names)
                for i,power in enumerate(mon):
                    j=r.names[i]
                    if not power or j in ('k','ki'):continue
                    if j in self.jnames:
                        ix=self.jnames.index(j)
                        key.extend([ix]*int(power))
                        acc-=self.jw[ix]*int(power)
                    else:exp[self.sub[i]]=int(power)
                u=tab[(tuple(key),acc)]
                m=tuple(exp)
                u[m]=u.get(m,0)+val*H**(-w//2)
            blocks={}
            for (key,acc),v in tab.items():
                f=self.map(c.from_dict(v),**self.const)
                if f:
                    assert acc>=0,(name,acc,f)
                    blocks[key,acc]=f
            self.rows[name]=blocks
        self.X=[self.zero if self.fast else self.one]
        self.V=[self.one]
        self.U=[S if self.div else self.zero]
    def red(self,p):
        if not p:return self.zero
        for h in self.rules:p=divmod(p,h)[1]
        return p
    def map(self,f,**sub):
        if not f:return self.zero
        return self.red(f.compose(*[sub.get(j,self.g[j]) for j in self.names]))
    def plug(self,sets,sub):
        return {j:self.map(p,**sub) for j,p in sets.items()}
    def su(self,x):return self.red(sum(x,self.zero))
    def jets(self,N):
        P,T,V,X=[self.red(x+y) for x,y in zip(self.X,self.V)],self.U,self.V,self.X
        env=[X]
        def mul(x,y,j):return self.su(x[i]*y[j-i] for i in range(j+1))
        for f in (P,T):
            for i in range(9):
                env.append(f)
                if i<8:f=[self.su(V[j-t]*f[t]*(i+1-t) for t in range(j+1)) for j in range(N+1)]
        @lru_cache(maxsize=None)
        def prod(key,j):
            if not key:return self.one if not j else self.zero
            return self.su(prod(key[:-1],j-i)*env[key[-1]][i] for i in range(j+1) if env[key[-1]][i])
        def val(h,k):
            return self.su(f*prod(key,k-d) for (key,d),f in h.items() if k>=d)
        return prod,val
    def evaluate(self,N,chosen=None):
        prod,val=self.jets(N)
        X,V,U=self.X,self.V,self.U
        h,n=self.h,self.g["nu"]
        res=self.su(V[N-i]*X[i]*(1-i)-X[i]*X[N-i] for i in range(N+1))
        res-=n*n*((N==2)-h*h*(N==6))
        if N>=3:res-=2*n*h*U[N-3]
        out={"Ric":res}
        for k,f in self.rows.items():
            if chosen is None or k in chosen:out[k]=val(f,N)
        return out
    def extend(self):
        X,V,U=(self.g[j] for j in ("X","V","U"))
        self.X.append(X)
        self.V.append(V)
        self.U.append(U)
    def replace(self,sub):
        for a in (self.X,self.V,self.U):
            for i,z in enumerate(a):a[i]=self.map(z,**sub)
        for name,h in self.rows.items():
            self.rows[name]={j:self.map(f,**sub) for j,f in h.items()}
    def show(self,z):
        if not z:return "0"
        if len(z)>72:return str(len(z))+" terms"
        return str(coeff(self,z,dict(ni=1/sy.Symbol("nu"))))
    def pivot(self,f,j):
        x=self.g[j]
        v=f.derivative(self.idx[j])
        h=f-x*v
        assert h.derivative(self.idx[j])==0
        z=self.inv(v)
        return self.red(-h*z)
    def inv(self,v):
        assert v
        n,ni,S=self.g["nu"],self.g["ni"],self.g["S"]
        vv=self.map(v,nu=ni,ni=n,S=-S)
        z,d=divmod(vv,self.red(vv*v))
        assert not d and self.red(z*v)==self.one,(v,d)
        return z
    def norm(self):
        y=self.evaluate(0)
        print("constant",[(j,len(f)) for j,f in y.items()],flush=True)
        if not self.fast:
            p=self.pivot(y["M"],"c30")
            print("c30",self.show(p),flush=True)
            self.replace(dict(c30=p))
            y=self.plug(y,dict(c30=p))
        assert not any(y.values()),[(j,self.show(f)) for j,f in y.items() if f]
    def step(self,N,verbose=1):
        self.extend()
        y=self.evaluate(N)
        for key,j in [("Ric","V" if not self.fast else "X"),("Q","X" if not self.fast else "V"),("C","U")]:
            if not y[key].derivative(self.idx[j]):continue
            v=self.pivot(y[key],j)
            if verbose:print("lift",N,j,len(v),self.show(v) if len(v)<24 else "...",flush=True)
            sub={j:v}
            y=self.plug(y,sub)
            for a in (self.X,self.V,self.U):a[-1]=self.map(a[-1],**sub)
        return y
def scan(case=0,order=2,maxrows=2):
    r=Infinity(case,maxrows)
    r.norm()
    for i in range(1,order+1):
        y=r.step(i)
        for k,z in y.items():
            if z:print(i,k,len(z),r.show(z),flush=True)
        print("end order",i,flush=True)
if __name__=='__main__':
    import sys
    scan(*map(int,sys.argv[1:]))
