"""Internal symbolic checks. Run at root with swarm/sw run X142 swarm/X142/identities.py"""
import sys
import sympy as s

def check(name, expr):
    diff = s.factor(s.cancel(s.expand(expr)))
    if diff != 0:
        print("INCOMPLETE", name, diff)
        sys.exit(3)
    print("OK", name)

R,z,t,u,n=s.symbols("R z t u n")
p=n**2
h=s.Function("h")(R,z)
g=s.Function("g")(R,z)
lap=lambda f:f.diff(R,2)+f.diff(z,2)
oblique=lambda f,k:R*f.diff(R)+k**2*f
W=oblique(h,n)
check("commutator",
      lap(W)-W.diff(R)/R+p*W/R**2
      -oblique(lap(h)+h.diff(R)/R-p*h/R**2,n)-2*p*(p-1)*h/R**2)

# u=exp(i*n*phi), t=epsilon^k, keep through t^2. Cylindrical components.
dphi=lambda f:s.I*n*u*f.diff(u)
sine=lambda j:(u**j-u**(-j))/(2*s.I)
pot=t*h*sine(1)+t**2*g*sine(2)
br,bz,bp=pot.diff(R),pot.diff(z),(1+dphi(pot))/R
F=br**2+bz**2+bp**2
G=br*F.diff(R)+bz*F.diff(z)+bp*dphi(F)/R
scoeff=lambda k:s.expand(G).coeff(t,k).coeff(u,k)*2*s.I
check("first variation",scoeff(1)+2*W/R**4)
g2=oblique(g,2*n)
d2=h.diff(R)**2+h.diff(z)**2
check("ambient double frequency",scoeff(2)+2*(g2-n*R**2*d2+n*h*W)/R**4)
# Meridional normal variables N_R,N_z. On the trace dW=DN N, W=0.
NR,Nz,DN=s.symbols("NR Nz DN")
motion=-R**2*(NR*h.diff(R)+Nz*h.diff(z))/n
pull=scoeff(2)+motion*(-2*DN/R**4)/2
check("moving double frequency",pull+2*(g2-n*R**2*d2+n*h*W
      -R**2*DN*(NR*h.diff(R)+Nz*h.diff(z))/(2*n))/R**4)

ell=p-s.Rational(1,4)
beta=p-s.Rational(1,2)
lam=s.symbols("lambda")
check("indicial exponents",lam**2-(2*beta-1)*lam-(2*beta-ell)
      -(lam+s.Rational(1,2))*(lam-2*p+s.Rational(3,2)))
for L in [-s.Rational(1,2),2*p-s.Rational(3,2)]:
    b=ell/(L+1)
    check("divided difference "+str(L),ell*(b+2)/(L+2)-2*beta*b+ell-2*beta
        -(1-(2*p-1)**2)/(L+2))

x,m,j=s.symbols("x m j")
mu=s.symbols("mu")
y=s.Function("y")(x)
Dy=(x**2-1)*y.diff(x)+(mu+1)*x*y
def leg(f,a):
    return (x**2-1)*f.diff(x,2)+2*x*f.diff(x)-a*(a+1)*f
check("degree raising",leg(Dy,mu+1)
      -(x**2-1)*leg(y,mu).diff(x)-(mu+3)*x*leg(y,mu))
c=j/4-ell/(2*(j-1))
# ratio x=1+u, coefficient X^(-j/2) after cancellation checked by series
P=u*(2+u)
Y=1+c*u
Y1=Y.diff(u)-j*Y/(2*u)
Y2=Y1.diff(u)-j*Y1/(2*u)
check("independent branch correction",s.series(P*Y2+2*(1+u)*Y1-(ell+j**2/P)*Y,u,0,1).removeO())
check("independent boundary row",s.series((1+u)*P*Y1+(j-beta*P)*Y,u,0,2).removeO()
      -u*(-j-ell/(j-1)-2*beta))

print("all symbolic identities passed")
