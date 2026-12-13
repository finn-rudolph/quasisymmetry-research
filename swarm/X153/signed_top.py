"""Top signed rows over generic k, on G algebraic, p large, X unscaled."""
from n_face import *
from flint import fmpq_mpoly
class Signed:
 def make(self,r,F):
    self.names='x g Z d R0 R1 R2 R3 R4 R5 q0 q1 q2 q3 q4 q5'.split()
    self.ctx=fmpq_mpoly_ctx.get(self.names)
    self.g=g=dict(zip(self.names,self.ctx.gens()))
    self.zero,self.one=self.ctx.constant(0),self.ctx.constant(1)
    self.idx={k:i for i,k in enumerate(self.names)}
    self.F={}
    wt=dict(x=1,**{f'R{i}':1+i for i in range(9)},**{f'q{i}':i-1 for i in range(9)})
    for k,top in [('Q',2),('C',3),('M',4),('N',5)]:
        h=group(r,F[k],**wt)
        assert max(h)==top
        f=h[top]
        print('first',k,len(f),[(n,i) for n,i in zip(r.names,f.degrees()) if i>0],flush=True)
        # q jet scaled by k², normalize with J for C
        K=r.g['k']**2
        J=r.g['J']
        h=f.compose(*(r.g[n]*K if n.startswith('q') and n[1:].isdigit() else r.g[n] for n in r.names))
        if k=='C':h*=-J
        if k!='M':h*=r.g['ki']**2
        h=divmod(divmod(h,J*J+1)[1],r.g['k']*r.g['ki']-1)[1]
        h=h.compose(*(2+2*r.g['b02']-4*r.g['b20']-r.g['pp'] if n=='pp' else r.g[n] for n in r.names))
        # pp now denotes d
        K0=r.g['I2']**2-3*J*r.g['b11']
        h=divmod(h,K0-K*r.g['c12'])[1] if False else h
        print('scaled',k,[(n,i) for n,i in zip(r.names,h.degrees()) if i>0],flush=True)
        print('h',k,len(h),h if len(h)<55 else '-',flush=True)
        self.F[k]=h
def top():
 a,F=build()
 r,H=signed(a,F)
 t=Signed()
 t.make(r,H)
 return r,t
if __name__=='__main__':top()
