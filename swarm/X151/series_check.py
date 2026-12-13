"""Independent internal check of the formal Laurent charts at infinity.
Compare compressed rows as full polynomials with direct Laurent substitution,
then compare ordinary polynomial differentiation with each jet up to the
orders needed in the proofs. Keep the entire lists of unpivoted coefficients.
"""
from flint import fmpq_mpoly_ctx, fmpq
from pole7 import build
from infty_series import Infinity
from spin_series import Spin
from bounded5 import Slow
import spin_ind
from sympy import expand,Symbol

class Chart:
    def __init__(self,kind,case,src,depth):
        self.kind=kind
        self.case=case
        self.depth=depth
        self.a=a=kind(case,source=src,**(dict(depth=depth) if kind!=Infinity else {}))
        self.r,self.f=src
        names=['zeta','zbar','k0']+a.names+a.jnames
        assert len(names)==len(set(names))
        self.ctx=ctx=fmpq_mpoly_ctx.get(names)
        self.g=g=dict(zip(names,ctx.gens()))
        self.unit=ctx.constant(1)
        self.zero=ctx.constant(0)
        self.z,self.zi,self.k0=(g[k] for k in ('zeta','zbar','k0'))
        self.to_new=[g[k] for k in a.names]
        self.fac=2 if kind==Slow else 1
        self.nu,self.ni=n,ni=g['nu'],g['ni']
        self.J=j=g['S']
        self.rho=None
        self.elev={}
        if kind==Infinity:
            y=[-fmpq(1,9),fmpq(5,583),-fmpq(3711,57904),-fmpq(1,4)][case]
            self.k2,self.h2=self.unit/y,self.unit*y
            self.basis=[self.k0**2-self.k2]
            self.elev=dict(Q=4,C=5,M=5 if case==3 else 4,N=7,A=8,B=10)
            self.lead=[self.unit*(case!=3),self.unit,self.zero]
            if case==2:
                self.basis.append(j*j+4-fmpq(29,16)/y)
                self.lead[2]=j
            d=g['d'] if case==3 else self.unit*(8+20*(fmpq(29,16) if case==2 else 4*y))
            self.profile=dict(pp=2-4*g['b20']+2*g['b02']-d)
            if case!=3:
                self.profile['c03']=g['c21']+(12*(g['b02']-g['b20'])+2-d)*g['b11']/4
        else:
            if kind==Slow:
                self.rho=-fmpq(1,2) if case else -fmpq(1)
                g0=self.zero
                self.k2=self.h2=self.unit
                self.elev=dict(Q=2,C=2,M=2,N=4)
                self.lead=[self.unit,self.unit*(1+self.rho),g['Z'] if case else self.zero]
            else:
                self.rho=[-fmpq(1),-fmpq(2,3),-fmpq(7,16)][case]
                g0=[g['g'],-self.unit,self.unit/32][case]
                gi=[g['gi'],-self.unit,32*self.unit][case]
                self.k2,self.h2=g0*ni**2,gi*n**2
                self.elev=dict(Q=2,C=3,M=2,N=4,A=6,B=6)
                self.lead=[self.unit,self.unit*(1+self.rho),self.unit]
            self.basis=[self.k0**2-self.k2,j*j+1]
            if kind==Spin and case==0:self.basis.append(g['g']*g['gi']-1)
            b02=g['b20']+fmpq(1,2)+self.rho+(1+4*self.rho)*g0
            self.profile=dict(pp=2-4*g['b20']+2*b02-g['d'],b02=b02,c03=g['c21'],b11=self.zero,
                              I2=g['W']*ni,j2=n*g['H'])
        self.basis.extend([n*ni-1,self.z*self.zi-1])
        self.jetweight={'x':int(kind==Infinity)}
        for k in 'PT':
            for m in range(9):
                self.jetweight[k+str(m)]=m+1 if kind==Infinity else int(kind==Spin and k=='T')
    def lift(self,p):
        return p.compose(*self.to_new,ctx=self.ctx) if p else self.zero
    def red(self,p,cut=None):
        if cut is not None:
            assert p.degrees()[1]<=0
            if p.degrees()[0]>cut:p=divmod(p,self.z**(cut+1))[1]
        for f in self.basis:
            p=divmod(p,f)[1]
        return p
    def blocks(self):
        a=self.a
        # Work in polynomials with zeta*zbar=1, k=k0/zeta,
        # including a formal square root k0. Use zeta=sqrt(h) for Slow.
        env={**self.g,**self.profile,'k':self.k0*self.zi,'ki':self.k0*self.h2*self.z}
        env.update({k:self.g[k]*self.zi**w for k,w in self.jetweight.items()})
        prod=[env.get(k,self.zero) for k in self.r.names]
        assert set(a.rows)==set(self.f)
        for key,row in self.f.items():
            assert all(e<=0 or k in env for k,e in zip(self.r.names,row.degrees()))
            nom=self.elev[key]
            direct=self.red(self.z**nom*row.compose(*prod,ctx=self.ctx))
            assert direct.degrees()[1]<=0 and direct.degrees()[2]<=0
            if self.kind!=Infinity:
                direct=self.red(direct,self.fac*self.depth)
            expansion=self.zero
            for (ix,j),h in a.rows[key].items():
                term=self.z**(self.fac*j)*self.lift(h)
                for i in ix:term*=self.g[a.jnames[i]]
                expansion+=term
            assert expansion==direct,(key,len(expansion-direct))
        print(self.kind.__name__,self.case,'full polynomials',list(a.rows),flush=True)
    def check_jets(self,step=1,N=None):
        a=self.a
        N=self.depth if N is None else N
        # Arbitrary series coefficients, using generators absent after the profile substitutions.
        used=set()
        for h in list(self.profile.values())+self.basis+self.lead+[self.k2,self.h2]:
            used.update(k for k,d in zip(self.g,h.degrees()) if d>0)
        for h in self.f.values():
            used.update(k for k,d in zip(self.r.names,h.degrees()) if d>0 and k not in self.profile)
        free=[k for k in a.names if k not in used and k not in ('S','g','gi')]
        assert len(free)>=3*N,(len(free),N,free)
        pol=[]
        for i,v in enumerate([a.X,a.V,a.U]):
            assert self.lift(v[0])==self.lead[i]
            v[1:]=[a.g[k] for k in free[i*N:(i+1)*N]]
            pol.append(sum(self.lift(b)*self.z**idx for idx,b in enumerate(v)))
        X,V,U=pol
        j,n,ni=self.J,self.nu,self.ni
        if self.kind==Infinity:
            speed=V
            x,p,t=X,X+V,U
            rate=1
        else:
            speed=j*n*(V-X)
            x,p=j*n*X,j*n*V
            rate=2 if self.kind==Slow else 1
            t=self.red(U*ni if self.kind==Slow else U*self.k2*n,N)
        def jet(h,w):
            # w gives the leading exponent as a power of k, not the jet order.
            return self.red(speed*(w*h-rate*step*self.z*h.derivative(0)),N)
        values={'x':x}
        for key,f in [('P',p),('T',t)]:
            for i in range(9):
                nm=key+str(i)
                values[nm]=f
                f=jet(f,self.jetweight[nm])
        if step!=1:a.delta=step
        prod,val=a.jets(N)
        for idx,name in enumerate(a.jnames):
            q=sum(self.lift(prod((idx,),i))*self.z**i for i in range(N+1))
            assert q==values[name],(name,len(q-values[name]))
        if step==1:
            H=self.z if self.kind==Slow else self.h2*self.z**2
            # Exact Riccati in the normalized coordinates.
            if self.kind==Infinity:
                ric=jet(x,1)-x*x-n*n*self.z**2*(1-H*H)-2*n*H*t*self.z
            else:
                ric=-(jet(x,0)-x*x)*ni**2+1-H*H+2*ni*self.h2*t*self.z
            q=sum(self.lift(a.evaluate(i,chosen=[])['Ric'])*self.z**i for i in range(N+1))
            assert self.red(q-ric,N)==0
        # In the convolution code the jet factors occur just by product.
        # Verify all needed products against ordinary polynomial multiplication.
        terms={}
        for h in a.rows.values():
            for ix,d in h:
                if step==fmpq(1,2) and 2*d>N:continue
                if step==fmpq(3,5) and d:continue
                maxidx=N-(2*d if step==fmpq(1,2) else d)
                terms[ix]=max(terms.get(ix,-1),maxidx)
        count=0
        for ix,depth in terms.items():
            if depth<0:continue
            p=self.unit
            for i in ix:p=self.red(p*values[a.jnames[i]],depth)
            q=sum(self.lift(prod(ix,i))*self.z**i for i in range(depth+1))
            assert q==p
            count+=1
        print('jets, step, depth, products',len(values),step,N,count,flush=True)

