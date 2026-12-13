"""Second scaling in the T-dominant direction."""
from tpole import *
from testhor import run
class Graded(Pole):
 def initial(self,case=1,N=6):
    wt=[{},dict(x=3,a=1,u=1,z=4,c=4,m=8,b=2,s=3),dict(x=2,a=2,u=1,z=4,c=4,m=8,b=2,s=3)][case]
    self.wt=wt
    g=self.g
    x,u,a,b,s,z=[g[k] for k in 'x u a b s z'.split()]
    B=b-self.parts(self.R)[2]/8
    assert B.derivative(self.idx['b'])==0
    F={k:self.map(self.parts(self.field[k]).get(wt[k]+1,self.zero),b=B) for k in ['x','u','a','z']}
    S=self.D(B,F)+a*B if case==1 else self.D(B,F)
    f=self.map(self.parts(self.field['s'])[4],b=B,s=S)-self.D(S,F)
    print('case',case,'B',B,'F',F,'S',S,'constraint',f,flush=True)
    rows=[]
    for j in range(N+1):
        rows.append(f);f=self.D(f,F)
    for mp in ([dict(a=1),dict(a=0,u=1)] if case==1 else [dict(u=1),dict(u=0,x=1)]):
        print('section',mp,flush=True)
        run([p.subs(mp) for p in rows],[k for k in F if k not in mp])
if __name__=='__main__':
 q=Graded('v')
 q.initial(1)
 q.initial(2)
