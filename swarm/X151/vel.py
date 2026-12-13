"""Multiscale polar chart at generic k, t=T/p, e=1/p, l=p/rho,
x,y etc scale rho. Scale rho constant in the differentiation.
"""
from polar import derive,group
from flint import fmpq_mpoly_ctx, fmpq
from collections import defaultdict
import sympy as sy

class Vel:
    def __init__(self):
        r,F=derive()
        start=r.idx['b20']
        names="J v e l x a b s t w ki ni k nu".split()+r.names[start:]
        self.names=names
        self.idx={s:i for i,s in enumerate(names)}
        self.ctx=ctx=fmpq_mpoly_ctx.get(names)
        self.one,self.zero=ctx.constant(1),ctx.constant(0)
        self.g=g=dict(zip(names,ctx.gens()))
        J,e,l,x,a,b,s,t,w,ki,ni,k,n=[g[j] for j in "J e l x a b s t w ki ni k nu".split()]
        self.rules=[J*J+1,w*t*t+w-1,k*ki-1,n*ni-1]
        def mapping(f,deg,divG=0):
            u=defaultdict(dict)
            for m,c in f.to_dict().items():
                d={key0:int(z) for key0,z in zip(r.names,m) if z}
                bG=d.pop('G',0)-d.pop('gi',0)-divG
                X=d.get("x",0)+d.get("a",0)+d.get("b",0)+2*d.get("b1",0)
                Y=d.pop("p",0)+d.get("T",0)+2*bG
                d['s']=d.pop('b1',0)
                d['t']=d.pop("T",0)
                d['l']=deg-X
                d['e']=deg-X-Y
                assert d["e"]>=0 and d["l"]>=0 and set(d)<=set(names),d
                key=tuple(d.get(j,0) for j in names)
                u[bG][key]=c+u[bG].get(key,0)
            return self.red(sum((ctx.from_dict(d)*((t**2+1)**j if j>=0 else w**(-j)) for j,d in u.items()),self.zero))
        self.A=mapping(F["A"],2)
        self.B=mapping(F["B"],3)
        self.R=mapping(r.red(r.k*r.k*F["R"]),4,1)
        V=a-b*t
        self.field=dict(e=-e*V,l=l*V,t=b*(1+t*t),w=-2*t*b*w,ki=ki*(x-l),k=k*(l-x),
                        x=x*x+2*n*ki**2*t*e*l**2+n*n*(e*l)**2*(1-ki**4),
                        a=self.A,b=s,s=self.B)
        for v in self.rules:assert not self.D(v)
    def red(self,p):
        for h in self.rules:p=divmod(p,h)[1]
        return p
    def D(self,f):
        return self.red(sum((f.derivative(self.idx[j])*v for j,v in self.field.items()),self.zero))
    def map(self,f,**sub):
        return self.red(f.compose(*[sub.get(j,self.g[j]) for j in self.names]))
    def cut(self,f,deg,wt):
        return self.ctx.from_dict({m:c for m,c in f.to_dict().items() if sum(int(m[self.idx[j]])*u for j,u in wt.items())<=deg})
    def plug(self,f,piv,h,N,wt):
        j=self.idx[piv]
        sets=defaultdict(dict)
        for mon,c in f.to_dict().items():
            v=list(mon)
            i=int(v[j])
            v[j]=0
            sets[i][tuple(v)]=c
        p=self.zero
        for i in range(max(sets,default=0),-1,-1):
            p=self.red(self.cut(p*h,N,wt))+self.ctx.from_dict(sets[i])
        return p
    def shift(self,case):
        # in each case projectivize by dominant variable and translate the origin
        g=self.g
        J,v,e,l,x,a,b,s,t,w,ki,ni,k,n=[g[j] for j in "J v e l x a b s t w ki ni k nu".split()]
        if case==0:
            sub=dict(x=self.one)
            lam=x*x+2*n*ki**2*t*e*l**2+n*n*(e*l)**2*(1-ki**4)
            tag='x'
        elif case==1:
            sub=dict(a=self.one,s=s+2*J,b=b-J)
            lam=self.A
            tag='a'
        elif case==2:
            sub=dict(b=self.one)
            lam=s
            tag='b'
        else:raise ValueError
        self.tag=tag
        self.R=self.map(self.R,**sub)
        scale=dict(l=1,x=1,a=1,b=1,s=2)
        self.field={j:self.map(y-scale.get(j,0)*lam*g[j],**sub) for j,y in self.field.items() if j!=tag}
    def lead(self,f,wt):
        return next(iter(group(self,f,**{s:-q for s,q in wt.items()}).values()))
    def expansion(self,case=0,N=3,z=5,wt=None,verbose=1):
        if wt is None:wt=dict(e=1,l=1,x=1,a=1,b=1,s=1)
        self.shift(case)
        for j,h in self.field.items():
            if j in wt:
                for d in group(self,h,**wt):assert d>=wt[j],(j,d)
        vals=[]
        f=self.cut(self.R,N,wt)
        for i in range(z):
            vals.append(f)
            f=self.cut(sum((f.derivative(self.idx[j])*self.cut(v,N,wt) for j,v in self.field.items()),self.zero),N,wt)
            f=self.red(f)
        if case in (0,1):
            piv='a' if not case else 's'
            g=self.g
            m=vals[0]
            lin=group(self,m,**wt)[wt[piv]].derivative(self.idx[piv])
            assert lin==(-45*self.one/2 if not case else 16*g["J"])
            inv=-2*self.one/45 if not case else -g["J"]/16
            h=self.zero
            for _ in range(N):
                h=self.plug(self.red(g[piv]-m*inv),piv,h,N,wt)
            self.solution=h
            out=[self.plug(z,piv,h,N,wt) for z in vals]
            assert not out[0]
            if verbose:print("solution",group(self,h,**wt).get(1),flush=True)
            vals=out[1:]
        if verbose:
            for f in vals:
                p=group(self,f,**wt)
                print([(i,len(y)) for i,y in p.items()],p[min(p)] if p else 0,flush=True)
        return vals
def main(case=0,N=2,z=5):
    q=Vel()
    print("degree",len(q.A),len(q.B),len(q.R),flush=True)
    q.expansion(case,N,z)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
