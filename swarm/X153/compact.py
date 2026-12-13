"""Polynomial polar chart at generic curvature. Rho is maximal scale.
u=p/rho, v=T/rho, a=a_orig/rho, b=b_orig/rho, s=Db_orig/rho²,
c=1/rho, z=n c/k², m=1/G, y=k². x=-n sigma/rho.
Real germ requires G>0, but valuations are complex.
"""
import sys
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
from collections import defaultdict
sys.path.append(str(Path('swarm/X151').resolve()))
from polar import derive,group
class Chart:
 def __init__(self,tag='x', bound=3):
    r,F=derive()
    self.names='J x c u v a b s z m y n ni d Pi K H'.split()+r.names[r.idx['b20']:]
    self.idx={s:i for i,s in enumerate(self.names)}
    self.ctx=ctx=fmpq_mpoly_ctx.get(self.names)
    self.one,self.zero=ctx.constant(1),ctx.constant(0)
    self.g=g=dict(zip(self.names,ctx.gens()))
    J,x,c,u,v,a,b,s,z,m,y,n,ni,d,Pi,K,H=[g[j] for j in self.names[:17]]
    self.rules=[J*J+1,ni*n-1]
    def lift(f,deg,div=0):
        tab=defaultdict(dict)
        for mon,coef in r.red(f).to_dict().items():
            w={s:int(z) for s,z in zip(r.names,mon) if z}
            h=w.pop('k',0)-w.pop('ki',0)
            assert h%2==0
            h//=2
            bG=w.pop('gi',0)-w.pop('G',0)+div
            w['s']=w.pop('b1',0)
            w['u']=w.pop('p',0)
            w['v']=w.pop('T',0)
            w['m']=max(bG,0)
            N=max(-bG,0)
            E=deg-w.get('x',0)-w.get('a',0)-w.get('b',0)-2*w['s']-w['u']-w['v']-2*N
            w['z']=max(0,-h)
            w['y']=max(0,h)
            w['c']=E-w['z']
            assert w['c']>=0 and w['m']+w['c']+w['u']+w['v']+N>=int(h>0)
            l=w.pop('nu',0)-w.pop('ni',0)-w['z']
            w['n']=max(0,l)
            w['ni']=max(0,-l)
            assert set(w)<=set(self.names)
            key=tuple(w.get(j,0) for j in self.names)
            tab[N][key]=coef+tab[N].get(key,0)
        return self.red(sum((ctx.from_dict(vs)*(u*u+v*v)**N for N,vs in tab.items()),self.zero))
    self.A=A=lift(F['A'],2)
    self.B=B=lift(F['B'],3)
    self.R=lift(F['R']*r.k**2,4,1)
    Vx=x*x+2*v*z+n*n*c*c-z*z
    self.tag=tag
    self.field=dict(x=Vx,u=a*u-b*v,v=a*v+b*u,a=A,b=s,s=B,c=self.zero,z=2*(x-u)*z,
                    y=2*(u-x)*y,m=-2*a*m)
    self.den=lam=self.field.get(tag,self.zero)
    self.scale=dict(x=1,u=1,v=1,a=1,b=1,s=2,c=1,z=1)
    self.pdict=dict(pp=2-4*g['b20']+2*g['b02']-d,c21=g['c03']+(Pi-(12*g['b02']-12*g['b20']+2-d)*g['b11'])/4)
    sub={tag:self.one} if tag else {}
    sub.update(self.pdict)
    self.R=self.map(self.R,**sub)
    self.field={j:self.map(f-self.scale.get(j,0)*lam*g[j],**sub) for j,f in self.field.items() if j!=tag}
    rel=[y*z-n*c, m*(u*u+v*v)-c*c]
    scales=(2*(u-x)-lam+2*(x-u),-2*lam)
    for f,mu in zip(rel,scales):
        f=self.map(f,**sub)
        assert not self.red(self.D(f)-self.map(mu,**sub)*f)
 def red(self,f):
    for r in self.rules:f=divmod(f,r)[1]
    return f
 def map(self,f,**kw):
    return self.red(f.compose(*(kw.get(j,self.g[j]) for j in self.names)))
 def D(self,f,field=None):
    if field is None:field=self.field
    return self.red(sum((f.derivative(self.idx[j])*v for j,v in field.items()),self.zero))
 def cut(self,f,N,wt=None):
    if wt is None:wt=self.wt
    return self.ctx.from_dict({m:z for m,z in f.to_dict().items() if sum(m[self.idx[j]]*v for j,v in wt.items())<=N})
 def parts(self,f,wt=None):
    return group(self,f,**(self.wt if wt is None else wt))
 def show(self):
    self.wt=dict(u=1,v=1,c=1,m=1,b=1,s=1,a=1)
    for key,f in {**self.field,'R':self.R}.items():
        print(key,len(f),flush=True)
        for j,h in sorted(self.parts(f).items())[:2]:
            print(j,len(h),h)
if __name__=='__main__':
    Chart().show()
