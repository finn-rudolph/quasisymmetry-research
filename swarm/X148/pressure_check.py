"""Internal identities and indicative eigenvalue for the strong pressure branch."""
import sys
import sympy as s


def check(expression):
    for val in list(expression) if isinstance(expression, s.MatrixBase) else [expression]:
        assert s.cancel(val) == 0, s.cancel(val)


def spectral_identities():
    j, n, r = s.symbols("j n r", nonzero=True, real=True)
    H, amp, ps, pr, e = (s.Function(name)(r) for name in ("H", "A", "p_s", "p_r", "e"))
    dot = lambda f: r * s.diff(f, r)
    lam = dot(amp) / amp
    z = s.Matrix([H/r, s.I*dot(H)/(j*r)])
    v = s.I/j*(2*H - n/j*dot(H) - r*ps)
    J = s.Matrix([[0, -1], [1, 0]])
    C = j*(j-2*n)/n**2
    trace = s.I*n*v + r*z[0]+e
    check(dot(r*z[0])/r+s.I*j*z[1])
    check(trace-e-(n/j)**2*(dot(H)+C*H)-n/j*r*ps)
    bulk = s.Matrix([s.diff(v,r),s.I*j/r*v])+s.I*n*z+2*J*z
    bulk += s.Matrix([lam/r*trace/(s.I*n), 0])-s.Matrix([pr,ps])
    check(bulk[1])
    scalar = -dot(amp*dot(H))+amp*(j**2-C*lam)*H
    scalar -= amp*j**2/(s.I*n)*r*pr+j/n*dot(amp*r*ps)
    scalar -= amp*lam*(j/n)**2*e
    check(bulk[0]*r*amp*j**2/(s.I*n)-scalar)
    W=dot(H)-H+r/2
    check(dot(W)+(1+lam)*W-r-(dot(dot(H))+lam*dot(H)-(1+lam)*H+lam*r/2))
    W=dot(H)+3*H
    check(dot(W)-(3-lam)*W+8*H-(dot(dot(H))+lam*dot(H)-(1-3*lam)*H))
    print("Exact modal reduction, inhomogeneous radial signs, two exceptional W identities passed")


def geometry():
    # First derivative directly in the frame rotating by t, at arbitrary time and label.
    x,y,a,b,z,zt,e,u = s.symbols("x y a b z zt e u")
    A = s.Matrix(2,2,s.symbols("A:4"))
    Y = s.Matrix([a,b])
    RY = s.Matrix(s.symbols("T:2"))
    label = s.Matrix([x,y])
    J = s.Matrix([[0,-1],[1,0]])
    Zgrad = s.Matrix(s.symbols("Z:2"))
    pos = label+u*Y
    D = J*pos+u*RY  # O(u^3) omitted
    L = 1+u**2*(e+zt)   # e = (Rot(t)y)_1
    gradU = s.eye(2)+u*A
    h = u*D.dot(D)+L**2
    bnum = gradU.T*D+u*L*Zgrad
    det = (gradU.row_join(D)).col_join((u**2*Zgrad.T).row_join(s.Matrix([L]))).det()
    F1 = h.expand().coeff(u,2)/2
    check(F1 - e - zt - (J*label).dot(RY)-label.dot(Y))
    check((det-h).expand().coeff(u,1)-A.trace()+label.dot(label))
    vgrad = Zgrad+J.T*Y+A.T*J*label
    check(bnum.diff(u).subs(u,0)-vgrad-RY-2*J*Y)
    print("Exact seed strength, volume and covector variations passed (time means explicit)")


def pressure():
    a,p,da,S,u,F=s.symbols("a p da S u F")
    h=1+2*u*F
    c=2*da/(a*(1+2*u*S))
    check(a*a/h*(-u*c*(F-S)-da/a)+a*da/(1+2*u*S))
    m,ep,bs,avg,alpha=s.symbols("m ep b B alpha")
    current=m*ep**2*avg
    phi=m*ep**2*bs-current*alpha
    theta=alpha+m*phi
    check((1-m*current)*phi+current*theta-m*ep**2*bs)
    check(theta-(1-(m*ep)**2*avg)*alpha-(m*ep)**2*bs)
    print("Exact force balance and Boozer tangential density identities passed")


