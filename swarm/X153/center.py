"""Linearization at the center family in the isotropic k=0 chart."""
from iso_x0 import *
class Center(Chart):
 def init(self):
    g=self.g
    j,x,v,b,s,z,c,m,y,n,ni=[g[k] for k in 'J x v b s z c m y n ni'.split()]
    self.vars='x v a b s y z m'.split()
    mp=dict(v=-j*(v+1),b=j*(b+2+2*z),s=j*(s-4*(1+z)**2),x=x-z,z=j*z,c=ni*y*j*z)
    self.wt={k:1 for k in self.vars[:6]}
    self.ff=ff={}
    for k in self.vars:
        h=self.map(self.field[k],**mp)
        if k in ['z','b','s']:h=self.red(-j*h)
        if k=='v':h=self.red(j*h)
        ff[k]=h
    ff['x']+=ff['z'];ff['b']-=2*ff['z'];ff['s']+=8*(1+z)*ff['z']
    R=self.map(self.R,**mp)
    for k,f in {**ff,'R':R}.items():
        p=self.parts(f)
        assert min(p,default=1)>=1
    self.R=R
    self.M=M=sp.Matrix([[expr(self,self.parts(ff[k]).get(1,self.zero).derivative(self.idx[h]),{'J':sp.I}) for h in self.vars[:6]] for k in self.vars[:6]])
    self.L=L=sp.Matrix([[expr(self,self.parts(R)[1].derivative(self.idx[h]),{'J':sp.I}) for h in self.vars[:6]]])
    print('spec',sp.factor(M.charpoly().as_expr()),flush=True)
    for i,h in enumerate(M.tolist()):print('row',i,h,flush=True)
    print('L',L,flush=True)
if __name__=='__main__':Center('u').init()
