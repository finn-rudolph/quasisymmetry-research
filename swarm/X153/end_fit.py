"""Fit low-order equations for the ell=x=0 angular locus, y and v changing."""
from end_fast import *
from itertools import combinations_with_replacement
class Sample(Fast):
 def set(self,other=0):
    X,Y,B,V,A,C,W,d,h=self.ctx.gens()
    v=B*(B+Y)/16
    a=-Y**2/16
    cc=-3*Y**2/8-Y*B/8+4*v-5*a
    self.free={1:[('x',self.zero),('y',Y),('s',B)],2:[('v',v),('a',a),('b',cc)],3:[('K',self.zero)]}
 def fit(self,vs,n):
    keys=sum(([c for c in combinations_with_replacement(vs,i)] for i in range(1,n+1)),[])
    pp=[sum((self.product(k,i) for i in range(1,self.N+1)),self.zero) for k in keys]
    mon=sorted({tuple(int(i) for i in m) for h in pp for m in h.to_dict()})
    def sy(c):return sp.Rational(int(c.p),int(c.q)) if c else 0
    dd=[h.to_dict() for h in pp]
    M=sp.Matrix([[sy(t.get(m)) for t in dd] for m in mon])
    null=M.nullspace()
    print('shape',M.shape,'null',len(null),flush=True)
    hs=[sp.Mul(*[sp.Symbol(k) for k in ks]) for ks in keys]
    for r in null[:6]:
        print('relation',sp.factor(sum((h*c for h,c in zip(hs,r)),sp.S.Zero)),flush=True)
if __name__=='__main__':
 q=End('u');q.init()
 S=Sample(q,14);S.set()
 # Series.solve postprocessing assumes C remains free, specialize manually in the wrapper below
 try:S.solve(False)
 except AssertionError:
    assert len(S.rows)==15 and not any(S.rows)
 S.fit(['v','b','s','y'],2)
 S.fit(['v','b','y'],4)
 S.fit(['v','b','s','y'],3)
