"""Independent check of the two uniform projections at d=-3/4.
Use the full vector field (open pullback checked in pullback.py).
Propagate the first and second variations separately. Work in the
unprojected row space. Obtain the auxiliary columns by dividing by y."""
import sympy as sp
from math import comb
from flint import fmpq
from hfull import setup

def rat(b):
    return fmpq(int(b.p),int(b.q))

def matrix(cols):
    # rows are jet indices, columns are all distinct polynomial coefficients
    vs=[]
    for col in cols:
        t=[p.to_dict() for p in col]
        for m in sorted({m for h in t for m in h}):
            vs.append([sp.Rational(str(h.get(m,0))) for h in t])
    return sp.Matrix(vs).T

def check(q):
    g=q.g
    a,b,s,u,v,y,z,x,m,j,n,K,c,I,B=[g[k] for k in 'a b s u v y z x m J n K c I2 b11'.split()]
    ns='a b s u v K c'.split()
    base='y m z x'.split()
    a0=-y/16
    s0=-a0*(1+2*a0)
    sub=dict(d=-3*q.one/4,a=a+a0,b=j*(b+a0),s=j*(s+s0),v=-j*v)
    def shift(f):
        return q.map(f,**sub)
    # Degree 0 and 1 of the derivation in the grading by normals.
    def split(f,low):
        p=[{},{}]
        for key,v0 in shift(f).to_dict().items():
            order=sum(key[q.idx[k]] for k in ns)
            assert order>=low
            if order<=low+1:p[order-low][key]=v0
        return tuple(q.ctx.from_dict(d) for d in p)
    D0={};D1={}
    F=q.FF
    raw=dict(F,a=F['a']+F['y']/16,b=-j*F['b']+F['y']/16,
             v=j*F['v'],s=-j*F['s']-s0.derivative('y')*F['y'])
    assert set(raw)==set(ns+base)
    for k,f in raw.items():
        D0[k],D1[k]=split(f,int(k in ns))
    h=[split(f,1) for f in (q.R0,q.N0)]
    L=[];Q=[]
    for i in range(7):
        for l,r in h:
            L.append(l.subs(dict(y=1)))
            Q.append(r.subs(dict(y=1,z=0,x=0)))
        if i<6:h=[(q.D(l,D0),q.red(q.D(r,D0)+q.D(l,D1))) for l,r in h]
    lin={k:[h.derivative(k) for h in L] for k in ns}
    def restr(f):
        return f.subs(dict(x=0,z=0))
    big=matrix(list(lin.values()))
    small=matrix([[restr(h) for h in col] for col in lin.values()])
    assert (big.rank(),small.rank())==(6,5)
    print('Full and restricted column ranks',big.rank(),small.rank())
    ls=[restr(h) for h in L]
    den=1-12*m*(I**2+3*j*B)/5
    A=-5*q.one/4+m*(I**2-3*j*B)
    V=dict(a=A,b=A+2,s=3*q.one/16+m*(I**2-3*j*B)/4,
           u=q.one,v=q.one,c=q.zero,K=q.zero)
    assert all(not q.map(h,**V) for h in ls)
    assert all(not q.map(h,**dict(V,K=8*z/3)).subs(dict(m=0)) for h in L)
    # Reconstruct the c direction by a rank one update.
    piv=['a','b','s','u','K']
    A0=sp.Matrix([[sp.Rational(str(ls[i].derivative(k).subs(dict(m=0)))) for k in piv] for i in range(5)])
    def apply(mat,vec):
        return [q.red(sum((rat(l)*t for l,t in zip(row,vec)),q.zero)) for row in mat.tolist()]
    col=apply(A0.inv(),[h.derivative('u') for h in ls[:5]])
    rhs=apply(A0.inv(),[-h.derivative('c') for h in ls[:5]])
    assert col[3]==den
    T=rhs[3]
    C=dict(zip(piv,[q.red(den*r-T*b) for r,b in zip(rhs,col)]))
    C.update(c=den,u=T,v=q.zero)
    assert not T.derivative('m') and C['K']==-17*T/144
    assert all(not q.map(h,**C) for h in ls)
    # Extract mixed terms by directional differentiation.
    mix=[q.red(sum((h.derivative(k).derivative(l)*V[k]*C[l] for k in ns for l in ns),q.zero)) for h in Q]
    print('Both response vectors verified in all 14 rows')
    # On the auxiliary graph, divide (We,P,G5) by y before propagating.
    # This makes the limiting matrix constant. Restore y by Leibniz.
    flow=sp.Matrix([[-3,sp.Rational(32,3),0],[0,-4,48],[0,0,-5]])
    test=sp.Matrix([[sp.Rational(-3,4),0,0],[0,sp.Rational(-16,15),0]])
    jet=[sp.Integer(1)]
    aux=[]
    for i in range(7):
        val=sum((comb(i,k)*jet[i-k]*test*flow**k for k in range(i+1)),sp.zeros(2,3))
        aux.append(val[:,1:])
        jet.append(-2*jet[i]+sum(comb(i,k)*jet[k]*jet[i-k] for k in range(i+1))/8)
    P0,G0=sp.Matrix.vstack(*aux).columnspace()
    assert big.row_join(P0).rank()==7
    root=q.red(g['j2']+j*n*n*T/144)
    assert not root.derivative('j2') and not q.map(T,j2=root)
    assert big.row_join(matrix([[q.map(h,j2=root) for h in mix]])).rank()==6
    # Modulo the full linear columns and P0, the cross term at m=0
    # spans exactly one direction, with coefficient a nonzero multiple of T.
    perp=sp.Matrix.hstack(*big.row_join(P0).T.nullspace()).T
    answers=apply(perp,[f.subs(dict(m=0)) for f in mix])
    assert any(answers)
    for h in answers:
        cf,rem=divmod(h,T)
        assert not rem and cf.is_constant()
    print('P0 independent, mixed term projects to nonzero constant column times T')
    joint=small.row_join(matrix([mix])).row_join(P0)
    assert joint.rank()==10 and joint.row_join(G0).rank()==11
    print('Restricted span, adjoining G5 raises rank 10 to 11. PASS')

if __name__=='__main__':
    try:check(setup())
    except Exception:
        import traceback,sys
        traceback.print_exc()
        sys.exit(3)
