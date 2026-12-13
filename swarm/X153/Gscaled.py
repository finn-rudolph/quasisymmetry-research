"""Leading signed equations at p=infinity over k with G algebraic."""
from signed_top import *
from fractions import Fraction
class Face(Signed):
 def load(self,source=None):
    if source is None:
        a,F=build()
        r,H=signed(a,F)
    else:r,H=source
    self.make(r,H)
    for key,f in self.F.items():
        h=f.subs({'I2':0,'b11':0})
        co,rem=divmod(f-h,(r.g['I2']**2-3*r.g['J']*r.g['b11'])*r.g['ki']**2)
        assert not rem
        env={**self.g,'pp':self.g['d']}
        for p in (h,co):
            assert all(n in env or v<=0 for n,v in zip(r.names,p.degrees()))
        transform=lambda f:f.compose(*(env.get(k,self.zero) for k in r.names))
        self.F[key]=transform(h)+self.g['Z']*transform(co)
    Path(__file__).with_name("Gscaled.txt").write_text('\n'.join(k+' '+str(f) for k,f in self.F.items())+'\n')
 def cached(self):
    self.names='x g Z d R0 R1 R2 R3 R4 R5 q0 q1 q2 q3 q4 q5'.split()
    self.ctx=fmpq_mpoly_ctx.get(self.names)
    self.g=g=dict(zip(self.names,self.ctx.gens()))
    self.zero,self.one=self.ctx.constant(0),self.ctx.constant(1)
    self.idx={k:i for i,k in enumerate(self.names)}
    self.F={k:fmpq_mpoly(f,self.ctx) for k,f in (s.split(' ',1) for s in Path(__file__).with_name("Gscaled.txt").read_text().splitlines())}
 def fixed(self,kind=1,verbose=1):
    # indicial jets, E log G -> h. w=Dp/p². x at a limit, or x->infty normalized by x
    x,g,Z,d,h,w=self.ctx.gens()[:6]
    E=1-x
    amp=self.one
    gamma=w
    if kind==1: # x -> nonzero constant
        gamma=x
    elif kind==2: # x -> 0
        E=self.one
        x=self.zero
    elif kind==3: # x -> infinity
        E=-self.one
        x=self.one
    mp=dict(x=x)
    R=2*self.one;q=g/2
    for i in range(6):
        mp['R'+str(i)]=R;mp['q'+str(i)]=q
        if kind==3:
            R=R*(gamma+i)
            q=q*(h*E-gamma+i)
        else:
            R=R*(i+1)*gamma
            q=q*(h*E+(i-1)*gamma)
    def take(f,k):
        if kind==3:
            deg=dict(Q=2,C=3,M=4,N=5)[k]
            # R_i ~p X^i, q_i~k²/p X^i.
            f=group(self,f,x=1,**{j:int(j[1]) for j in self.names[4:]}).get(deg,self.zero)
        return f.compose(*(mp.get(k,self.g[k]) for k in self.names))
    F={k:take(f,k) for k,f in self.F.items()}
    if verbose:
        import sympy as sp
        from hnormal import expr
        for k,f in F.items():print(kind,k,len(f),sp.factor(expr(self,f,dict(R0=sp.Symbol('h'),R1=sp.Symbol('w')))),flush=True)
    return F
if __name__=='__main__':
 f=Face()
 if len(sys.argv)>1:f.cached()
 else:f.load()
 for k in range(1,4):f.fixed(k)
