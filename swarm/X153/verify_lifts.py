"""Exact normal-jet checks for the exclusion of H1 and H2 at large tilt."""
from h2filter import Filter
from h2odd import Odd
from hnormal import *
from copy import copy
Q=sp.Rational
d,H,a,b,s,u,v,w,y,c,L,n,ni,Pi=sp.symbols("d H a b s u v K y c m n ni Pi")
modes=sp.Matrix([a,b,s,u,v,w])
special=[Q(-21,11),Q(-3,8),0,Q(-3,4)]
def frac(x):
    t=Q(x);return fmpq(int(t.p),int(t.q))
def point(q,val=None):
    t=copy(q)
    if val is not None:
        mp={'d':frac(val)}
        t.R=q.R.subs(mp);t.field={k:f.subs(mp) for k,f in q.field.items()}
    return t
def normal(f,N,full):
    q=Normal();q.prepare(f,N,full)
    return q
def span(q,N,piv,zero_w=False):
    mat=q.matrix(list(q.iterate(N)))
    if zero_w:mat=mat.subs({Pi:0});mat[:,5]=sp.zeros(mat.rows,1)
    Z=mat.subs(L,0)[:,piv]
    k=len(piv)
    det=sp.factor(Z[:k,:].det(method='domain-ge'))
    assert det!=0
    inv=Z[:k,:].inv(method='DM')
    assert (mat-Z*inv*mat[:k,:]).applyfunc(sp.expand).is_zero_matrix
    print('fixed span',piv,'det',det,flush=True)
    return Z,inv,mat
def quadratic(q,N,Z,inv):
    Fs=list(q.iterate(N))
    mat=q.matrix(Fs)
    p=len(inv.tolist())
    piv=mat.rref()[1]
    assert Z==mat[:,piv]
    free=sp.Matrix([sp.Symbol(k) if j not in piv else 0 for j,k in enumerate(q.cols)])
    z=-inv*mat[:p,:]*free
    for i,val in zip(piv,z):free[i]=val
    mp={q.base:1,'J':sp.I,**dict(zip(q.cols,free))}
    if q.family==1:mp['z']=Q(1,5)
    rhs=sp.Matrix([sp.expand(expr(q,q.parts(f).get(2,q.zero),mp)) for f in Fs])
    rem=(rhs-Z*inv*rhs[:p,:]).applyfunc(sp.expand)
    print('boundary linear kernel',list(free),flush=True)
    return free,rem,mat,rhs
def h1():
    piv=(0,1,2,3,5);N=7
    Z,inv,M=span(normal(1,1,True),N,piv)
    assert Z==M[:,piv]
    free,rem,_,_=quadratic(normal(1,2,False),N,Z,inv)
    eq=[sp.factor(f.subs(y,1)) for f in rem[5:]]
    print('H1 quadratic',eq,flush=True)
    assert sp.gcd_list(eq)==1
def generic(q):
    F=list(q.iterate(4))
    for p in [1,2]:
        M=q.matrix(F,p)
        det=sp.factor(M[:,:5].det(method='domain-ge'))
        h=Q(245,1327104 if p==1 else 2592)*d**5*(d+12//p)**2*(4*d+3)*(11*d+21)*(16*p*d+195)
        assert sp.cancel(det-h)==0
        z=-M[:,:5].inv(method='DM')*M[:,5]
        g=sp.factor(z[3]**2-z[4]**2)
        assert sp.cancel(g+81*(d+12//p)*(8*d+3)/(2*p**3*d*d*(4*d+3)*(11*d+21)**2))==0
        print('H2 point',p,'det',det,'g',g,flush=True)
def zero_d(q,qf,N,Z,inv):
    free,rem,M,rhs=quadratic(q,N,Z,inv)
    assert list(free)==[-13*u/10,b,s,u,v,0]
    for var in [u,v,b,s]:
        sym=[z for z in [b,s,u,v,H] if z!=var]
        def ideal(eq):
            return sp.groebner([t.subs(var,1) for t in eq],*sym,domain=sp.QQ)
        G=ideal(list(rem)+[u*u-v*v])
        assert list(G)==[1]
    print('d=0 forces g nonzero',flush=True)
    Z,inv,_=span(qf,N,(0,),True)
    assert Z==M[:,[0]]
    rem=(rhs-Z*inv*rhs[:1,:]).applyfunc(sp.expand)
    for var in [b,s,v]:
        G=sp.groebner([t.subs({var:1,u:0}) for t in rem],b,s,v,H,domain=sp.QQ)
        assert list(G)==[1]
    G=sp.groebner([t.subs(u,1) for t in rem],b,s,v,H,domain=sp.QQ)
    for t in [b+s-v,s*v,35*s*s+20*v*v-47,H*(v*v-1)+Q(129,220)]:
        assert G.reduce(t)[1]==0
    print('d=Pi=0 forces two quadratic branches',flush=True)
    f=Filter();f.at_zero(2,True)
    z=sp.Symbol('z')
    P=sp.Poly((z+2)*(z+4)*(z+5)*(z+6)*(z+7)*(z+Q(5,2))*(z+Q(9,2))*(z+Q(11,2))*(z+Q(13,2)),z)
    def apply(r):
        return sum((h*frac(co) for h,co in zip(r.iterate(P.degree()),reversed(P.all_coeffs()))),r.zero).subs({'y':1})
    assert not apply(f)
    t=Filter();t.at_zero(3,False)
    poly=sp.factor(expr(t,apply(t),{'J':sp.I,'b':v-s}))
    print('filtered cubic',poly,flush=True)
    assert sp.rem(poly.subs({u:1,v:0,H:Q(129,220)}),s*s-Q(47,35),s)==Q(6266169,1100)
    assert sp.rem(poly.subs({u:1,s:0,H:Q(-43,99)}),v*v-Q(47,20),v)==Q(225003051,8800)
def h2():
    qf=normal(2,1,True)
    qb=normal(2,2,False);generic(qb)
    for val in special:
        print('H2 d',val,flush=True)
        q=point(qb,val);q1=point(qf,val)
        piv=(0,5) if not val else ((0,1,2,3,4) if val==Q(-3,8) else (0,1,2,3,5))
        N=9 if not val else 6
        Z,inv,M=span(q1,N,piv)
        if not val:
            zero_d(q,q1,N,Z,inv)
        elif val==Q(-3,4):
            odd(q,q1,N,Z,inv,M)
        else:
            _,rem,_,_=quadratic(q,N,Z,inv)
            terms=[sp.factor(t.subs({w:1,v:1})) for t in rem[5:]]
            print('quadratic',terms,flush=True)
            assert sp.gcd_list(terms)==1 or all(t and t.is_number for t in terms)
def odd(q,q1,N,Z,inv,M):
    from odd_check import check_graph,quartic
    from edge_series import verify_edge
    check_graph();quartic(Z,inv)
    verify_edge()
if __name__=='__main__':
    h1();h2()
    print('H1 AND H2 EXCLUSIONS PASS')
