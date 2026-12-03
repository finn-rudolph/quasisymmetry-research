"""Frobenius obstruction to projected shear-free magnetic direction at a toroidal axis."""
import sympy as sp
s,t,h = sp.symbols('s t h')
den = 2+s*s+t*t
A = -s*(1+s*s)/den
C = -t*(1+2*s*s/den)
U = sp.factor(A.diff(s)*h-A.diff(t)*A+h)
V = sp.factor(A.diff(s)*A+A.diff(t)*(C-h)+C.diff(s)*h-C.diff(t)*A-A)
def apply(u,F):
    return sp.factor(sum(v*F.diff(z) for v,z in zip(u,(s,t,h))))
X = A,C-h,U
Y = h,-A,V
Q = sp.factor(apply(X,V)-apply(Y,U)-V)
assert Q.subs(s,0)==0
Z = sp.factor(h*Q.diff(s).subs(s,0))  # YQ on s=0
print('Y Q on s=0:',Z)
print('Y Q at axis:',sp.factor(Z.subs(t,0)))
# X is tangent to s=0, hence can apply X there
W = sp.factor((C-h).subs(s,0)*Z.diff(t)+U.subs(s,0)*Z.diff(h))
print('X Y Q at axis:',sp.factor(W.subs(t,0)))
print('gcd:',sp.gcd(Z.subs(t,0), W.subs(t,0)).factor())
