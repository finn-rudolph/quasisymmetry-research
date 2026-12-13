"""Exceptional H2 branch d=-3/4. Higher section obstructions."""
from hnormal import *
class Odd(Normal):
 def build(self,N=4,full=False):
    self.prepare(2,N,full)
    D=dict(d=fmpq(-3,4))
    self.field={j:f.subs(D) for j,f in self.field.items()}
    self.R=self.R.subs(D)
 def jets(self,N=9,Y=1):
    F=[f.subs(dict(y=Y)) for f in self.iterate(N)]
    self.Fs=F
    g=self.g
    self.piv='a b s u K'.split()
    self.M=M=self.matrix(F,Y)
    self.V=V=M[:,[0,1,2,3,5]]
    if 'm' in self.cols or 'c' in self.cols:V=V.subs({'m':0})
    self.inv=V[:5,:].inv()
 def solve(self):
    F=self.Fs
    env={k:self.zero for k in self.piv}
    for j in range(1,self.N+1):
        f=[self.parts(self.map(h,**env)).get(j,self.zero) for h in F[:5]]
        for nm,row in zip(self.piv,self.inv.tolist()):
            env[nm]-=sum((h*fmpq(int(c.p),int(c.q)) for h,c in zip(f,row)),self.zero)
    for nm,h in env.items():print(nm,h if len(h)<15 else len(h),flush=True)
    for i,h in enumerate(F):
        f=self.cut(self.map(h,**env),self.N)
        print('rem',i,len(f),f if len(f)<20 else self.parts(f).get(min(self.parts(f))),flush=True)
        if i<5:assert not f
def main(N=4,T=8,Y=1):
    q=Odd()
    q.build(N)
    q.jets(T,Y)
    q.solve()
if __name__=='__main__':main(*map(int,sys.argv[1:]))
