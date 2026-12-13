"""Extension of the x-dominant field across ell=1/k^2=0.
Y=m y, L=ell=1/y, Gamma=Pi*c*m*y^2/n. Normalize rho=x(unscaled)."""
from compact import *
class Horizon(Chart):
 def extend(self):
    g=self.g
    self.Y=g['y'];self.L=g['m'];self.gamma=g['K']
    u,v,c,z,m,y,n,ni,Pi,a,b,s,d,chi=[g[j] for j in "u v c z m y n ni Pi a b s d H".split()]
    Y,L,G=self.Y,self.L,self.gamma
    assert self.tag in ['x','u']
    x=g['x'] if self.tag=='u' else self.one
    u=u if self.tag=='x' else self.one
    def image(f):
        out=defaultdict(dict)
        for mon,C in f.to_dict().items():
            h={j:int(i) for j,i in zip(self.names,mon)}
            yp=h['y']
            h['c']+=h['z']
            h['n']+=h['z']
            ell=h['m']+h['z']-yp
            h['y']=h['m'];h['m']=ell;h['z']=0
            extra=0
            while h['m']<0 and h['c']>=2:
                h['c']-=2;h['m']+=1;h['y']+=1;extra+=1
            if h['m']<0:
                assert h['m']==-1 and h['Pi']==h['c']==h['y']==h['ni']==1
                h.update(m=0,c=0,Pi=0,y=0,ni=0,K=1)
            key=tuple(h[k] for k in self.names)
            out[extra][key]=C+out[extra].get(key,0)
        return self.red(sum((self.ctx.from_dict(tab)*(u*u+v*v)**e for e,tab in out.items()),self.zero))
    lam=image(self.map(self.den,**{self.tag:self.one},**self.pdict))
    F={j:image(f) for j,f in self.field.items() if j in ['x','u','v','a','b','s','c']}
    F.update(y=2*(u-x-a)*Y,m=2*(x-u)*L,K=G*(-lam-2*a+4*(u-x)))
    self.F=F; self.Q=image(self.R)
    rel=c*c-L*Y*(u*u+v*v)
    assert self.D(rel,F)==-2*lam*rel
    assert self.D(n*G*L-Pi*c*Y,F)==(-lam-2*a+2*(u-x))*(n*G*L-Pi*c*Y)
    # boundary at ell=0
    self.field={j:f.subs(dict(c=0,m=0)) for j,f in F.items() if j not in ("c","m")}
    self.R=self.Q.subs(dict(c=0,m=0))
    q1=self.R.derivative(self.idx["j2"])
    assert q1==3*ni*x*x*Y**2*(u*u+v*v),q1
    r=self.R.subs(dict(j2=0))
    profiles=set(self.names[self.idx['b20']:])
    r0=r.subs({j:0 for j in profiles})
    keep0=set("x u v a b s y K d H".split())
    for f in self.field.values():assert all(e<=0 or j in keep0 for j,e in zip(self.names,f.degrees()))
    diff=r-r0
    coeff,rem=divmod(diff,x*x*Y*Y*(u*u+v*v))
    assert not rem
    self.combo=coeff+3*ni*g["j2"]
    # also put all d-dependent free coefficient in chi
    ind=r0.subs(dict(x=1,u=0,v=(1 if self.tag=='x' else 0),a=0,b=0,s=0,K=0))
    coeffs=self.parts(ind,dict(y=1))[2]
    self.combo+=coeffs//(Y**2)
    self.R=self.red(self.R-(self.combo-chi)*x*x*Y**2*(u*u+v*v))
    assert all(e<=0 or j in keep0 for j,e in zip(self.names,self.R.degrees()))
    return self
 def summary(self):
    print('combo',self.combo)
    for nm,f in {**self.field,'R':self.R}.items():
        print(nm,len(f),f)
if __name__=='__main__':
 q=Horizon().extend()
 q.summary()
