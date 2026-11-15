"""Small exact checks for the hand-written circular-profile proof."""
import sympy as s
x,a=s.symbols('t a',nonzero=True,real=True)
Z=-s.Rational(1,2)+(a/(2*x)+x/(2*a))*s.atan(x/a)
D=lambda f:x*s.diff(f,x)
y=s.simplify(D(D(Z))-Z)
assert s.simplify(y-x*x/(x*x+a*a))==0
assert s.simplify((x*x+a*a)*D(y)-2*a*a*y)==0
print('EXACT Z identity and first-order homogeneous ODE: PASS')
# Real a is nonzero; both signs have the same O(t) growth used in proof.
for av in [2,-2]:
 z=Z.subs(a,av)
 assert s.limit(z/x,x,s.oo).is_finite
 assert s.limit(s.diff(z,x),x,s.oo).is_finite
print('Both signs of a: asymptotic controls PASS (symbol bounds proved in note)')
