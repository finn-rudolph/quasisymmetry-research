"""Exact circle identity and its two scalar consequences in circular.md."""
from sympy import symbols, rem, expand, cancel
x,y,c,d,L,F,H,P,A=symbols('x y c d L F H P A')
j=1+F**2
a=A+x+F*y
b=-y+F*x
h=H*(c+x)
M=1+c*x+d*y
poly=-(A*(x+F*y)+j)*h-a*b*H*y - L*H*M*(b**2+h**2)+P*a*h**2
target=H*(x+c)**2*(-j*(L+(1-L*c)*(x+F*y))-L*M*H**2+P*a*H)
guards={A:L+c*j*(1-L*c),d:F*(1-L*c)/L}
test=rem(expand(cancel((poly-target).subs(guards))),y**2+x**2-1,y)
if test!=0:raise ValueError(test)
print("trigonometric residual factorization",test)
# Compare constant and x equations
check=cancel((A*(j*(1-L*c)+L*c*H**2)-L*(j+H**2)
          +H**2*L*(1-A*c)-j*c*(j*(1-L*c)**2-L**2)).subs(guards))
if check!=0:raise ValueError(check)
print("constant and x combination",check)
check=cancel((H**2*L*(1-A*c)-j*c*(j*(1-L*c)**2-L**2)).subs(guards).subs(L,1/(2*c))
             -(1-j*c**2)*(H**2+j)/(4*c))
if check!=0:raise ValueError(check)
print("nonzero sine case",check)
check=cancel((H**2*L*(1-A*c)-j*c*(j*(1-L*c)**2-L**2)).subs({L:(A-c)/(1-c**2),F:0})
             -(H**2*(A-c)*(1-A*c)-c*(1-A**2))/(1-c**2))
if check!=0:raise ValueError(check)
print("zero sine case",check)
print("all checks passed")