def off_shell():
    # Generic polynomial deformation in three label coordinates, no equilibrium identities.
    r,l,t,delta=s.symbols("r l t delta")
    labels=[r,l,t]
    m, ep = s.Integer(3), s.Rational(2,7)
    u=m**2*ep**2
    T=lambda g:s.diff(g,t)/m
    X=s.Matrix([r+2*l+t+r*t-l**2,l+3*t+r*l+t**2,r+t-2*l+t*l+r**2])
    Y=s.Matrix([t+2*l**2+r*r,l*t-r*l+1,r*t-l+t*t])
    at={r:s.Rational(2,5),l:s.Rational(-1,3),t:s.Rational(1,7)}
    val=lambda g:g.subs(at)
    def fields(x):
        B=x.jacobian(labels)
        V=B[:,2]
        h=V.dot(V)
        cov=B[:,:2].T*V/(m*ep**2*h)
        return h,cov,B.det()/h
    V=X.diff(t)
    h,b,dens=fields(X)
    W=X.jacobian(labels[:2])-m*ep**2*V*b.T
    g=W.T*W/(ep**2*h)
    a=X.jacobian(labels).inv()*Y
    eta=a[:2,0]
    v=a[2]/(m*ep**2)+b.dot(eta)
    D=lambda i,f:s.diff(f,labels[i])-u*b[i]*T(f)
    h1,b1,dens1=fields(X+delta*Y)
    du=lambda f:val(f).diff(delta).subs(delta,0)
    for i in range(2):
        check(du(b1[i])-val(D(i,v)+(g*T(eta))[i]+u*v*T(b[i])
                         +sum((D(j,b[i])-D(i,b[j]))*eta[j] for j in range(2))))
    check(du(h1)/(2*u)-val(h*T(v)+v*T(h)/2+
                          sum((D(i,h)/(2*u)-h*T(b[i]))*eta[i] for i in range(2))))
    check(du(dens1)/val(dens)+val(u*T(v)-u*v*T(dens)/dens-
                 sum(D(i,eta[i])+(D(i,dens)/dens+u*T(b[i]))*eta[i] for i in range(2))))
    # The norm factors in kG cancel: kG=2 det(V,Xr,Xs) (w cross V).Tw/(ep^2 h^2 H).
    w=W[:,1]/ep
    H=w.dot(w)
    tang=w.dot(X.diff(r))/(ep*H)
    kG=2*dens*w.cross(V).dot(T(w))/(ep**2*h*H)
    check(val(b[1].diff(r)-b[0].diff(l)-u*(b[0]*T(b[1])-b[1]*T(b[0]))-H*T(tang)/h+kG))
    check(val(h.diff(r)/(2*u)-T(h*b[0])+V.diff(t).dot(X.diff(r))/u))
    print("Exact off-shell variations and collar identities passed on a rational polynomial jet")


def diagnostic():
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    import numpy as np
    def integrate(g):
        def fun(x,y):
            lam=g/(1+np.exp(-2*(x+40)))
            H,V,W=y
            return V, -lam*V+(1-3*lam)*H, np.exp(x)-(1+lam)*W
        y0=np.exp(-56)
        sol=solve_ivp(fun,(-56.,0.),[y0,y0,y0/2],method="DOP853",
                      rtol=5e-13,atol=1e-40,max_step=.05,dense_output=False)
        if not sol.success:
            print(sol.message)
            sys.exit(3)
        return sol.y
    f=lambda g: np.array([3,1,0])@integrate(g)[:,-1]
    g=brentq(f,.3432,.347,xtol=2e-15)
    result=integrate(g)
    assert min(result[0])>0
    print("Numerical illustration only (9 decimals), d=exp(-40)")
    print(f"gamma={g:.9f} A={2*result[2,-1]:.9f} min(H)>0 at integration nodes")
    print("All checks finished")


if __name__=="__main__":
    spectral_identities()
    geometry()
    pressure()
    off_shell()
    diagnostic()

