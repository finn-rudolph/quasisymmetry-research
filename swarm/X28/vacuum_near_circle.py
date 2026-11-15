"""Exact first/second variation of integral tau/kappa^2 ds near a circle.
Use PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 swarm/X28/vacuum_near_circle.py
"""
import sympy as s
e,R=s.symbols('eps R',positive=True)
p0,p1,p2,p3=s.symbols('rho rho1 rho2 rho3')
z1,z2,z3=s.symbols('zeta1 zeta2 zeta3')
g1=s.Matrix([e*p1,R+e*p0,e*z1])
g2=s.Matrix([-R+e*(p2-p0),2*e*p1,e*z2])
g3=s.Matrix([e*(p3-3*p1),-R+e*(3*p2-p0),e*z3])
cr=g1.cross(g2)
num=s.expand(cr.dot(g3)); speed2=s.expand(g1.dot(g1)); cross2=s.expand(cr.dot(cr))
N1=num.coeff(e,1); N2=num.coeff(e,2)
assert s.expand(N1-R**2*(z1+z3))==0
# ratio = |gamma'|^7/|gamma' cross gamma''|^4; logarithmic first derivative.
ratio0=1/R
ratio1=s.simplify(ratio0*(s.Rational(7,2)*speed2.diff(e).subs(e,0)/R**2-2*cross2.diff(e).subs(e,0)/R**4))
I2=s.expand(N2*ratio0+N1*ratio1)
expected=(p3-2*p1)*z2+p0*z1+(p0+3*p2)*z3
assert s.expand(I2-expected)==0
print('First variation integrand:',s.expand(N1/R))
print('Second variation integrand:',I2)
print('Weighted torsion integral second variation equals integral rho*(zeta1+3*zeta3+2*zeta5) by periodic integration by parts.')
t=s.symbols('theta',real=True); A,Z=s.symbols('A Z',real=True)
for n in (1,2,3,4):
    rho=A*s.cos(n*t); zeta=Z*s.sin(n*t)
    val=s.integrate(s.expand_trig(rho*(s.diff(zeta,t)+3*s.diff(zeta,t,3)+2*s.diff(zeta,t,5))),(t,0,2*s.pi))
    want=s.pi*A*Z*n*(n*n-1)*(2*n*n-1)
    assert s.simplify(val-want)==0
    print('Mode',n,'quadratic integral:',s.simplify(val))
print('PASS: exact symbolic variation and mode coefficients.')
