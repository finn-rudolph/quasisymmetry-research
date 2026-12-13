"""Integer lifts in h at a slow curvature pole, working with reduced Q,C,M,N,A,B.
x=Jn X, p=Jn V, T=U/n, D=-2Jn(V-X)h d/dh.
"""
from spin_series import Spin,load,coeff,sy,J,rat,fmpq,fmpq_mpoly_ctx,defaultdict,lru_cache
class Slow(Spin):
    def __init__(self,case=1,source=None,depth=5):
        if source is None:r,F=load(3)
        else:r,F=source
        self.case=case
        self.fast=False
        self.rows={}
        self.names=names=["S","nu","ni","X","V","U","d","W","H","P","Z","A","L","Y","R","D","E","C","F","G"]+r.names[r.idx['b20']:]
        self.ctx=c=fmpq_mpoly_ctx.get(names)
        self.g=g=dict(zip(names,c.gens()))
        self.idx={s:i for i,s in enumerate(names)}
        self.zero=c.constant(0)
        self.one=c.constant(1)
        n,ni,S=(g[j] for j in ('nu','ni','S'))
        self.rules=[S**2+1,n*ni-1]
        self.rho=rho=-fmpq(1,2 if case else 1)
        b02=g['b20']+fmpq(1,2)+rho
        self.const=dict(pp=2-4*g['b20']+2*b02-g['d'],b11=self.zero,b02=b02,c03=g["c21"],I2=g["W"]*ni,j2=g["H"]*n)
        self.jnames=['x']+[f"{s}{i}" for s in "PT" for i in range(9)]
        self.sub={j:self.idx[q] for j,q in enumerate(r.names) if q in self.idx}
        self.wt=dict(Q=1,C=1,M=1,C42=3,C43=2,Q4=3,N=2,A=3,B=3)
        for name,f in F.items():
            if name not in self.wt:continue
            tab=defaultdict(dict)
            for mon,val in f.to_dict().items():
                w=int(mon[r.idx['k']]-mon[r.idx['ki']])
                assert not w%2
                acc=self.wt[name]-w//2
                if acc>depth:continue
                key=[]
                exp=[0]*len(names)
                for i,power in enumerate(mon):
                    j=r.names[i]
                    if not power or j in ('k','ki'):continue
                    if j in self.jnames:key.extend([self.jnames.index(j)]*int(power))
                    else:exp[self.sub[i]]=int(power)
                assert acc>=0,(name,acc)
                u=tab[(tuple(key),acc)]
                m=tuple(exp)
                u[m]=u.get(m,0)+val
            self.rows[name]={j:self.map(c.from_dict(v),**self.const) for j,v in tab.items()}
        self.X=[self.one]
        self.V=[(rho+1)*self.one]
        self.U=[g['Z'] if case else self.zero]
    def inv(self,v):
        assert v
        n,ni,S=(self.g[j] for j in ('nu','ni','S'))
        vv=self.map(v,nu=ni,ni=n,S=-S)
        z,d=divmod(vv,self.red(vv*v))
        assert not d and self.red(z*v)==self.one,(v,d)
        return z
    def jets(self,N):
        n,ni,S=(self.g[j] for j in ('nu','ni','S'))
        jn=S*n
        P,T,V,X=self.V,self.U,[self.red(-2*(y-x)*jn) for x,y in zip(self.X,self.V)],self.X
        env=[[jn*x for x in X]]
        for f,mul in [(P,jn),(T,ni)]:
            f=[self.red(mul*y) for y in f]
            for i in range(9):
                env.append(f)
                if i<8:f=[self.su(V[j-t]*f[t]*t for t in range(j+1)) for j in range(N+1)]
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
        ni=self.g["ni"]
        res=self.su(-2*(V[N-i]-X[N-i])*X[i]*i-X[i]*X[N-i] for i in range(N+1))
        if not N:res+=1
        if N==2:res-=1
        if N:res=self.red(res+2*U[N-1]*ni**2)
        out={"Ric":res}
        for k,f in self.rows.items():
            if chosen is None or k in chosen:out[k]=val(f,N)
        return out
    def sy(self,z):
        return coeff(self,z,dict(ni=1/sy.Symbol("nu"),S=J))
def pilot(case=1,source=None):
    a=Slow(case,source,3)
    g=a.g
    h=a.evaluate(0)
    a.display(h)
    h=a.solve(h,'M','c30')
    h=a.solve(h,'C','H')
    assert not any(h.values())
    a.replace(dict(c12=(g["C"]-3*g["b20"])/4,I4=g["F"]*g["ni"]))
    for j in range(1,4):
        a.extend()
        h=a.evaluate(j)
        print('order',j,flush=True)
        for k,t in [('Ric','X'),('Q','V'),('C','U')]:
            if not h[k]:continue
            if h[k].derivative(a.idx[t]):h=a.solve(h,k,t)
        a.display(h,100)
        if j>=2:break
    return a
if __name__=='__main__':
    import sys
    pilot(*map(int,sys.argv[1:]))
