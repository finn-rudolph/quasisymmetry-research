"""The p chart at inverse curvature zero. Retain x^3 K as coordinate."""
from end_basis import *
class Lift(End):
 def lift(self,full=False):
    if not hasattr(self,'field0'):
        self.extend()
        self.field0=self.field
    g=self.g
    j,v,b,s,x,y,a,W,c,L=[g[k] for k in 'J v b s x y a K c m'.split()]
    mp0=dict(v=-j*v,b=j*b,s=j*s)
    N0=fmpq_mpoly(Path(__file__).with_name('n_form.txt').read_text().strip(),self.ctx)
    self.N0=self.map(N0,**mp0)
    self.vars='x v a b s y K'.split()
    ff=self.F if full else self.field0
    if full:self.vars+=['c','m']
    self.wt={k:1 for k in self.vars}
    self.FF=F={}
    for k in self.vars:
        f=self.map(ff[k],**mp0)
        if k=='v':f=self.red(j*f)
        if k in ['b','s']:f=self.red(-j*f)
        F[k]=f
    # W=x^3 K
    F['K']+=3*W*(x-a+b*v)
    if full:
        # delta x=x^2-lambda*x+2*n*c*ell*T/p+n^2 c^2 (1-ell^2)
        # Multiply the correction by 3*x^2*K. Replace c^2/ell using Y.
        n=g['n'];Pi=g['Pi']
        F['K']+=3*x*x*Pi*y*(-2*j*v*c*c+n*c*y*(1-v*v)*(1-L*L))
        rel=n*L*W-x**3*Pi*c*y
        norm=c*c-L*y*(1-v*v)
        assert not divmod(q0:=self.red(self.D(rel,F)-(2*(x-1)+4-x-2*a-4*(a-b*v))*rel),norm)[1],q0
    r=self.Q if full else self.R
    assert r.derivative(self.idx['K'])==-3*x**3/4
    self.R0=self.map(r,**mp0,K=self.zero)-3*W/4
 def point(self,Y=0,t=1,B=2,X=0):
    t=sp.sympify(t)
    if Y==-4:
        S=B*(1-B)
    else:S=-2*B
    return dict(v=t,x=X,a=-sp.Rational(Y,4),b=B,s=S,y=Y,K=0,c=0,m=0)
 def linear(self,pt):
    F=self.FF
    for k,f in F.items():
        assert not sp.expand(expr(self,f,pt)),(k,sp.expand(expr(self,f,pt)))
    for f in [self.R0,self.N0]:assert not sp.expand(expr(self,f,pt)),sp.expand(expr(self,f,pt))
    M=sp.Matrix([[sp.expand(expr(self,f.derivative(self.idx[k]),pt)) for k in self.vars] for f in F.values()])
    LL=sp.Matrix([[sp.expand(expr(self,f.derivative(self.idx[k]),pt)) for k in self.vars] for f in [self.R0,self.N0]])
    A=sp.Matrix.vstack(*[LL*M**i for i in range(len(self.vars))])
    print('point',pt,'\nM',M,'\nL',LL,flush=True)
    print('spec',sp.factor(M.charpoly().as_expr()),'rank',A.rank(),flush=True)
    for lam,m,U in M.eigenvects():
        if lam.is_Rational:
            ker=(M-lam*sp.eye(len(self.vars))).col_join(LL).nullspace()
            gen=((M-lam*sp.eye(len(self.vars)))**m).col_join(A).nullspace()
            print('eig',lam,'m',m,'ker',[list(z) for z in ker],'gen',[list(z) for z in gen] if len(gen)!=len(ker) else '-',flush=True)
 def show(self):
    self.lift()
    for i in [1,2,3]:self.linear(self.point(-4,1,i))
    self.linear(self.point(0,sp.I,0))
    self.linear(self.point(-4,0,0))
if __name__=='__main__':
 q=Lift('u');q.show()
