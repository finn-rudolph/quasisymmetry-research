"""The point p/X=-1/2 and the extra curve on Y=x=0."""
from wide import *
from flint import fmpq
def iso(q):
    pt=dict(q.point(0,1,3,-2),a=1,u=0)
    L=linear(q,pt,show=False)
    M=L[:-2,:]
    R=L[-2:-1,:]
    print('isotropic spec',sp.factor(M.charpoly().as_expr()))
    eig=(M-sp.eye(8)*4).nullspace()
    assert len(eig)==1 and eig[0][5]
    print('Y component',sp.factor((R*eig[0])[0]/eig[0][5]))
    for f in [q.R0,q.N0,*q.FF.values()]:
        assert not f.subs(dict(y=0)).derivative(q.idx['d'])
    # Before specializing d, the kernel inside Y=0 has no small positive modes.
    keep=[0,1,2,3,4,6,7]
    m=M[keep,keep]
    J=sp.Matrix.vstack(*[R[:,keep]*m**i for i in range(7)])
    assert J.rank()==5
    for ev in (-2,6):
        assert J.col_join(m-ev*sp.eye(7)).rank()==6
    print('Y=0, two-dimensional kernel, eigenvalues -2,6')
    print('d=-9/4')
    subs={'d':fmpq(-9,4)}
    q.R0=q.R0.subs(subs)
    q.N0=q.N0.subs(subs)
    q.FF={k:f.subs(subs) for k,f in q.FF.items()}
    linear(q,pt)
    free={2:[('y','Y')],3:[('v','T')]}
    T=Recurrence(q,pt,6,2,free).solve(True)
    y,v=T.g['Y'],T.g['T']
    assert -y**2/3 in T.by[3]
    assert (2045*y**3-8448*v**2)/6570 in T.by[5]
    print('isotropic point PASS')

def extra(q):
    # t=2, normals x,a,b,s,y,W,U. The tangent parameter is t.
    x,t,a,b,s,y,w,U=(q.g[k] for k in q.vars)
    mp=dict(v=2,a=fmpq(2,3),b=fmpq(4,3),s=fmpq(-40,9),K=fmpq(-832,9),x=0,y=0,u=0)
    A=sp.zeros(0,7)
    f=q.R0
    for i in range(8):
        assert not f.subs(mp),(i,f.subs(mp))
        v=sp.Matrix([[sp.Rational(str(f.derivative(q.idx[k]).subs(mp))) for k in q.vars if k!='v']])
        A=A.col_join(v)
        if i<7:f=q.cut(q.D(f,q.FF),1,dict(x=1,y=1,u=1))
    print('extra',A.rank(),A[:6,:6].det(),A[:7,:].det())
    assert A.rank()==7
def main():
    q=wide()
    extra(q)
    iso(q)
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

