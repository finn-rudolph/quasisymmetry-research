"""Classify negative invariant curves on the reciprocal section."""
from hinv import *
from hfseries import setup
from hfbase import basis
def solve(N,verbose=True):
    q=setup(reciprocal())
    free={2:[('u','X'),('v','V')],4:[('b','B'),('y','Y')],6:[('z','U')],7:[('b','J')]}
    T=Recurrence(q,point(q),N,sp.Rational(-1,2),free,names='X V Y B J U d h')
    T.solve(verbose)
    return T
def run(N):
    T=solve(N,True)
    X,V,Y,B,J,U,d,h=T.ctx.gens()
    assert T.rows[0]==V**2-3*X**2
    basis(T,dict(X=0,V=0,Y=0),expected='U^2,J^2,B*J,B^2')
    basis(T,dict(X=0,V=0,Y=1),expected='U^2,B*J,144*B^2+d^2,J*d^2,B*U*d+6*J^2,J^2*U,J^3,U*d^3')
    basis(T,dict(X=1),timeout=18,expected='1')
if __name__=='__main__':
    try:run(int(sys.argv[1]))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

