"""k -> infinity section at x=0,u=1 in the isotropic family."""
from hnormal import *
Q=sp.Rational
class End(Horizon):
 def init(self):
    if not hasattr(self,"F"): self.extend()
    g=self.g
    j,x,v,b,s,z,c,m,y,n,ni=[g[k] for k in 'J x v b s z c m y n ni'.split()]
    mp=dict(v=-j*(v+1),b=j*(b+2),s=j*(s-4))
    self.vars='x v a b s y K'.split()
    self.wt={k:1 for k in self.vars}
    self.ff=ff={}
    for k in self.vars:
        h=self.map(self.field[k],**mp)
        if k in ['b','s']:h=self.red(-j*h)
        if k=='v':h=self.red(j*h)
        ff[k]=h
    R=self.map(self.R,**mp)
    for k,f in {**ff,'R':R}.items():
        p=self.parts(f)
        assert min(p,default=1)>=1
        print(k,[(i,len(h)) for i,h in sorted(p.items())],p.get(1),flush=True)
    self.R=R
    self.M=M=sp.Matrix([[expr(self,self.parts(ff[k]).get(1,self.zero).derivative(self.idx[h]),{'J':sp.I}) for h in self.vars] for k in self.vars])
    self.L=L=sp.Matrix([[expr(self,self.parts(R)[1].derivative(self.idx[h]),{'J':sp.I}) for h in self.vars]])
    print('spec',sp.factor(M.charpoly().as_expr()),'M',M,flush=True)
    V=sp.Matrix.vstack(*[L*M**i for i in range(8)])
    print('rank',V.rank(),'ker',[list(h) for h in V.nullspace()],flush=True)
    for lam,m,W in M.eigenvects():
        if lam.is_Rational:print(lam,m,[(list(h),L*h) for h in W],flush=True)
if __name__=='__main__':
 q=End('u');q.init()
