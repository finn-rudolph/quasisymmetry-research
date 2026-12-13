"""Scaled raw rows at a zero of k, with T=nu*(a+b/k^2).
Set Z=k^2, b=1+m, X=-sigma*Z/J, Y=P*Z/(J*nu).
Use E=k d/dk. At J=+-i normalize Y(0)=b and X(0)=1 or 1+2m.
"""
from flint import fmpq_mpoly_ctx, fmpq
from collections import defaultdict
from jet import export,group
import sympy as sp

class Expansion:
    def __init__(self,r,N,second=False):
        self.N=N
        self.r=r
        self.names="Z J mi m X a".split()+[f"y{i}" for i in range(2,N+1)]+r.names
        assert len(set(self.names))==len(self.names)
        self.ctx=fmpq_mpoly_ctx.get(self.names)
        self.g=g=dict(zip(self.names,self.ctx.gens()))
        self.idx={s:i for i,s in enumerate(self.names)}
        self.one,self.zero=self.ctx.constant(1),self.ctx.constant(0)
        Z,J,mi,m,n,ni=(g[s] for s in "Z J mi m nu ni".split())
        self.rules=[Z**(N+1),J*J+1,m*mi-1,n*ni-1]
        self.second=second
        T=self.zero if second else g['a']
        b=m+1
        y=b+T*Z+sum((g[f'y{i}']*Z**i for i in range(2,N+1)),self.zero)
        x=1+(2*m if second else 0)+g["X"]*Z
        def ric(x):
            return self.red((y-x)*(2*Z*x.derivative(0)-2*x)-x*x-1+2*b+2*T*Z+Z*Z)
        for i in range(2,N+1):
            dx=self.block(ric(x),i)
            x+=self.red(dx*mi*(1 if second else -1)/(2*i-2))*Z**i
        assert ric(x)==0
        self.x,self.y=x,y
        self.env=dict(x=x*J*n,p=y*J*n)
        jet=y
        for j,name in enumerate(["w","j"]+[f"p{i}" for i in range(3,11)],start=1):
            jet=self.red((y-x)*(2*Z*jet.derivative(0)-2*j*jet))
            self.env[name]=self.red(jet*(J*n)**(j+1))
        for i in range(11):self.env[f'T{i}']=n*((-2)**i*b+(Z*T if i==0 else 0))
        self.moving={r.idx[s]:v for s,v in self.env.items()}
        self.weights={r.idx[s]:w for s,w in dict(ki=1,k=-1,x=2,p=2,w=4,j=6,
                    **{f'p{i}':2*(i+1) for i in range(3,11)},**{f'T{i}':2 for i in range(11)}).items()}
        self.products={():self.one}
    def red(self,f):
        for q in self.rules:f=divmod(f,q)[1]
        return f
    def block(self,f,i):
        return divmod(f,self.g["Z"]**(i+1))[1].subs({"Z":0}) if i==0 else f.derivative(0).subs({"Z":0}) if i==1 else self.ctx.from_dict({(0,)+tuple(m[1:]):a for m,a in f.to_dict().items() if m[0]==i})
    def expand(self,f):
        r=self.r
        def deg(mon):return sum(mon[i]*w for i,w in self.weights.items())
        rd=f.to_dict()
        dmax=max(map(deg,rd))
        blocks=defaultdict(dict)
        pad=len(self.names)-len(r.names)
        for m,val in rd.items():
            h=dmax-deg(m)
            assert h%2==0
            if h>2*self.N:continue
            u=list(m)
            part=[]
            for i in self.moving:
                part.extend([i]*u[i])
                u[i]=0
            u[r.idx['ki']]=u[r.idx['k']]=0
            key=(h//2,)+(0,)*(pad-1)+tuple(u)
            b=blocks[tuple(part)]
            b[key]=b.get(key,0)+val
        def product(pt):
            if pt not in self.products:
                self.products[pt]=self.red(product(pt[:-1])*self.moving[pt[-1]])
            return self.products[pt]
        out=self.zero
        for pt,coeff in blocks.items():
            out+=self.red(product(pt)*self.ctx.from_dict(coeff))
        return dmax,self.red(out)
    def factor(self,f):
        n,m=sp.symbols("n m")
        if not f:return 0
        return sp.factor(sp.sympify(str(f),locals=dict(nu=n,ni=1/n,mi=1/m,J=sp.Symbol("J"))))

def main(d=3,mmax=3):
    r,rows=export(free=True,mmax=mmax)
    for second in (False,True):
        q=Expansion(r,d,second)
        print("second",second,flush=True)
        for name,row in rows.items():
            if name=="H":continue
            wt,out=q.expand(row)
            print(name,wt,len(out),flush=True)
            for i in range(d+1):
                p=q.block(out,i)
                if p:
                    print(name,i,len(p),q.factor(p) if len(p)<480 else "--",flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