def indicial(source):
    a,F=source
    lin,_=spin_ind.base((a,dict(Q=F['Q'],C=F['C'],M=F['M'],C43=F['N'])),('Q','C','M','C43'))
    for name,f in lin.items():
        if name=='Ric':continue
        p=f.subs({spin_ind.X:0,Symbol('I2'):Symbol('W')/spin_ind.n})
        entries={t.as_powers_dict().get(spin_ind.n,0) for t in expand(p).as_ordered_terms()}
        entries2={t.as_powers_dict().get(spin_ind.t,0) for t in expand(p).as_ordered_terms()}
        assert len(entries)==len(entries2)==1
        if name!='Q':
            q=lin['Q'].subs(spin_ind.X,0)
            minor=expand(p.diff(spin_ind.P)*q.diff(spin_ind.Z)-q.diff(spin_ind.P)*p.diff(spin_ind.Z))
            assert minor.free_symbols<={spin_ind.n,spin_ind.t,spin_ind.R,spin_ind.r,spin_ind.g}
        print('spin row scale',name,'n^',entries.pop(),'t^',entries2.pop(),flush=True)
def main():
    a,F=build(True)
    indicial((a,F))
    for kind,cases in [(Infinity,[0,1,2,3]),(Spin,[0,1,2]),(Slow,[1])]:
        for case in cases:
            rows='QCMN'
            if kind==Infinity and case!=3:rows+='AB'
            if kind==Spin and case==2:rows+='A'
            d=4 if kind==Infinity else 3 if kind==Spin else 5
            b=Chart(kind,case,(a,{k:F[k] for k in rows}),d)
            b.blocks()
            b.check_jets()
            if kind==Spin and case==0:
                b.check_jets(fmpq(3,5),2)
                b.check_jets(fmpq(1,2),5)
    print("ALL_INFINITY_LAURENT_CHARTS_CHECKED",flush=True)
if __name__=='__main__':main()
