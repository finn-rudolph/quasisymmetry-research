"""Rank-one binormal kernel, nonconstant-energy chart."""
from disk import Disk
from math import comb
from collections import Counter
from flint import fmpq
class Flow(Disk):
    def __init__(self,top=4):
        super().__init__('L',top,'m G iG H A ie')
        self.run()
        for k,z in list(self.rows.items()):self.rows[k]=self.sub(z,s=-self.g['m'],d=0,h=1)
        for j in range(2,top+1):
            name='f'+str(j)
            self.der[name]=self.sub(self.der[name],s=-self.g['m'],d=0,h=1)
        w,n,m,I,P,e,x,y,f,g,Q,a,iQ,H,ie,d,c,b,v=self.get('K r m I P e p0 t0 f2 f3 G A iG H ie H31 H22 H13 H04')
        self.w,self.n,self.m,self.x0,self.y0,self.Q,self.H,self.a,self.f=w,n,m,x,y,Q,H,a,f
        self.rules.extend([Q*iQ-1,e*ie-1])
        self.yred=True
        self.der['m']=1+2*n*y
        E=Q+w/4
        J=-w*e*m/4
        self.der['G']=2*J-w*x/2
        self.der['iG']=self.red(-iQ*iQ*self.der['G'])
        self.der['p0']=(2*y-H)*y-w/4+iQ*J*x
        self.der['t0']=(H-2*y)*x+iQ*J*y
        self.der['H']=self.red(iQ*(a-J*(2*H+w*y*iQ/2)))
        Phi=w*(c/2+3*b*m/2+3*v*m*m)+3*v*n
        self.der['A']=self.red(Phi+e*(2*w*y+w*(2*I+P/2-self.one/2)-I**2+Q)/4-3*e*self.D(w*m*y-x)/2)
        self.S=self.red(Q*H+w*y/2)
        assert self.D(self.S)==a
        assert self.red(self.D(x*x+y*y-Q))==self.zero
        self.jet={}
        self.fd=self.pull(self.der['f2'])
        self.der['f2']=self.fd
        assert not self.pull(self.rows[2,1])
        assert not self.pull(self.rows[3,2])
        self.f0=self.red(self.pull(self.rows[3,1])*n*ie/6+f)
        assert self.f0.degrees()[self.idx['f2']]<=0
        self.df=self.red(self.D(self.f0)-self.fd)
    def red(self,v):
        v=super().red(v)
        if getattr(self,'yred',False) and v:
            x,y,Q=self.x0,self.y0,self.Q
            while v.degrees()[self.idx['t0']]>=2:
                t,b=divmod(v,y*y)
                v=super().red(t*(Q-x*x)+b)
        return v
    def pull(self,v):
        if not v:return v
        for j in ('p','t'):
            for i in range(1,max(1,max([i for i in range(9) if v.degrees()[self.idx[f'{j}{i}']]>0],default=0)+1)):
                name=f'{j}{i}'
                if name in self.jet:continue
                self.jet[name]=self.D(self.jet.get(f'{j}{i-1}',self.g[f'{j}{i-1}']))
        vals={j:z for j,z in self.jet.items() if v.degrees()[self.idx[j]]>0}
        # Avoid unbounded expansion of substituted jets before reduction
        for j in sorted(vals,key=lambda j:-int(j[1:])):
            v=self.sub(v,**{j:vals[j]})
        return v
    def high(self,j):
        v=self.pull(self.rows[4,j])
        return self.sub(v,f2=self.f0)
    def allrows(self,full=False):
        yield 'B',self.df
        yield 'C',self.high(3)
        yield 'D',self.high(2)
        if full:
            F3=self.red(self.high(1)*self.n*self.g['ie']/12+self.g['f3'])
            assert F3.degrees()[self.idx['f3']]<=0
            G3=self.sub(self.pull(self.der['f3']),f2=self.f0)
            yield 'E',self.red(self.D(F3)-G3)
    def group(self,v,**wt):
        out={}
        js=[(self.idx[n],k) for n,k in wt.items()]
        for mon,c in v.to_dict().items():
            deg=sum(mon[j]*k for j,k in js)
            out.setdefault(deg,{})[mon]=c
        return {k:self.ctx.from_dict(t) for k,t in sorted(out.items(),reverse=True)}
    def stats(self,z,keys='m p0 t0 G iG H A'):
        ns=keys.split()
        powers=Counter(tuple(m[self.idx[n]] for n in ns) for m in z.to_dict())
        print(len(z),ns,'max',tuple(int(z.degrees()[self.idx[n]]) for n in ns),'mon',len(powers))
if __name__=='__main__':
    r=Flow()
    for name,v in [('dA',r.der['A']),('fd',r.fd),('f0',r.f0),*r.allrows(True)]:
        print(name,end=' ')
        r.stats(v)
        r.stats(v,'m H A')
        for wt in [dict(m=1,H=1,A=2),dict(m=1,p0=1,t0=1,H=1,A=2),dict(H=1,A=2)]:
            grp=r.group(v,**wt)
            d=max(grp);z=grp[d]
            print('wt',wt,d,len(z),str(z)[:300])
