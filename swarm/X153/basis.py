from section import *
from compact import group
from flint import fmpq_mpoly, fmpq_mpoly_ctx
from pathlib import Path
import json

def load(d=3,N=12,wm=0,wc=1):
 f=Path(__file__).with_name(f'R_{d}_{N}_{wm}_{wc}.txt')
 from rounds.R22.strategy.review.rows import parameters
 names='J x c u v a b s z m y n ni d Pi K H'.split()+parameters
 # inspect using generic polynomial context
 ctx=fmpq_mpoly_ctx.get(names)
 rows=[fmpq_mpoly(x,ctx) for x in json.loads(f.read_text())]
 return ctx,names,rows
class Basis:
 def __init__(self,d=3,N=12,wm=0,wc=1,limit=100):
    self.ctx,self.names,rows=load(d,N,wm,wc)
    self.rows=rows[:limit]
    self.idx={s:i for i,s in enumerate(self.names)}
    self.g=dict(zip(self.names,self.ctx.gens()))
    self.table=[f.to_dict() for f in self.rows]
 def proper(self):
    c=self.g['c'];m=self.g['m'];u=self.g['u'];v=self.g['v']
    def adjust(f):
        for r in (2,1):
            # recover c^2 when there is m*(u²+v²) in homogeneous blocks
            pass
    return self
 def rref(self,key,allowed=lambda k:True):
    def kk(mon):
        h={j:int(e) for j,e in zip(self.names,mon)}
        return h
    mons=sorted(set(chain(*(f.keys() for f in self.table))),key=lambda m:(key(kk(m)),m))
    mons=[m for m in mons if allowed(kk(m))]
    M=sy.Matrix([[sy.Rational(int(v.p),int(v.q)) if v else 0 for v in [f.get(m) for m in mons]] for f in self.table])
    T,piv=M.row_join(sy.eye(M.rows)).rref()
    A=T[:,:M.cols]
    self.trans=T[:,M.cols:]
    print('size',A.shape,'rank',sum(i<M.cols for i in piv),flush=True)
    return [self.ctx.from_dict({m:fmpq(int(v.p),int(v.q)) for v,m in zip(row,mons) if v}) for row in A.tolist()]
def amp(k):
    return k['u']+k['v']+k['H']+k['c']
def key(k):
    return (amp(k),k['H']+k['d']*0,(k['m']*2+k['c']),k['H'])
def first(N=12,limit=20):
 q=Basis(3,N,limit=limit)
 def sort(k):
    # cubic: expected h² emerges in second residual, isolate small m terms
    return (amp(k),3*k['H']+k['m']*2+k['c'],k['m'],k['H'])
 vals=q.rref(sort)
 for i,f in enumerate(vals):
    print('---',i,len(f))
    p=group(q,f,c=1,m=2,H=3)
    for j in sorted(p):
        h=p[j]
        if len(h)>20:print('  ',j,len(h));continue
        z=sy.factor(as_sy(q,h))
        if len(str(z))>400:print('  ',j,len(h),str(z)[:90]);continue
        print('  ',j,z)
if __name__=='__main__':
    import sys
    first(*map(int,sys.argv[1:]))
