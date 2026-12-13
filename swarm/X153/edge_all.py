"""Series of invariant boundary curves at the singular point of H2."""
from h2odd import *
class Edge(Odd):
 def start(self,limit=16):
    self.build(12,False)
    self.limit=limit
    self.vars='a b s u v y K'.split()
    self.wt={k:1 for k in self.vars}
    g=self.g
    val={k:g[k] for k in self.vars}
    self.P=sp.Matrix([[sp.Rational(int(c.p),int(c.q)) for c in row] for row in []])
    def shift(f):return self.map(f,y=g['y']+16)
    F=[shift(self.field[k]) for k in self.vars]
    R=shift(self.R)
    assert all(not self.parts(f).get(0) for f in F+[R])
    self.P=sp.Matrix([[expr(self,self.parts(f)[1].derivative(self.idx[k])) for k in self.vars] for f in F])
    self.Lin=sp.Matrix([[expr(self,self.parts(R)[1].derivative(self.idx[k])) for k in self.vars]])
    print('linear',self.P,'R',self.Lin,flush=True)
    self.wt=dict(c=1)
    A,B,W,t,C=[g[k] for k in 'z x m c d'.split()]
    sol={k:self.zero for k in self.vars}
    for i in range(1,limit+1):
        def val(f):
            # truncate each partial product first
            parts={}
            for mon,C in f.to_dict().items():
                num=self.ctx.constant(C)
                for k,p in zip(self.names,mon):
                    if p:num=self.cut(num*sol.get(k,g[k])**int(p),i)
                for m,r in num.to_dict().items():
                    if m[self.idx['c']]==i:parts[m]=parts.get(m,0)+r
            return self.ctx.from_dict(parts)//(t**i)
        rhs=[-val(f) for f in F]
        M=self.P+sp.eye(7)*sp.Rational(i,2)
        W0=M.copy()
        if i in (2,3,6):
            free=[{'v':1},{'s':1},{'u':1,'v':-1}][[2,3,6].index(i)]
            eq=[free.get(k,0) for k in self.vars]
            M=M.col_join(sp.Matrix([eq]))
            rhs.append({2:A,3:B,6:W}[i])
            if i==6:
                M=M.col_join(sp.Matrix([[0]*6+[1]]));rhs.append(C)
        ind=M.T.rref()[1]
        X=M[ind,:].inv()
        def dot(co,V):
            return sum((fmpq(int(x.p),int(x.q))*h for x,h in zip(co,V)),self.zero)
        result=[dot(row,[rhs[j] for j in ind]) for row in X.tolist()]
        for row,h in zip(M.tolist(),rhs):assert dot(row,result)==h
        for k,h in zip(self.vars,result):sol[k]+=h*t**i
        rem=val(R)
        if rem:print('res',i,rem,flush=True)
    return sol
if __name__=='__main__':
 import sys
 q=Edge();q.start(int(sys.argv[1]))
