"""Degenerate point T=1,p=x=a=b=s=0, principal weights."""
from hnormal import *
class Pole(Chart):
 def make(self):
    self.wt=dict(x=1,u=1,a=1,b=2,s=3,c=2,z=2,m=4)
 def show0(self):
    self.make()
    for j,h in {**self.field,'R':self.R}.items():
        d=self.parts(h)
        print(j,'at',min(d,default=0),'target',self.wt.get(j,0)+1,flush=True)
        for w,h in sorted(d.items())[:2]:
            print(w,h if len(h)<24 else len(h),flush=True)
if __name__=='__main__':
    q=Pole('v');q.show0()
def init_form(N=6):
    from testhor import run
    q=Pole('v');q.make()
    p=q.parts
    R=p(q.R)[2];g=q.g
    b=g['b']-R/8
    F={j:q.map(p(q.field[j])[q.wt[j]+1],b=b) for j in ['x','u','a','z']}
    rows=[]
    f=p(q.field['s'])[2]
    for j in range(N+1):
        rows.append(f)
        print(j,len(f),f if len(f)<8 else '-',flush=True)
        f=q.D(f,F)
    for h in [dict(x=1),dict(x=0,u=1),dict(x=0,u=0,a=1),dict(x=0,u=0,a=0,z=1)]:
        v=[k for k in ['x','u','a','z'] if k not in h]
        if not v:continue
        print(h,flush=True)
        run([f.subs(h) for f in rows],v)
if __name__=='__main__':init_form()
