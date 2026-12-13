"""Integer lift at x,P bounded and T divergent. z=t/(n k), g=t².
x=Jn X, p=Jn V, T=g U/(n z), D=-Jn(V-X) z d/dz .
"""
from infty_series import *
from indicial import fac
from sympy import Rational as rat
class Spin(Infinity):
    def __init__(self,case=0,maxrows=3,source=None,depth=5):
        if source is None:r,F=load(maxrows)
        else:r,F=source
        self.case=case
        self.fast=False
        self.rows={}
        self.names=names=["S","nu","ni","g","gi","X","V","U","d","W","H","P","Z","A","L","Y","R","D","E"]+r.names[r.idx['b20']:]
        self.ctx=c=fmpq_mpoly_ctx.get(names)
        self.g=g=dict(zip(names,c.gens()))
        self.idx={s:i for i,s in enumerate(names)}
        self.zero=c.constant(0)
        self.one=c.constant(1)
        n,ni,S,g0,gi=(g[j] for j in ('nu','ni','S','g','gi'))
        self.rules=[S**2+1,n*ni-1,g0*gi-1]
        self.rho=rho=[-fmpq(1),-fmpq(2,3),-fmpq(7,16)][case]
        if case:
            v=[0,-fmpq(1),fmpq(1,32)][case]
            g0=self.one*v
            gi=self.one/v
        self.gs,self.gi=g0,gi
        b02=g['b20']+fmpq(1,2)+rho+(1+4*rho)*g0
        self.const=dict(pp=2-4*g['b20']+2*b02-g['d'],b11=self.zero,b02=b02,c03=g["c21"],I2=g["W"]*ni,j2=g["H"]*n)
        self.jnames=['x']+[f"{s}{i}" for s in "PT" for i in range(9)]
        self.jw=[0]+[0]*9+[1]*9
        self.sub={j:self.idx[q] for j,q in enumerate(r.names) if q in self.idx}
        self.wt=dict(Q=2,C=3,M=2,C42=6,C43=4,Q4=6,N=4,A=6,B=6)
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
                if acc>depth:continue
                u=tab[(tuple(key),acc,w)]
                m=tuple(exp)
                u[m]=u.get(m,0)+val
            blocks={}
            for (key,acc,w),v in tab.items():
                scale=(g0*ni**2)**(w//2) if w>=0 else (gi*n**2)**(-w//2)
                f=self.map(c.from_dict(v)*scale,**self.const)
                if f:
                    assert acc>=0,(name,acc,f)
                    blocks[key,acc]=blocks.get((key,acc),self.zero)+f
            self.rows[name]=blocks
        self.X=[self.one]
        self.V=[(rho+1)*self.one]
        self.U=[self.one]
    def inv(self,v):
        assert v
        n,ni,S,g,gi=(self.g[j] for j in ('nu','ni','S','g','gi'))
        vv=self.map(v,nu=ni,ni=n,S=-S,g=gi,gi=g)
        z,d=divmod(vv,self.red(vv*v))
        assert not d and self.red(z*v)==self.one,(v,d)
        return z
    def jets(self,N):
        n,ni,S=(self.g[j] for j in ('nu','ni','S'))
        jn=S*n
        P,T,V,X=self.V,self.U,[self.red((y-x)*jn) for x,y in zip(self.X,self.V)],self.X
        env=[[jn*x for x in X]]
        for f,mul,w in [(P,jn,0),(T,self.gs*ni,1)]:
            f=[self.red(mul*y) for y in f]
            for i in range(9):
                env.append(f)
                if i<8:f=[self.su(V[j-t]*f[t]*(w-getattr(self,"delta",1)*t) for t in range(j+1)) for j in range(N+1)]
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
        n=self.g['nu']
        res=self.su(-(V[N-i]-X[N-i])*X[i]*i-X[i]*X[N-i] for i in range(N+1))
        if not N:res+=1
        if N==4:res-=n**4*self.gi**2
        if N:res+=2*U[N-1]
        out={"Ric":res}
        for k,f in self.rows.items():
            if chosen is None or k in chosen:out[k]=val(f,N)
        return out
    def sy(self,z):
        return coeff(self,z,dict(ni=1/sy.Symbol("nu"),gi=1/sy.Symbol("g"),S=J))
    def show(self,z):
        if not z:return "0"
        return str(self.sy(z)) if len(z)<140 else str(len(z))+' terms'
    def solve(self,Y,key,var,verbose=1,do=True):
        v=self.pivot(Y[key],var)
        sub={var:v}
        if verbose:print('solve',key,var,self.show(v),flush=True)
        if do:self.replace(sub)
        for a in (self.X,self.V,self.U):a[-1]=self.map(a[-1],**sub)
        return self.plug(Y,sub)
    def display(self,Y,maxsize=200):
        for k,v in Y.items():
            if not v:continue
            print(k,len(v),self.show(v) if len(v)<maxsize else '...',flush=True)
def make(case,source=None,depth=4):
    a=Spin(case,3,source,depth)
    a.norm()
    g=a.g
    if not case:
        t=g['P'];h=g['g']
        a.X.append(2*a.one);a.V.append(t);a.U.append(t)
        y=a.evaluate(1)
        y=a.solve(y,'Q','d')
        y=a.solve(y,'C','H')
        y=a.solve(y,'M','b20')
        a.display(y)
        a.replace(dict(H=a.zero))
        a.extend()
        y=a.evaluate(2)
        a.display(y)
    else:
        a.extend()
        y=a.evaluate(1)
        for k,j in [('Ric','X'),('Q','V'),('C','U'),('M','b20'),('C43','H')]:
            y=a.solve(y,k,j)
        assert not any(y.values())
        a.extend()
        y=a.evaluate(2)
        for k,j in [('Ric','X'),('Q','V'),('C','U')]:y=a.solve(y,k,j)
        a.display(y)
    return a,y
if __name__=='__main__':
    import sys
    make(*map(int,sys.argv[1:]))
