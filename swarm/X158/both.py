"""Both cubic harmonics over a nonzero quadratic, on the signed section near P*."""
from boundary import generate, remove, sp, expr, fmpq
import sys

def combine(n):
    G=generate(n)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    def slot(s,i,a0=0):
        if not i:return a0*G.one
        return G.xs[s][i].compose(X,Y,B,V,A,G.C0,W,d,h)
    a=[slot('a',i) for i in range(n+1)]
    x=[slot('x',i) for i in range(n+1)]
    lam=[ai-sum(slot('b',j,2)*slot('v',i-j,1) for j in range(i+1)) for i,ai in enumerate(a)]
    # delta U=(2-x-2a-3 lambda) U, scalar pole rate 8 at P*.
    U=[G.zero]*(n+1)
    U[4]=-G.red[4]/2
    for i in range(5,n+1):
        U[i]=-sum((x[j]+2*a[j]+3*lam[j])*U[i-j] for j in range(1,i+1))/(2*i-8)
    assert not any(f.derivative(G.idx['W']) for f in U)
    G.red=[y+2*u for y,u in zip(G.red,U)]
    S=[f+4*(sum(lam[j]*U[i-j] for j in range(i+1))-2*U[i])/15 for i,f in enumerate(G.NR)]
    # (delta+2a+5 lambda) S = 0, scalar pole rate 10 at P*.
    G.NR=[(2*i-10)*y+sum(((2*a[j]+5*lam[j])*S[i-j] for j in range(1,i+1)),G.zero)
          for i,y in enumerate(S)]
    assert not any(S[:5]) and not any(G.NR[:6])
    G=remove(G)
    assert not G.F[4]
    assert G.F==[f.compose(X,Y,B,V,A,C,G.extra[1],d,h) for f in G.red+G.NR]
    return G,U[4],S[5]

def small(n=11,extra=False):
    G,u,z=combine(n)
    A,B,V=sp.symbols('A B V')
    def basis(mp,vars,powers=(1,1)):
        def convert(f):
            return sp.expand(expr(G,f.subs(mp),dict(A=A,B=B,V=V)))
        pol=[convert(f) for f in G.F]
        T=sp.groebner(pol,*vars,order='grevlex',domain=sp.QQ)
        print('point',mp,'basis',list(map(sp.factor,T)),flush=True)
        for name,F,k in [('U4',u,powers[0]),('S5',z,powers[1])]:
            m=convert(F)
            assert not T.reduce(sp.expand(m**k))[1],(name,k)
            print(name,'power',k,flush=True)
    basis(dict(X=1,Y=0),[A,B,V])
    basis(dict(X=0,Y=0,B=1),[A,V])
    basis(dict(X=0,Y=0,B=0,V=1),[A])
    basis(dict(X=0,Y=0,B=0,V=0),[A],(2,1))
    # Extra check without the common-clock identity, not needed in the proof.
    if extra:basis(dict(X=0,Y=1),[A,B,V],(2,2))
if __name__=='__main__':small(extra='--extra' in sys.argv[1:])
