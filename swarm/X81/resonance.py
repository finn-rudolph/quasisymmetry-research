"""Symbolic fresh columns in all angular sectors, in Hessian-adapted coordinates."""
import sympy as s
X,Y,E,b,L,u,w=s.symbols('X Y E b L u w')
c=w+b*u
j=2*b*c-(1+b**2)*u
Q=(E*X**2+Y**2)/2
def op(f):
    return s.expand(u*s.diff(f,X,2)+2*c*s.diff(f,X,Y)+j*s.diff(f,Y,2))
for m,target in [
        (4,E*u+j),
        (5,(3*E*u+j)*X+2*c*Y),
        (6,E*(3*E*u+j)*X**2+4*E*c*X*Y+(E*u+3*j)*Y**2),
        (7,E*(5*E*u+j)*X**3+6*E*c*X**2*Y+3*(E*u+j)*X*Y**2+2*c*Y**3)]:
    f=X**(m%2)*Q**((m-2)//2)
    assert s.expand(op(f)-target)==0
    # Physical planar Laplacian applied to the h column, then y=Y-b X.
    x,y=s.symbols('x y')
    P=(L+m*b)*x**(m-2)+(m-2)*x**(m-3)*y
    lap=(s.diff(P,x,2)+s.diff(P,y,2)).subs({x:X,y:Y-b*X})/((m-2)*(m-3))
    want=(L+4*b)*X**(m-4)
    if m>4:want+=(m-4)*X**(m-5)*Y
    assert s.expand(lap-want)==0
    print('m',m,'both symbolic columns verified')
assert s.simplify((3*E*u+j-2*c*(L+4*b))-
                  ((E*u+3*j)/3+2*(s.Rational(4,3)*E*u-c*(L+4*b))))==0
print('degree-six rank loss implies degree-five rank loss')
print('PASS')
