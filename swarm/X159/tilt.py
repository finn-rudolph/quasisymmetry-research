"""Signed section after eliminating the separate oscillator direction."""
from section import Lift,expr,sp
from n_end import liftN,split
from flint import fmpq
def boundary(verbose=False):
    q=Lift('u')
    q.extend()
    q.field0=dict(q.field)
    q.lift()
    j,a,b,s,t,y,U,V=(q.g[k] for k in 'J a b s v y u z'.split())
    # V=j*d_+/(Gp^3); only the change to higher jets of the unforced N
    # enters here. In the old chart v=T/p, b=beta/p and s=D beta/p^2.
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        r,raw=split()
    q.field['s']+=j*V/2
    q.field['z']=(-2*a-3*(a-b*t))*V
    with contextlib.redirect_stdout(io.StringIO()):
        n=liftN(q,r,raw['N'])
    n=q.map(n,v=-j*t,b=j*b,s=j*s)
    correction=n-q.N0
    assert not correction.subs(dict(z=0))
    if verbose:print('extra N from changed jets',correction)
    q.vars='y v a b s u z'.split()
    loc=dict(x=0,K=0)
    F=q.FF={k:q.FF[k].subs(loc) for k in q.vars[:-2]}
    lam=a-b*t
    F['s']+=V/2
    F['u']=(2-2*a-3*lam)*U-2*t*V
    F['z']=(-2*a-3*lam)*V
    q.R0=q.R0.subs(loc)+2*U+(8*t-2*b)*V
    q.N0=n.subs(loc)+4*(lam-2)*U/15+(-112*t+32*(a*t-b))*V/15
    q.H0=q.D(q.N0,F)+(2*a+5*lam)*q.N0
    if verbose:
        print('R source',q.R0-q.R0.subs(dict(u=0,z=0)))
        print('N source',q.N0-q.N0.subs(dict(u=0,z=0)))
    return q

def points(q):
    P0,P1,P2,P3,P4,F=[dict(q.point(*args),u=0,z=0) for args in [(0,1,2),(0,sp.I,0),(-4,1,1),(-4,1,2),(-4,1,3),(-4,0,0)]]
    Q=dict(P2,b=sp.Rational(5,3),s=-sp.Rational(10,9),u=sp.Rational(32,27),z=sp.Rational(32,27))
    return dict(P=P0,D=P1,B1=P2,B2=P3,B3=P4,F=F,Q=Q)

def linear(q,pt):
    vs=q.vars
    rows=[q.FF[k] for k in vs]+[q.R0,q.N0,q.H0]
    for h in rows:
        assert not sp.expand(expr(q,h,pt)),(pt,sp.expand(expr(q,h,pt)))
    L=sp.Matrix([[sp.expand(expr(q,h.derivative(q.idx[k]),pt)) for k in vs] for h in rows])
    M=L[:7,:]
    print('point',pt['v'],pt['b'],pt['y'],'spectrum',sp.factor(M.charpoly().as_expr()),flush=True)
    for name,LL in [('R',L[7:8,:]),('N',L[7:9,:]),('H',L[[7,9],:])]:
        K=sp.Matrix.vstack(*[LL*M**i for i in range(7)])
        allow={}
        A=sp.eye(7)
        for z in [z for z in M.eigenvals() if z.is_rational]:
            vectors=(M-A*z).col_join(LL).nullspace()
            if z.is_positive and vectors:allow[z]=[list(v) for v in vectors]
        N=sp.Matrix.hstack(*K.nullspace()) if K.nullspace() else sp.zeros(7,0)
        s=N.T.rref()[1]
        p=(N[s,:].inv()*(M*N)[s,:]).charpoly().as_expr() if s else 1
        print(name,'rank',K.rank(),'allowed',sp.factor(p),'positive',allow,flush=True)
    return L

def curves(q):
    """Check the four t=1 families, angular graph and outgoing lines."""
    y,t,a,b,s,u,z=[q.g[k] for k in q.vars]
    F=q.FF
    for theta in (-1,0,1,fmpq(1,3)):
        b0=2+theta*y/4
        a0=-y/4
        dy=2*(1-a0)*y
        s0=theta*dy/4+(a0-b0)*b0
        V=-y**3/54 if theta==fmpq(1,3) else q.zero
        point=dict(v=q.one,a=a0,b=b0,s=s0,u=V,z=V)
        for h in [q.R0,q.N0,q.H0]+[F[k]-p.derivative(q.idx['y'])*dy for k,p in point.items()]:
            assert not q.map(h,**point),(h,theta)
        assert (s0+4).derivative(q.idx['y']).subs(dict(y=0))==-(q.one+theta)/2
        print('t=1 exact family, theta',theta)
    P=16*(b-2*t)**2-(3*y**2+16*y+32)*t**2+2*(y+4)**2
    S=(y/4-2)*b-t*(y*y/16+y)
    mp=dict(a=-y/4,s=S,u=q.zero,z=q.zero)
    for h in [q.R0,q.N0,q.H0]+[q.D(f,F) for f in [P,a+y/4,s-S,u,z]]:
        assert not divmod(q.map(h,**mp),P)[1]
    for gamma in (1,3):
        point=dict(a=q.one,b=gamma*t,s=(3-3*gamma)*t,y=-4*q.one,u=q.zero,z=q.zero)
        for f in [P,s-S]+[F[k]-point[k].derivative(q.idx['v'])*F['v'] for k in point]:
            assert not q.map(f,**point)
    print('angular graph and both lines PASS')
def main():
    q=boundary(True)
    curves(q)
    for name,pt in points(q).items():
        print(name)
        linear(q,pt)

if __name__=='__main__':
    try:main()
    except Exception:
        import traceback; traceback.print_exc(); raise SystemExit(3)
