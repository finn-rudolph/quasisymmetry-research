"""Magnetic return, signed areas and local Cartesian curl.
No row generators imported. All tests are over the rationals.
"""
import traceback
import sys
import sympy as sp

k,L,n,p,I,Y,s,pp,u,v=sp.symbols('k L n p I Y s pp u v')
a,b,c,d,aa,bb=sp.symbols('a b c d aa bb')
J=sp.Matrix([[0,-1],[1,0]])
E=sp.Matrix([[1/k,0],[k*s,k]])
q=sp.Matrix([u,v])
C=sp.Matrix([[-p,-I-Y],[I-Y,p]])


def rot(A):
    return A[1,0]-A[0,1]


def angle(h):
    return u*h.diff(v)-v*h.diff(u)


def algebra():
    M=sp.Matrix([[a,b],[c,d]])
    assert sp.expand(rot(M*C-C*M)-2*(Y*(a-d)-p*(b+c)))==0
    x,y=-s,1/k**2
    rate={k:k*L,s:-n*(1+s*s)-2*Y/k**2+n/k**4}
    D=lambda f: sum(f.diff(j)*w for j,w in rate.items())
    t=p.subs(p,L-n*s)
    dx,dy=D(x)-n*(1+x*x-y*y),D(y)-2*n*x*y
    assert sp.cancel(dx-2*Y/k**2)==0 and sp.cancel(dy+2*t/k**2)==0
    A=E*J
    dA=M*A
    H=A.T*A
    dH=dA.T*A+A.T*dA
    vx=sp.cancel((dH[0,1]-x*dH[0,0])/H[0,0])
    vy=sp.cancel(y*(a+d-dH[0,0]/H[0,0]))
    assert vx==-(b+c)/k**2 and vy==(a-d)/k**2
    assert sp.cancel(-(vx*dy-vy*dx)/y**2-rot(M*C-C*M).subs(p,t))==0
    print("Signed area equals the transverse commutator on every first metric.")


def first():
    """Compare the differential of circulation to the unrestricted disk curl.
    Track the correction before the first pairing is imposed.
    """
    ex=sp.symbols('x2 x1 x0 y0 t2 t1 t0')
    rates=dict(zip(ex,sp.symbols('dx2 dx1 dx0 dy0 dt2 dt1 dt0')))
    rates.update({k:k*L,s:-n*(1+s*s)-2*Y/k**2+n/k**4})
    D=lambda f: sum(f.diff(j)*w for j,w in rates.items())
    op=lambda f:D(f)+n*angle(f)
    x2,x1,x0,y0,t2,t1,t0=ex
    x=x2*u*u+x1*u*v+x0*v*v
    z=sp.Matrix([x,y0*u*u+(-1-2*x2)*u*v-x1*v*v/2])
    t=t2*u*u+t1*u*v+t0*v*v
    assert sp.expand(sp.trace(z.jacobian(q))+u)==0
    tau=I+Y-n/k**2
    M=E*z.jacobian(q)*E.inv()
    C0=C.subs(p,L-n*s)
    V1=E*q
    V2=E*z
    W1=C0*V1
    W2=V2.applyfunc(op)+tau*J*V2+sp.Matrix([k*t,0])
    assert (V1.applyfunc(op)+tau*J*V1-W1).applyfunc(sp.cancel)==sp.zeros(2,1)
    H=aa*u+bb*v
    target=q*(H-2*pp*v/n)-2*u*I*J*q
    pair=V2.jacobian(q).T*W1-u*sp.Matrix([t.diff(u),t.diff(v)])+E.T*W2-target
    curl=pair[1].diff(u)-pair[0].diff(v)
    # First strength correction, sphere, hyperbolic, exact derivative, source.
    geometric=(2*I*u+2*k*W1[1]+rot(M*C0-C0*M)+op(rot(M))-2*pp*u/n+angle(H))
    diff=sp.factor(geometric-curl)
    first=E.T*W1+sp.Matrix([t.diff(u),t.diff(v)])-I*J*q
    assert sp.cancel(diff-2*first[1])==0
    print("Off the first pairing, correction is twice its v component.")
    tsol=sp.Poly(-V1.dot(W1)/2,u,v)
    forced={key:tsol.nth(2-j,j) for j,key in enumerate((t2,t1,t0))}
    assert first.subs(forced).applyfunc(sp.cancel)==sp.zeros(2,1)
    diff=sp.cancel(diff.subs(forced))
    assert diff==0
    print("Pointwise circulation equation equals the disk curl at degree one.")
    # Check spherical variation after integrating a total derivative.
    binormal=k*(s*u+v)
    assert sp.cancel(k*W1[1]-op(k*binormal)-(tau*u-k*k*L*(s*u+v)))==0
    print("Integrated spherical contribution by parts verified.")


def higher():
    j=sp.Symbol('j')
    # A homogeneous degree j+1 correction f u^(j+1) L.
    f,df=sp.symbols('f df')
    M=sp.Matrix([[0,0],[(j+1)*k*f,0]])
    g=rot(M)
    delta=sp.expand(rot(M*C-C*M)+g.diff(f)*df+g.diff(k)*k*L-n*j*g*v/u)
    assert sp.cancel(delta.subs(p,L-n*s)
                     -(j+1)*k*(df+(2*n*s-L)*f-j*n*f*v/u))==0
    print("Terminal displacement response at arbitrary degree verified.")
    for m in range(1,5):
        h=sp.expand(aa*sp.re((u+sp.I*v)**m).xreplace({sp.re(u):u,sp.im(u):0,
            sp.re(v):v,sp.im(v):0})+bb*sp.im((u+sp.I*v)**m).xreplace({
            sp.re(u):u,sp.im(u):0,sp.re(v):v,sp.im(v):0}))
        h=sp.Poly(h,u,v).as_expr()
        d1=sp.Poly(angle(h),u,v).coeff_monomial(u**(m-1)*v)
        assert d1==-m**2*aa
        for t in (m,m+2):
            h2=h*(u*u+v*v)**((t-m)//2)
            assert sp.Poly(angle(h2),u,v).coeff_monomial(u**(t-1)*v)==d1
            g0=sp.cancel(g.subs({j:t,f:d1/(t*(t+1)*n*k)}))
            assert sp.cancel(g0-d1/(t*n))==0
        print("mode",m,"coefficient",d1)
    A,P,R,S=sp.symbols('A P R S')
    matrix=J-A*sp.Matrix([[P+R,-S],[-S,P-R]])/2
    assert sp.expand(matrix.det()-1-A*A*(P*P-R*R-S*S)/4)==0
    print("One-mode determinant",sp.expand(matrix.det()))
    print("PASS.")


if __name__=="__main__":
    try:
        algebra()
        first()
        higher()
    except Exception:
        traceback.print_exc()
        print("FAIL. Circulation test incomplete.")
        sys.exit(3)
