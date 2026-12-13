"""Taylor expansion at z=1. Solve a,s from R,R' by implicit function theorem."""
from zjet import *
from collections import defaultdict
class Expand(Tilt):
 def init(self,wc=1,wm=0,wh=1):
    self.modes()
    self.wt=dict(u=1,v=1,c=wc,y=wc,b=1,s=1,a=1,m=wm,H=wh)
    g=self.g
    self.C2=g['c']**2-g['m']*(g['u']**2+g['v']**2)
    assert 2*wc<=wm+2
    self.sol=dict(a=self.zero,s=self.zero)
 def tr(self,f,deg):
    return self.cut(self.red(divmod(f,self.C2)[1]),deg)
 def mul(self,f,g,N):
    h=self.zero
    B=self.parts(g)
    for j,x in self.parts(f).items():
        for k,y in B.items():
            if j+k<=N:h+=x*y
    return self.tr(h,N)
 def diff(self,f,field,N):
    h=self.zero
    for j,F in field.items():
        h+=self.mul(f.derivative(self.idx[j]),F,N)
    return h
 def jets(self,deg=3,N=6):
    rhs=self.field.copy()
    rhs={j:self.tr(f,deg) for j,f in rhs.items()}
    f=self.tr(self.R,deg)
    g=self.g
    section=dict(z=self.one,y=g['c']*g['n'],b=g['H']-g['u']-g['v']+g['m']*(g['I2']**2*g['u']+3*g['b11']*g['v']+g['c']*g['d']*g['n']/12))
    self.inputs=[]
    for i in range(N+1):
        self.inputs.append(self.tr(self.map(f,**section),deg))
        if i<N:f=self.diff(f,rhs,deg)
        print('jet',i,len(self.inputs[-1]),len(f),flush=True)
 def subst(self,f,N):
    t=defaultdict(dict)
    ia,is_=self.idx['a'],self.idx['s']
    for mon,c in f.to_dict().items():
        m=list(mon)
        key=(m[ia],m[is_])
        m[ia]=m[is_]=0
        t[key][tuple(m)]=c
    tot=self.zero
    for (i,j),block in t.items():
        a=self.ctx.from_dict(block)
        for k in range(i):a=self.mul(a,self.sol['a'],N-i+k+1-j)
        for k in range(j):a=self.mul(a,self.sol['s'],N-j+k+1)
        tot+=a
    return self.tr(tot,N)
 def solve(self,deg):
    det=(-15)*(-33)-12*fmpq(105,2)
    for j in range(1,deg+1):
        print("solving",j,flush=True)
        v,w=[self.subst(f,j) for f in self.inputs[:2]]
        self.sol['a']+=(33*v-12*w)/det
        self.sol['s']+=(-105*v/2+15*w)/det
    assert all(not self.subst(f,deg) for f in self.inputs[:2])
    for nm,f in self.sol.items():
        print(nm,[(i,len(h)) for i,h in self.parts(f).items()])
        print(self.parts(f).get(1))
    self.rems=[self.subst(f,deg) for f in self.inputs[2:]]
    for i,r in enumerate(self.rems):
        print('rem',i,[(d,len(h)) for d,h in self.parts(r).items()])
 def row_reduce(self,rs):
    mons=sorted(set(chain(*(f.to_dict().keys() for f in rs))),key=lambda m:(sum(m[self.idx[j]]*w for j,w in self.wt.items()),m[self.idx['m']],m[self.idx['c']],m))
    M=sy.Matrix([[sy.Rational(int(v.p),int(v.q)) if v else 0 for v in [f.get(m) for m in mons]] for f in [r.to_dict() for r in rs]])
    A,piv=M.rref()
    print('size',A.shape,'rank',len(piv),flush=True)
    return [self.ctx.from_dict({m:fmpq(int(v.p),int(v.q)) for v,m in zip(row,mons) if v}) for row in A.tolist() if any(row)]
 def summarize(self,dmax=3):
    for f in self.row_reduce([self.tr(f,dmax) for f in self.rems]):
        print('---',flush=True)
        for j,p in sorted(self.parts(f).items()):
            print('wt',j,'size',len(p))
            for m,h in sorted(self.parts(p,dict(m=1,c=1)).items()):
                if len(h)>70:print(m,len(h));continue
                print(m,sy.factor(as_sy(self,h)),flush=True)

def main(deg=2,N=6,wm=0,wc=1,wh=1):
 v=Expand();v.init(wc,wm,wh)
 v.jets(deg,N)
 v.solve(deg)
 v.summarize(deg)
 return v
if __name__=='__main__':
 import sys
 main(*map(int,sys.argv[1:]))
