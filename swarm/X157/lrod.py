"""Disk recurrence restricted to a Kirchhoff arc in the constant E case."""
from disk import Disk
from flint import fmpq
from collections import defaultdict
class Rod(Disk):
    def make_H(self):
        super().make_H()
        w,n,x,H,c,I,P,E=self.get('K r p0 H c I P E')
        self.y=(H+c*n)/2
        self.x2=E-w/4-self.y**2
        self.der.update(p0=c*n*self.y-w/4,t0=-c*n*x,s=-1-2*n*self.y)
        self.u=x
        self.tau=I+self.y
        self.h=self.one
        self.H[2]=self.x**2/2
        self.H[3]=self.g['a']*self.x**3/6
        for d in range(4,self.top+2):
            if d<self.top+1:self.H[d]=self.g[f'H{d}0']*self.x**d
        self.xred=True
        assert not self.red(self.D(x*x-self.x2))
    def red(self,v):
        v=super().red(v)
        if getattr(self,'xred',False) and v:
            if v.degrees()[self.idx['t0']]>0:v=super().red(v.compose(*[self.y if k=='t0' else g for k,g in self.g.items()]))
            x=self.g['p0']
            while v.degrees()[self.idx['p0']]>=2:
                t,b=divmod(v,x*x)
                v=super().red(t*self.x2+b)
        return v
    def __init__(self,top=5):
        super().__init__('L',top,'H c E ic')
def run(top=5):
    r=Rod(top)
    for i in range(2,top+1):
        r.step(i)
        print(i,'fder',len(r.der[f'f{i}']),flush=True)
        for j in range(1,i):
            z=r.rows[i,j]
            print('row',i,j,len(z),'max terms',[(n,int(d)) for n,d in zip(r.names,z.degrees()) if d>0],flush=True)
    return r
if __name__=='__main__':
    import sys
    run(*map(int,sys.argv[1:]))
