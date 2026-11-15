"""Exact necessary triple-invariant obstruction for affine-z rotation scaling."""
import sympy as s

k,a,b,c,d,R,z=s.symbols('k a b c d R z', real=True)
def Dt(v):
    return s.expand(c*s.diff(v,a)-k*k*a*s.diff(v,c)+d*s.diff(v,b)-k*k*b*s.diff(v,d)-2*R*s.diff(v,R))
f=a*z+b
ft=c*z+d
F=s.expand(R*(ft*ft+k*k*f*f)+a*a)
def along(v,n):
    return s.expand(R*(ft*Dt(v)+n*k*k*f*v)+a*s.diff(v,z))
G=along(F,2)
H=along(G,3)
T=s.expand(s.det(s.Matrix([[Dt(V),n*k*V,s.diff(V,z)] for V,n in [(F,2),(G,3),(H,4)]])))
P=s.Poly(T,z)
lead=-16*R**6*c*k**3*(1+k*k)*(a*d-b*c)*(a*a*k*k+c*c)**3
constant=-64*k*R**2*a**4*(a*a*k*k+c*c)**2*(a+c)
assert P.degree()==7
assert s.expand(P.nth(7)-lead)==0
assert s.expand(T.subs({b:0,d:0,z:0})-constant)==0
affine_P=a**4*k**4+3*a**3*c*k*k+a*a*c*c*k*k+4*a*a*c*c+9*a*c**3+2*c**4
next_coefficient=16*R**5*c*k*(1+k*k)*(a*a*k*k+c*c)**2*affine_P
assert s.expand(P.nth(6).subs({b:0,d:0})-next_coefficient)==0
print('Affine-z triple-invariant obstruction: exact leading and constant identities PASS',flush=True)
print('Independent all-polynomial N=1 next-coefficient identity PASS',flush=True)
print('z^7:',s.factor(lead),flush=True)
print('B=0,z=0:',s.factor(constant),flush=True)
# The remaining z-independent potential also has no normalized E witness:
# its F,G gradients are generically independent within the horizontal plane.
Fplane=R*(k*k*b*b+d*d)
Gplane=2*R**2*(k*k*b*b+d*d)*(k*k*b-d)
minor=s.expand(Dt(Fplane)*3*k*Gplane-2*k*Fplane*Dt(Gplane))
expected=-4*k*R**3*(1+k*k)*d*(k*k*b*b+d*d)**2
assert s.expand(minor-expected)==0
print('Planar dF wedge dG minor identity PASS:',s.factor(expected),flush=True)
