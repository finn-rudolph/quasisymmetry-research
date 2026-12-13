"""Fraction-free elimination of the bounded half-speed equations."""
from slowjet import *
from math import gcd,lcm
def prim(h):
    if not h:return h
    vs=list(h.to_dict().values())
    a=gcd(*(int(v.p) for v in vs))
    b=lcm(*(int(v.q) for v in vs))
    u=h*fmpq(b,a)
    return u if u.leading_coefficient()>0 else -u
class Elim:
    def __init__(self,ctx,eq):
        self.c=ctx
        self.names=list(ctx.names())
        self.gs=gs=dict(zip(self.names,ctx.gens()))
        self.ix={k:i for i,k in enumerate(self.names)}
        self.pol={k:prim(h) for k,h in eq.items()}
        self.swaps=[]
        self.strip()
    def der(self,h,s):return h.derivative(self.ix[s])
    def change(self,k,var):
        h=self.pol[k]
        s=self.gs[var]
        j=self.ix[var]
        a=h.derivative(j)
        assert not a.derivative(j) and a
        b=s*a-h
        u=a
        while u and not divmod(u,self.gs['N'])[1]:u=divmod(u,self.gs['N'])[0]
        assert u.is_constant(),u
        self.swaps.append((k,var,b,a))
        del self.pol[k]
        for key,p in self.pol.items():
            r=int(p.degrees()[j])
            if r<=0:continue
            y=p
            z=self.c.constant(0)
            for i in range(r+1):
                y,t=divmod(y,s)
                z+=b**i*a**(r-i)*t
            assert not y
            self.pol[key]=z
        self.strip()
    def strip(self):
        v=self.gs['N']
        for k,f in list(self.pol.items()):
            if not f:del self.pol[k];continue
            while True:
                q,r=divmod(f,v)
                if r:break
                f=q
            self.pol[k]=prim(f)
    def easy(self,which=None):
        if which is None:which='F A P e40 e22 e31 e04 e13 pp2 c21'.split()
        while True:
            good=[]
            for i,s in enumerate(which):
                for k,h in self.pol.items():
                    z=self.der(h,s)
                    if not z:continue
                    if len(z)==1 and all(j==self.ix['N'] or v==0 for j,v in enumerate(z.degrees())):
                        good.append((i,len(h),k,s,z))
            if not good:break
            _,_,k,s,z=min(good)
            print('pivot',k,s,z,flush=True)
            self.change(k,s)
    def display(self):
        top=self.names[:9]
        for k,h in self.pol.items():
            print(k,len(h),' '.join(s+str(i) for s,i in zip(self.names,h.degrees()) if i),flush=True)
            if len(h)<18:print('    ',str(h)[:400],flush=True)
            for j in top:
                p=prim(self.der(h,j))
                if p:print(' ',j,str(p)[:98],flush=True)
def go(j=3,depth=4):
    a=Elim(*own(j,depth))
    a.easy()
    a.display()
    return a
if __name__=='__main__':go(*map(int,sys.argv[1:]))
