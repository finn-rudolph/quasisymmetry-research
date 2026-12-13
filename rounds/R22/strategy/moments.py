"""S6 internal consistency checks for the resonant-interval and simple-zero proposals.
Does not derive frame equations or error orders. Run at root with
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/moments.py
"""
import sympy as sp

s = sp.Symbol("s")
x,y = sp.Function("x")(s), sp.Function("y")(s)
b,u,lv = sp.symbols("b lambda Vlambda")
tau=y+u/2
def dl(f):
    return sp.diff(f,s) + 2*b*x*sp.diff(f,b)
def check(title,f):
    t=sp.cancel(sp.expand(f))
    assert t==0, t
    print(title, "PASS")
E=x**2+y**2+b/4
r=x**2+y**2
d=-1+2*(dl(x)-2*tau*y)/b
Vb=2*b*(-2*x*tau-dl(tau))
Vt=dl(dl(x)+x*x-tau*tau+b/2)
Vy=Vt-lv/2
check("Jacobi",b*(dl(d)-(2*Vy/b-2*y*Vb/b**2))-lv+4*dl(E))
Db=Vb+u*dl(b)
Dy=Vy+u*dl(y)
Dx=dl(Db/(2*b))
S=2*(y*dl(x)-x*dl(y))-(4*E-b/2)*y
# Identity DE=S' on E'=0 and Vlambda=0.
test=2*x*Dx+2*y*Dy+Db/4-dl(S)
print("DE - S' =",sp.factor(test))
check("second constant with E'=0",test - 4*y*dl(E)+y*lv)
H=(S/2+2*E*y)/r
check("x equation",dl(x)+b/4-H*y-x*dl(E)/(2*r))
check("y equation",dl(y)+H*x-y*dl(E)/(2*r))
C,U,k,tilt,A=sp.symbols("C U k sigma A")
check("constant bH",b*2*E*(-C*x)/r-b*C*(-b*x/2)/r+2*b*x*C)
a,v=sp.symbols("a v")
Q=(k**2*(1+tilt**2)*a*a - 2*tilt*a*v + v*v/k**2)/2
m=(1+3*tilt**2)*k**2+3/k**2
xi=-U*k*Q*Q.diff(v)/A
check("normal trace of the cubic",k*sp.diff(xi.diff(a,2)+xi.diff(v,2),v)+U*m/A)
