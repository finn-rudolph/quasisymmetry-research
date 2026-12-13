"""The reciprocal chart normal expansion through degree two."""
from gq import *
from hfnormal import normal,jets,matrix
from hproj import combine
from hminus import rank,ratm
from hproj import basis
def full(q,D):
    g=q.g
    a,b,s,u,v,y,z,m,j,n,c,I,B,d,K,P,H=[g[k] for k in 'a b s u v y z m J n c I2 b11 d K Pi H'.split()]
    # gq reused z for f, H for the cubic, K remains w. x denotes L=1/z_old.
    r=q.r.subs(dict(K=0))
    mu=4*u-4-2*a-q.lam
    q.N0=q.h-2*(q.D(r,q.ff)-mu*r)/15
    # S omitted c multiples in the quadratic terms outside L.
    q.R0=(a-2*u)*u-b*v+g['x']*(q.D(r,q.ff)-mu*r)/2
    q.FF=q.ff.copy()
    q.FF.pop('K')
    q.FF['x']=(2-2*u+2*a+2*q.lam-2*j*n*c)*g['x']
    # strip K slot from normal shift by direct implementation
    a0=D*y/12
    s0=-a0*(1+2*a0)
    mp=dict(a=a+a0,b=j*(b+a0),v=-j*v,s=j*(s+s0),d=q.one*D)
    changes=dict(a=a-a0,b=-j*b-a0,s=-j*s-s0,v=j*v)
    mp.update(z=j*z);changes.update(z=-j*z)
    q.cols='a b s u v z H c'.split()
    q.wt={k:1 for k in q.cols}
    def tr(h):return q.cut(q.map(h,**mp),2)
    q.fn={k:tr(q.D(changes[k],q.FF) if k in changes else t) for k,t in q.FF.items()}
    q.rows0=[tr(q.R0),tr(q.N0)]
    for k,h in {**q.fn,'R':q.rows0[0],'N':q.rows0[1]}.items():
        if k in q.cols+['R','N']:assert not q.cut(h,0),(k,q.cut(h,0))
    return q
def init(D):
    # Keep y to all orders. gq.generic normally counts y as small. 
    q=generic(setup(withN=False),2,at_unit=True)
    return full(q,D)
def data(q,count,dim=1):
    h=[f.subs(dict(y=dim)) for f in jets(q,count,depth=2)]
    mat=[[q.cut(f,1).derivative(q.idx[k]) for k in q.cols] for f in h]
    return h,mat
def run(D,count=7):
    q=init(D)
    h,mat=data(q,count)
    P=rank(q,mat)
    M=sp.Matrix([[sp.Rational(str(f.subs(dict(m=0,x=0)))) if i!=7 else 0 for i,f in enumerate(row)] for row in mat])
    print('kernel',[list(v) for v in M[:,:-1].nullspace()])
    g=q.g
    env=dict(m=0,x=0,c=0)
    q2=combine(q,P,[q.parts(f).get(2,q.zero).subs(env) for f in h])
    Z=basis(q,q2)
    print('rank',len(Z))
    for t in Z:print(t if len(t)<23 else len(t))
    if D==0:
        u,v,b,s,z=[g[k] for k in 'u v b s z'.split()]
        assert len(basis(q,Z+[z*z-9*u*u/100,v*v+3*u*u]))==len(Z)
        U=basis(q,[f.subs(dict(u=0,v=0,H=0,z=0)) for f in Z])
        assert len(basis(q,U+[b*b,s*s]))==len(U)
if __name__=='__main__':
    try:run(fmpq(sys.argv[1]),int(sys.argv[2]))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

