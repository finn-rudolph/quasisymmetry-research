"""Exact check of the p=1 radial identity and backward growth bound."""
import sympy as s
x,h,W,g,Y,la,dla=s.symbols("x h W g Y lambda lambda_dot")
D=lambda f: s.expand(s.diff(f,h)*(W-3*h)+s.diff(f,W)*((3-la)*W-8*h)+s.diff(f,la)*dla)
d=W-4*h
P=(4*h-W)*(46*h-9*W)/10
Q=(4*h-W)*(6*h-W)/2+la*h*W
rhs=-la/2*((W-3*h)**2-h**2)-(dla-2*la)*h*W
print('P source',s.factor(D(P)+P-Q))
print('Q source',s.factor(rhs+D(Q)-(5-la)*Q+5*P))
assert s.expand(rhs+D(Q)-(5-la)*Q+5*P)==0
assert s.expand(D(P)+P-Q-s.Rational(9,10)*D(d**2)+s.Rational(3,5)*d**2)==0
z=1+3*x/4-7*x**2/32-7*x**3/128
e=1+x/2+x**2/8
I=s.integrate(e*z**2,(x,0,2))
print("lower integral",I,float(I))
assert I>6
print("PASS")
