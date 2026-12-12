"""Symbolic tests for the transverse example and its linear solve.

This script verifies identities in the proof. No floating point, angular
collocation or solve for a finite-radius nonlinear equilibrium is used.
"""
import sympy as s

i = s.I

def vanishes(x):
    vals = list(x) if isinstance(x, s.MatrixBase) else [x]
    for y in vals:
        assert s.cancel(y)==0, s.cancel(y)

def geometry():
    # Direct Cartesian derivatives in the cylindrical orthonormal basis
    # evaluated at tau=0. The first two coordinate columns are in the
    # oriented plane (e_R,-e_z). No reference identities from the solver.
    m,e = s.symbols("m e",nonzero=True)
    k = (m*e)**2
    U,V,Z,Ut,Vt,Zt=s.symbols("U V Z Ut Vt Zt")
    Y=s.Matrix(3,2,s.symbols("a:6"))
    plane=s.Matrix([[1,0],[0,0],[0,-1]])
    az=s.Matrix([0,1,0])
    zaxis=s.Matrix([0,0,1])
    pos=plane*s.Matrix([1+e*U,e*V])+m*e**2*Z*az
    vel=zaxis.cross(pos)+m*e*plane*s.Matrix([Ut,Vt])+k*Zt*az
    cols=e*plane*Y[:2,:]+m*e**2*az*Y[2,:]
    D=s.Matrix([Ut-e*Z,Vt])
    l=1+e*U+k*Zt
    h=l**2+k*D.dot(D)
    vanishes(vel.dot(vel)-h)
    vanishes(cols.T*vel/(m*e**2)-(Y[:2,:].T*D+l*Y[2,:].T))
    M=s.Matrix.vstack(s.Matrix.hstack(Y[:2,:],D),s.Matrix.hstack(k*Y[2,:],s.Matrix([l])))
    vanishes(s.Matrix.hstack(vel,cols).det()/e**2-M.det())
    # Check the horizontal metric formula after multiplying by h^2.
    P=cols.T*vel/(m*e**2)
    W=h*cols-m*e**2*vel*P.T
    vanishes(W.T*W/e**2-h**2*(Y[:2,:].T*Y[:2,:]+k*Y[2,:].T*Y[2,:])+k*h*P*P.T)
    print("Cartesian velocity, covector, determinant, transverse metric passed")

def angular():
    z,w,a=s.symbols("z w a",nonzero=True)
    E=(1+a*z**2)/(z*(1+a/z**2))
    vanishes(E*E.subs(z,1/z)-1)
    vanishes(E-a*z-(1-a**2)/z/(1+a/z**2))
    # E'/E in angular variables, with chi'=-z E_z/E.
    costwo=(z**2+z**(-2))/2
    vanishes(-z*s.diff(E,z)/E-1+4*a*(costwo+a)/(1+2*a*costwo+a**2))
    a0=s.Rational(1,5)
    print("phase minimum derivative",1-4*a0/(1+a0),
          "positive first coefficient",a0)
    # Exact primary correction in the complex harmonic w=y1-i*y2.
    # q solves (w d/dw +3) q=(1/a-a)w/(1+a w^2).
    q=(1/a-a)*(a*w**2-s.log(1+a*w**2))/(2*a**2*w**3)
    vanishes(w*s.diff(q,w)+3*q-(1/a-a)*w/(1+a*w*w))
    vanishes(s.limit(q/w,w,0)-(1/a-a)/4)
    print("first-order harmonic potential and removable singularity passed")

def first_variation():
    # Positive-time Fourier amplitude under Re(exp(i*t) amplitude).
    # Keep q,q',q'' as independent symbols. In the corotating plane
    # delta U = eta, delta U_t = J eta + i eta.
    x,y=s.symbols("x y")
    q,p,h=s.symbols("q p h")
    J=s.Matrix([[0,-1],[1,0]])
    Y=s.Matrix([x,y])
    C=s.Matrix([1,-i])
    eta=p*C
    G=h*C*C.T
    Ut=J*Y
    dUt=(J+i*s.eye(2))*eta
    Z=-3*i*q-Ut.dot(eta)
    gradZ=-3*i*eta-J.T*eta-G.T*Ut
    # Oscillating first-order terms in mu,b from (1) directly.
    vanishes(G.trace())
    vanishes(dUt+G.T*Ut+gradZ)
    # First-order log length. Add the bending entry x+i*y.
    F=x+i*y+i*Z+Ut.dot(dUt)
    vanishes(F-(x+i*y+3*q+(x-i*y)*p))
    # The radial correction eta=y/4 on the boundary compensates
    # the -kappa*r^4/4 from the logarithm.
    vanishes(s.rem(Ut.dot(Ut)/4-(x*x+y*y)**2/4,x*x+y*y-1,y))
    print("projected determinant, covector and full first strength trace passed")

def inverse():
    n=s.Symbol("n",integer=True)
    J=s.Matrix([[0,-1],[1,0]])
    H=(s.eye(2)+2*i*J/n)/(1-4/n**2)
    vanishes((i*n*s.eye(2)+2*J)*(i/n)*H+s.eye(2))
    for sign in (-1,1):
        col=s.Matrix([1,sign*i])
        vanishes(J*col+sign*i*col)
        vanishes(H*col-n/(n-2*sign)*col)
        vanishes(-i*(n-2*sign)*col+(i*n*s.eye(2)+2*J)*col)
    exceptions=[]
    for t in (-2,-1,1,2):
        for sign in (-1,1):
            degree=-t*(t-2*sign)
            if degree>0:
                exceptions.append((sign*degree,t))
    assert exceptions==[(-1,-1),(1,1)]
    print("high-mode factorization passed, all low exceptional pairs",exceptions)

def marking():
    m,I,b,chi=s.symbols("m I b chi")
    # b is the tangential component of the actual covector on the label circle.
    alpha=(chi+m*b)/(1+m*I)
    f=b-I*alpha
    vanishes(alpha-m*f-chi)
    cycles=s.Matrix([[1,-m],[0,1]])
    angles=s.Matrix([[1,m],[0,1]])
    vanishes(angles*cycles-s.eye(2))
    vanishes(s.Matrix([[I,1-m*I]])*angles-s.Matrix([[I,1]]))
    B=s.Matrix([m,1])
    u=s.Matrix([2*m,1])
    vanishes(s.Matrix.hstack(B,u).det()+m)
    vanishes(s.Matrix([[I,1-m*I]]).dot(u)-(1+m*I))
    vanishes(s.Matrix([[1,-2*m]]).dot(B)+m)
    print("marked angle periods, phase derivative, B cross u and covector contraction passed")

if __name__=="__main__":
    geometry()
    angular()
    first_variation()
    inverse()
    marking()
    print("all transverse checks passed")
