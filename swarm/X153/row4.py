"""Pressure rows in an isotropic direction of (H2), d=-3/4, Pi=0.
u = (unshifted p/x) - i T/x. v=i T/x.
"""
from h2odd import *
from speed import raw
from collections import defaultdict
class Four(Odd):
 def init4(self,N=8):
    self.build(N+2,True)
    self.N=N
    self.wt=dict(u=3,v=1,a=1,b=1,s=1,c=3,m=2,K=3)
    g=self.g
    u,v,j,c,n,L=[g[k] for k in 'u v J c n m'.split()]
    def prep(h):return self.cut(self.map(h,u=u+v,K=self.zero,Pi=self.zero),N+1)
    ff=self.field
    ff['u']-=ff['v']
    self.field={k:prep(h) for k,h in ff.items() if k!='K'}
    self.R=prep(self.R)
    for k,h in self.field.items():
        assert min(self.parts(h),default=N)>=self.wt.get(k,0)
    self.lam=1+2*n*c*L*(-j*v)+n*n*c*c*(1-L*L)
    self.jets4={}
    for nm,h in [('P',u+v),('T',-j*v)]:
        for i in range(9):
            self.jets4[nm+str(i)]=h
            if i<8:h=self.cut(self.D(h)+(i+1)*self.lam*h,N+1)
    self.pdict={k:h.subs(dict(d=fmpq(-3,4),Pi=0)) for k,h in self.pdict.items()}
    self.jetcache={():self.one}
 def polyprod(self,variables):
    if variables not in self.jetcache:
        h=self.polyprod(variables[:-1])
        self.jetcache[variables]=self.cut(self.red(h*self.jets4[variables[-1]]),self.N+len(variables))
    return self.jetcache[variables]
 def row(self,r,f):
    # h= c^-i L^-j z, z at worst weight number of P or T factors
    grp=defaultdict(dict)
    maxc=maxl=0;top=-999
    for mon,co in f.to_dict().items():
        ex={k:int(i) for k,i in zip(r.names,mon) if i}
        degree=ex.pop('x',0)
        k=ex.pop('k',0)-ex.pop('ki',0)
        assert k%2==0
        l=k//2
        ex['n']=ex.pop('nu',0)
        jet=[]
        for nm in self.jets4:
            j=ex.pop(nm,0)
            degree+=j*(1+int(nm[1:]))
            jet.extend([nm]*j)
        assert set(ex)<=set(self.names)
        names=tuple(ex.get(h,0) for h in self.names)
        z=grp[(degree,l,tuple(jet))]
        z[names]=z.get(names,0)+co
        maxc=max(maxc,degree);maxl=max(maxl,l)
        top=max(top,3*degree+2*l-len(jet))
    delta=3*maxc+2*maxl-top
    out=self.zero
    for (i,j,jet),coeffs in grp.items():
        h=3*i+2*j-len(jet)
        if h<top-self.N:continue
        coeff=self.map(self.ctx.from_dict(coeffs),**self.pdict)
        if not coeff:continue
        f=self.polyprod(jet)
        f=self.cut(f,self.N-(top-h)+len(jet))
        out+=f*coeff*self.g['c']**(maxc-i)*self.g['m']**(maxl-j)
    out=self.red(out)
    parts=self.parts(out)
    print('scale',maxc,maxl,'top',top,'delta',delta,'parts',[(e-delta,len(f)) for e,f in sorted(parts.items())],flush=True)
    return {e-delta:h for e,h in sorted(parts.items())}
 def show4(self,rows,N=8):
    self.init4(N)
    print('jets',[(k,len(h)) for k,h in self.jets4.items()],flush=True)
    r,F=raw(4)
    for nm in rows:
        print('row',nm,len(F[nm]),flush=True)
        p=self.row(r,F[nm])
        g=self.g
        v=g['v']
        for i,h in p.items():
            h=self.map(h.subs(dict(y=1)),a=-5*v/4,b=3*v/4,s=3*v/16,u=-2304*v**3/17)
            if not h:continue
            print('first',i,len(h),h if len(h)<50 else '-',flush=True)
            break
if __name__=='__main__':Four().show4(['Q2','C32','Q3','C42','C43','Q4'],int(sys.argv[1]))
