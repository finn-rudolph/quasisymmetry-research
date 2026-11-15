"""Exact checks for pressure_classification.md; stdout only, no side effects."""
import sympy as s

R, z, b, Q, I = s.symbols('R z b Q I', real=True, nonzero=True)
h = 1-b/R**2
A = ((R**2-2*b)*Q**2-(R**2+2*b))/(R*(R**2+b))
compat = s.factor(s.diff(A,R)-A*(s.diff(h,R)/h-1/R))
expected = 4*b*((R**4-b*R**2+b**2)*Q**2+(R**4+b*R**2+b**2))/(R**2*(R**2-b)*(R**2+b)**2)
assert s.factor(compat-expected)==0
print('Frobenius compatibility factor: PASS')

t = s.sqrt(4*z**2-2*R**2)
BR, BP, BZ = 2*I*z/(R*t), I/R, I/t
etaR, etaz = -4*z/(R*t), 4/t
S = s.Matrix([[1,R*etaR/2,0],[R*etaR/2,1,R*etaz/2],[0,R*etaz/2,-2]])
assert all(s.simplify(x)==0 for x in S*s.Matrix([BR,BP,BZ]))
assert s.simplify(s.diff(R*BR,R)/R+s.diff(BZ,z))==0
assert s.simplify(s.diff(etaR,z)-s.diff(etaz,R))==0
J = s.Matrix([-s.diff(BP,z), s.diff(BR,z)-s.diff(BZ,R), s.diff(R*BP,R)/R])
p = -3*I**2/(2*t**2)
assert all(s.simplify(x)==0 for x in J.cross(s.Matrix([BR,BP,BZ]))-s.Matrix([s.diff(p,R),0,s.diff(p,z)]))
F = s.simplify(BR**2+BP**2+BZ**2)
G = s.simplify(BR*s.diff(F,R)+BZ*s.diff(F,z))
W = s.factor(BP*(s.diff(F,z)*s.diff(G,R)-s.diff(F,R)*s.diff(G,z)))
assert s.simplify(F-(2*I**2/R**2+3*I**2/t**2))==0
assert s.simplify(G+8*I**3*z/(R**4*t))==0
assert s.simplify(W+32*I**6*(R**2+16*z**2)/(R**6*t**5))==0
# Print the independently derived guard.
print('Divergence, force balance, twist closure, strain: PASS')
print('F =', s.factor(F))
print('G =', s.factor(G))
print('W =', W)
print('W at R=2,z=-3/2,I=1 =', s.simplify(W.subs({R:2,z:-s.Rational(3,2),I:1})))
