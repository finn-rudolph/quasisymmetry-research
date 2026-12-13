"""Series of invariant boundary curves at the singular point of H2."""
from h2odd import *
class Edge(Odd):
 def start(self,limit=16):
    self.build(12,False)
    self.limit=limit
    self.vars='a b s u v y'.split()
    self.wt={k:1 for k in self.vars}
    g=self.g
    def shift(f):return self.map(f,y=g['y']+16,K=self.zero)
    F=[shift(self.field[k]) for k in self.vars]
    R=shift(self.R)
    assert all(not self.parts(f).get(0) for f in F+[R])
    self.P=sp.Matrix([[expr(self,self.parts(f)[1].derivative(self.idx[k])) for k in self.vars] for f in F])
    self.Lin=sp.Matrix([[expr(self,self.parts(R)[1].derivative(self.idx[k])) for k in self.vars]])
    assert self.P.eigenvals()=={sp.Rational(r,2):1 for r in [-6,-3,-2,0,3,4]}
    assert {lam for lam,m,V in self.P.eigenvects() if any(self.Lin*V[0])}=={-3,0,sp.Rational(3,2)}
    self.rems={}
    print('linear',self.P,'R',self.Lin,flush=True)
    self.wt=dict(c=1)
    A,B,W,t=[g[k] for k in 'z x m c'.split()]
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
        M=self.P+sp.eye(6)*sp.Rational(i,2)
        if i in (2,3,6):
            free=[{'v':1},{'s':1},{'u':1,'v':-1}][[2,3,6].index(i)]
            eq=[free.get(k,0) for k in self.vars]
            M=M.col_join(sp.Matrix([eq]))
            rhs.append({2:A,3:B,6:W}[i])
        ind=M.T.rref()[1]
        X=M[ind,:].inv()
        def dot(co,V):
            return sum((fmpq(int(x.p),int(x.q))*h for x,h in zip(co,V)),self.zero)
        result=[dot(row,[rhs[j] for j in ind]) for row in X.tolist()]
        for row,h in zip(M.tolist(),rhs):assert dot(row,result)==h
        for k,h in zip(self.vars,result):sol[k]+=h*t**i
        rem=val(R)
        self.rems[i]=rem
        if rem:print('res',i,rem,flush=True)
    return sol
if __name__=='__main__':
 import sys
 q=Edge();q.start(int(sys.argv[1]))
def verify_edge():
    q=Edge();q.start(10)
    A,B,W,H=[sp.Symbol(k) for k in 'z x m H'.split()]
    h={i:expr(q,f) for i,f in q.rems.items()}
    assert h[5]==sp.Rational(421,20)*A*B
    assert h[6]==-24*B**2-192*A**3-sp.Rational(68,3)*W
    assert h[9].subs(A,0)==-sp.Rational(763,36)*B*W
    m={A:1,B:0,W:sp.Rational(-144,17)}
    s=[h[i].subs(m) for i in (8,10)]
    assert sp.gcd_list(s)==1
    print('singular H2 edge linear equations in h',s,flush=True)
