from lflow import Flow
from flint import fmpq
class Reduced(Flow):
    def __init__(self,*args,full=False):
        super().__init__(*args)
        self.B=self.df
        self.fac=self.red(self.w**2*self.Q*self.g['e']*3/8)
        assert self.red(self.diff(self.diff(self.B,'A'),'A')/2*self.fac)==self.one
        self.rows0={k:v for k,v in self.allrows(full)}
        self.rel={k:self.shift(v) for k,v in self.rows0.items() if k!='B'}
        self.rel['b']=self.shift(self.D(self.B))
    def shift(self,v):
        q=v
        while q.degrees()[self.idx['A']]>=2:
            t,b=divmod(q,self.a**2)
            q=self.red(q-t*self.fac*self.B)
        return q
def info(r,v,name,ws=None):
    print(name,end=' ');r.stats(v,'m p0 t0 G iG H A')
    for wt in ws or [dict(m=1,H=1,A=2),dict(m=1,p0=1,t0=1,H=1,A=2),dict(H=1,A=2),dict(p0=1,t0=1,G=2,iG=-2,H=1,A=4,m=1)]:
        grp=r.group(v,**wt)
        d=max(grp);z=grp[d]
        print('wt',wt,d,len(z),str(z)[:270])
if __name__=='__main__':
    r=Reduced(full=True)
    for name,v in [('B',r.B),*r.rel.items()]:
        info(r,v,name)
