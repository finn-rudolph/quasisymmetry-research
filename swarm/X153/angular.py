"""Angular family. Chart rho=p. y=k², z=n c/y."""
from hnormal import *
class Angular(Chart):
 def first(self,N=4):
    self.wt=dict(z=1,c=1,m=2)
    field={k:self.cut(h,1) for k,h in self.field.items()}
    R=self.cut(self.R,1)
    fs=[]
    for j in range(N+1):
        fs.append(R)
        R=self.cut(self.D(R,field),1)
    self.fs=fs
 def test(self):
    g=self.g
    x,a,b,s,z,c,m,v=[g[j] for j in 'x a b s z c m v'.split()]
    pol=(b+2*v)**2-2*(1+v**2)
    def red(f):return divmod(self.map(f,x=self.zero,a=self.zero,s=-2*b,z=self.zero,c=self.zero,m=self.zero),pol)[1]
    for f in self.fs:
        assert not red(f)
        for nm in ('x','a','b','s','z'):
            assert not red(f.derivative(self.idx[nm])).derivative(self.idx['y'])
        C=red(f.derivative(self.idx['c']))
        diff=C-g['I2']*(red(f.derivative(self.idx['b']))-2*red(f.derivative(self.idx['s'])))
        assert not diff
    for t0,b0 in [(fmpq(1,7),fmpq(8,7)),(fmpq(1,7),fmpq(-12,7))]:
        M=sp.Matrix([[expr(self,red(f.derivative(self.idx[j])).subs(dict(v=t0,b=b0))) for j in 'x a b s z'.split()] for f in self.fs])
        assert M[:5,:].det(method="domain-ge")!=0
        print('angular det',t0,b0,M[:5,:].det(method='domain-ge'),flush=True)
    for t0 in [-1,1]:
        M=sp.Matrix([[expr(self,red(f.derivative(self.idx[j])).subs(dict(v=t0,b=0))) for j in 'x v a b s z'.split()] for f in self.fs])
        assert M.rank()==4 and (M*sp.Matrix([-4,-sp.Rational(t0,2),1,0,0,0])).is_zero_matrix and (M*sp.Matrix([0,1,0,-1,2,0])).is_zero_matrix
        names='x v a b s z'.split()
        L=sp.Matrix([[expr(self,red(self.field[k].derivative(self.idx[j])).subs(dict(v=t0,b=0,y=0)))
                      for j in names] for k in names])
        for rate,w in [(0,[-4,-sp.Rational(t0,2),1,0,0,0]),(-2,[0,1,0,-1,2,0])]:
            assert ((L-rate*sp.eye(6))*sp.Matrix(w)).is_zero_matrix
        print('fixed',t0,'rank',M.rank(),'pivots',M.rref()[1],flush=True)
        print('kernel',[list(h) for h in M.nullspace()],flush=True)
if __name__=='__main__':
 q=Angular('u');q.first();q.test()
