"""Exact polynomial boxes for the additional pitch-locking test. See REVIEW.md."""
import sympy as S
from itertools import product

def certify(expr, variables, box, depth=0):
    # Homogenize each variable on its interval. All transformed coefficients
    # nonnegative with positive corners suffice, including the faces.
    p=S.Poly(expr,*variables,domain=S.QQ)
    degrees=p.degree_list()
    for v,(l,h),n in zip(variables,box,degrees):
        x=S.Dummy()
        polys=[(l+h*x)**i*(1+x)**(n-i) for i in range(n+1)]
        sub=S.Poly(p.as_expr(),v)
        p=S.Poly(sum(sub.nth(i)*polys[i].subs(x,v) for i in range(n+1)),*variables,domain=S.QQ)
    if min(p.coeffs())>=0 and all(p.coeff_monomial(index)>0 for index in product(*[(0,n) for n in degrees])):
        return 1
    if depth>=9:
        print("INCONCLUSIVE",box)
        raise SystemExit(3)
    i=depth%len(box)
    l,h=box[i]
    mid=(l+h)*S.Rational(1,2)
    return sum(certify(expr,variables,box[:i]+[piece]+box[i+1:],depth+1) for piece in [(l,mid),(mid,h)])

r,b,h,z=S.symbols('r b h z')
x=r**2
g=b-2
D=1+x*b*b
M=1+4*x
# h=-2 e r^2, so r h'=2 h. Wave F and V from the energy Hessian.
F=r*g*g/(D**2*M)
G=2*b*g/(D**2*M)
def dot(v):
    return r*v.diff(r)-h*v.diff(b)
rV=dot(G)+(g*g/D**2-2*b/D*(dot(b/D)+2*b/D))+4*b*b/(D**2*M)
w=5+2*r-10*h
defect=2*r-20*h+w*w+(dot(F)/F-1)*w-r*rV/F
P=S.cancel(defect*M*D*g*g)
drange=[(0,1),(1,S.Rational(5,4))]
print("Barrier inner",certify(P.subs(h,z*x/20),[r,z,b],[(0,S.Rational(13,4))]+drange),flush=True)
print("Barrier outer",certify(P.subs(h,z/2),[r,z,b],[(3,S.Rational(17,4))]+drange),flush=True)
# At the trace evaluate the bracket in (92), less the correction to the quotient.
N=16*x**3+68*x**2+18*x-h*(20*x**2-27*x-13)-w*(12*x**2+2*x+h*(4*x**2+15*x+1))
N-=2*(2*x+1)*(w+3+4*x)*h*(h+x)
print("Trace numerator",certify(N,[r,h],[(S.Rational(14,5),S.Rational(17,4)),(0,S.Rational(1,2))]))
print("PASS")
