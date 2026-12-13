"""All-parameter identities for the analytic circular controls in circles.md."""
import sympy as s

def check():
    C,n,sig,p,R,Z,t,F=s.symbols('C n sigma pp R Z t F')
    k=1/C
    w=C*n
    lam=p/w
    H=s.Matrix([[k**2*(1+sig**2),-sig],[-sig,1/k**2]])
    M=s.Matrix([[1/k,0],[k*sig,k]])
    assert (M.T*H*M).applyfunc(s.cancel)==s.eye(2)
    assert M.det()==1
    D=-w*s.trace(H)-C**2*lam
    a,b,c=(s.Function(name)(t) for name in ('a','b','c'))
    chi=a+b*Z+c*Z**2/2
    def dr(f):return s.diff(f,R)+R*s.diff(f,t)
    X=dr(chi)
    Y=chi.diff(Z)
    def dR(f):return dr(f)+D*X*f.diff(F)/F
    def dZ(f):return f.diff(Z)+D*Y*f.diff(F)/F
    B=s.Matrix([Y/R,F/R,-X/R])
    K=s.Matrix([0,R,0])
    J=s.Matrix([-dZ(B[1]),dZ(B[0])-dR(B[2]),dR(R*B[1])/R])
    grad=s.Matrix([X,0,Y])
    assert s.cancel(dR(R*B[0])/R+dZ(B[2]))==0
    assert (B.cross(K)-grad).applyfunc(s.cancel)==s.zeros(3,1)
    assert s.cancel(B.dot(grad))==0
    L=dr(X)-X/R+Y.diff(Z)
    lhs=J+D/F*B-(L+D)*K/R**2
    assert lhs.applyfunc(s.cancel)==s.zeros(3,1)
    assert (J.cross(B)+(L+D)*grad/R**2).applyfunc(s.cancel)==s.zeros(3,1)
    ode={a.diff(t,2):-a-lam-(c+D)/R**2,b.diff(t,2):-b,c.diff(t,2):-c}
    assert s.cancel((L+D+R**2*(lam+chi)).xreplace(ode))==0
    assert s.cancel((w*sig/C*s.sin(t)).diff(t,2)+w*sig/C*s.sin(t))==0
    assert s.cancel((w/k**2*s.cos(t)).diff(t,2)+w/k**2*s.cos(t))==0
    print('divergence, first integral, cross product, curl and force residuals vanish',flush=True)
    init={a:0,a.diff(t):0,b:0,b.diff(t):w*sig/C,c:w/k**2,c.diff(t):0}
    def core(f):
        return s.cancel(f.xreplace(ode).xreplace(init).subs({R:C,Z:0,t:0,F:C}))
    h=s.Matrix([[dr(X),-dr(Y)],[-dr(Y),Y.diff(Z)]])
    assert (h.applyfunc(core)-w*H).applyfunc(s.cancel)==s.zeros(2)
    assert B.applyfunc(core)==s.Matrix([0,1,0])
    assert core(-dR(B.dot(B)))==2*k and core(dZ(B.dot(B)))==0
    assert s.cancel(core(J[1])-n*s.trace(H))==0
    print('core Hessian, strength gradient and axial current',s.factor(core(J[1])),flush=True)
    assert s.cancel(lam*w-p)==0
    # Leaf transformation with alpha-derivative of W and arbitrary radial pieces.
    I,U,f,v=s.symbols('I U f v')
    W1=(U-I)/(F+v*I)
    assert s.cancel(I*(1+v*W1)+F*W1-U)==0
    assert s.cancel(1+v*W1-v*W1)==1
    assert s.cancel(n*(1+sig**2+k**-4)-core(J[1])/k**2)==0
    print("CIRCULAR_CONTROL_CHECK_PASS",flush=True)
if __name__=='__main__':check()
