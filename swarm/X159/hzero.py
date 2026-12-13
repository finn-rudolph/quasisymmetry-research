"""Quadratic H2 normal relations uniform in inverse curvature, at profile d=0."""
from hfull import *
from hproj import combine
from hproj import basis
def run(y0=1,rows=10):
    q=fullnormal(setup(),2,val=0)
    g=q.g
    j,x,n,y,m,c,z,I,B,u,v,b,s=[g[k] for k in 'J x n y m c z I2 b11 u v b s'.split()]
    A=-3*j*v*m*y*B+3*c*y*n*B/10+u*m*y*I**2-3*u*y/10-u
    W=8*(u*z-j*x*c*n)/3
    sol=dict(a=A,K=W)
    h=jets(q,rows,depth=2)
    tab=[q.parts(q.map(f,**sol)) for f in h]
    assert all(not f.get(1) for f in tab)
    # matrix of linear rows in a,W without substitution
    mat=sp.Matrix([[sp.Rational(str(q.cut(f,1).derivative(q.idx[k]))) for k in ('a','K')] for f in h])
    P=sp.eye(len(h))-mat*mat[:2,:].inv()*sp.eye(len(h))[:2,:]
    q2=combine(q,P,[f.get(2,q.zero).subs(dict(y=y0)) for f in tab])
    Z=basis(q,q2)
    print('normal basis count',len(Z),flush=True)
    assert y0==1
    # The exact row v*s*z modulo c*v*z, needed for the rate of decay of z.
    assert not divmod(Z[4]-v*s*z,c*v*z)[1]
    print('uniform row',Z[4],flush=True)
    R=basis(q,[f.subs(dict(c=0,m=0)) for f in Z])
    for h in R:print(h,flush=True)
    for h in [u*u,s*s+4*v*v/7,b*b-2*b*v+11*v*v/7,v*s*z]:
        assert len(basis(q,R+[h]))==len(R)
    return q,Z
if __name__=='__main__':
    try:run(*map(int,sys.argv[1:]))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

