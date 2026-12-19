"""Leading angular rows from four general strain equations at a poloidal join.

Symbols are free over Q except the structural relations spelt out in
characteristic.md. D is the commuting angular derivative, lambda a grading.
"""
import sys
import traceback
import sympy as sp


def test():
    c,B,f,delta,H,A,alpha,beta,b0,m,p=sp.symbols("c B f delta H A alpha beta b0 m p")
    y,d,u,e,s,w,h,r=state=sp.symbols("y d u e s w h r")
    D,l,xs,xh=sp.symbols("D l xs xh")
    Ttab={D:0,A:0,delta:alpha*delta-c*H}
    Xtab={D:0}
    def derive(expr,table,prefix):
        return sp.expand(sum(expr.diff(a)*table.setdefault(a,sp.Symbol(prefix+a.name))
                             for a in expr.free_symbols))
    def P(z): return derive(z,Ttab,"T")
    def X(z): return derive(z,Xtab,"X")
    def check(z,label):
        for v in (z if isinstance(z,sp.MatrixBase) else (z,)):
            if sp.expand(v)!=0 and sp.cancel(v)!=0:
                raise ArithmeticError((label,sp.cancel(v)))
    def row3(prefix):
        return sum(sp.Symbol(prefix+u.name)*u for u in (y,d,u))
    # Do not divide by A when propagating the two transverse derivatives.
    def combine(g):
        gx=g.diff(xs)
        gh=g.diff(xh)
        aw=sp.cancel(gx/A)
        ar=sp.cancel((gh-aw)/A)
        assert not aw.as_numer_denom()[1].has(A)
        assert not ar.as_numer_denom()[1].has(A)
        check(gx-A*aw,"Xs")
        check(gh-aw-A*ar,"Xh")
        return sp.expand(g.subs({xs:0,xh:0})+aw*w+ar*r)
    def comm(z):
        return sp.expand(X(P(z))-P(X(z))-b0*P(z)-m*D*z)
    py=alpha*y+beta*d+A*c*H*u
    pu=B*D*y+sp.Symbol("py")*y+sp.Symbol("pd")*d+A**2*p*u
    Ttab.update({y:py,d:e,u:pu,h:0,e:0,s:0})
    Xtab.update({y:c*e+delta*h+row3("j"),d:f*D*u+row3("k"),
                 u:s+c*B*D*d,e:0,s:xs,h:xh})
    Ttab[e]=sp.expand(comm(y)/c)
    Xtab[e]=-comm(d)
    Ttab[s]=comm(u)
    for z in (y,d,u):
        check(comm(z),"initial commutation")
    Ttab[w]=combine(-m*D*h+A*(X(P(s))-b0*P(s)-m*D*s))
    Ttab[r]=-A*m*D*h
    obs=combine(comm(e))
    print("Three commutators and no inverse of A, including Xs and Xh.")
    weight=sp.diag(*(l**a for a in (0,1,1,2,3,5,1,3)))
    def mat(rhs):return sp.Matrix(rhs).jacobian(state).subs(D,l**2)
    M=(weight.inv()*mat([P(z) for z in state])*weight).applyfunc(sp.expand)
    N=(weight[:4,:4].inv()*mat([X(z) for z in state[:4]])*weight).applyfunc(sp.expand)
    C=(mat([obs])*weight).applyfunc(sp.expand)
    def coeff(Z,k):return Z.applyfunc(lambda z:z.coeff(l,k))
    def top(Z,k):
        for item in Z:
            assert all(q.as_powers_dict()[l]<=k for q in sp.Add.make_args(item))
    top(M,1)
    top(N,2)
    top(C,5)
    F=coeff(M,1)[:4,:4]
    R=coeff(N,2)[:,:4]
    J=beta*f/c
    H0=sp.eye(4)
    e3,e4=H0[:,2],H0[:,3]
    R0=sp.Matrix([[0,0,0,c],[0,0,f,0],[0,c*B,0,0],[f*B,0,0,0]])
    check(R-R0,"transverse symbol")
    check(coeff(N,2)[:,4:]-e3*sp.eye(4)[0,:],"X slow forcing")
    check(F**2-A*c*H*B*H0-beta*R/c,"common symbol")
    check(R**2-c*f*B*H0,"normal square")
    check(coeff(M,1)[:4,4:]-A*H*e4*sp.eye(4)[0,:],"P slow forcing")
    check(coeff(M,1)[4:,:],"no leading slow rows")
    V=coeff(M,0)[4,:4]
    I=delta*B
    U=sp.Matrix([[A**2*p,0,I,0],[A*(V[2]-m),A**2*p,0,I],
                 [0,0,0,0],[0,0,-A*m,0]])
    check(coeff(M,0)[4:,:]-sp.Matrix.vstack(V,A*V*R,sp.zeros(2,4)).row_join(U),"slow block")
    check(coeff(C,5)-sp.Matrix([[0,0,0,0,J,H,0,0]]),"leading constraint")
    print("Weights, the two commuting symbols and the leading constraint.")
    # No normal form of the coefficient at the next order is needed.
    W=coeff(M,0)[:4,:4]
    R1=coeff(N,1)[:,:4]
    C4=coeff(C,4)[:,:4]
    Y=F*R1-R1*F+W*R-R*W-e3*V-R.applyfunc(P)-m*H0
    check(e4*C4-Y,"commutator obstruction")
    L=C4*F+J*V+A*H*V*R
    S=P(c*f*B)/(2*c*f*B)
    for i in range(4):
        check((L*F**i*e4)[0]+sp.trace((m*H0+S*R)*F**(i+1)),"trace identity")
    check(L+4*sp.Matrix([[0,f*B*S*beta+m*A*c*H*B,f*B*S*A*c*H+m*J,0]]),"old row")
    print("Trace identity and agreement with the old row, for arbitrary lower coefficients.")
    # Characteristic polynomial, cyclic vector and slow cancellation.
    Delta=beta*J-A**2*c**2*H**2*B
    v=sp.Matrix([0,A**2*c*H**2,-A*beta*H,0])
    check(F*v+Delta*A*H*e4,"slow lift")
    check(A*H*(R*v+Delta*e3)+J*v,"slow relation")
    x=sp.Symbol("x")
    check(F.charpoly(x).as_expr()-(x**2-A*c*H*B)**2+beta**2*f*B/c,"roots")
    Q=sp.Matrix.hstack(*(F**i*e4 for i in range(4)))
    print("Cyclic vector determinant",sp.factor(Q.det()))
    assert sp.factor(Q.det()) in [B*beta**2,-B*beta**2]
    print("PASS. No subleading geometry entered the characteristic calculation.")


if __name__=="__main__":
    try:
        test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Leading-obstruction calculation unfinished.")
        sys.exit(3)
