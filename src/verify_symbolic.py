"""Exact identities and restricted no-go results; run with .venv/bin/python."""
import json
import sympy as s

x,y,z=s.symbols('x y z', real=True)
xyz=s.Matrix([x,y,z])
a,b,c,B0=s.symbols('a b c B0', positive=True)
def grad(f): return s.Matrix([s.diff(f,q) for q in xyz])
def curl(v): return s.Matrix([s.diff(v[2],y)-s.diff(v[1],z),s.diff(v[0],z)-s.diff(v[2],x),s.diff(v[1],x)-s.diff(v[0],y)])
def zero(expr):
    vals=list(expr) if isinstance(expr,s.MatrixBase) else [expr]
    assert all(s.simplify(v)==0 for v in vals), expr

# Elliptic-cylinder control: exact, non-axisymmetric, translationally symmetric.
psi=(a*x*x+b*y*y)/2
B=s.Matrix([-b*y,a*x,B0]); u=s.Matrix([0,0,1]); p=-(a+b)*psi
zero(s.trace(B.jacobian(xyz)))
zero(curl(B).cross(B)-grad(p))
zero(B.dot(grad(psi)))
zero(B.cross(u)-grad(psi))
zero(u.dot(grad(B.dot(B))))
zero(curl(B).cross(u)+grad(B.dot(u)))

# Full constant affine deformation of oscillator seed:
# A D A^-1 symmetric iff G=A^T A commutes with D.
g11,g12,g13,g22,g23,g33=s.symbols('g11 g12 g13 g22 g23 g33', real=True)
G=s.Matrix([[g11,g12,g13],[g12,g22,g23],[g13,g23,g33]])
D=s.diag(1,1,4)
comm=G*D-D*G
zero(comm-s.Matrix([[0,0,3*g13],[0,0,3*g23],[-3*g13,-3*g23,0]]))

# For diagonal representative (a,b,c), p=-H and the magnetic axis is u0,v0.
U,V,t,L=s.symbols('U V t L', real=True)
H=(a*a+b*b)/2+(a*a-b*b)*U+2*c*c*(U*U+V*V)
u0=-(a*a-b*b)/(4*c*c)
zero(s.diff(H,U).subs(U,u0)); zero(s.diff(H,V).subs(V,0))
axis=s.Matrix([a*(L+u0/L)*s.cos(t),b*(L-u0/L)*s.sin(t),-c*u0*s.sin(2*t)])
speed2=s.expand(axis.diff(t).dot(axis.diff(t)))
cos4=s.simplify(s.integrate(speed2*s.cos(4*t),(t,0,2*s.pi))/s.pi)
zero(cos4-(a*a-b*b)**2/(8*c*c))

# Axis strength in original integer family.
e=s.symbols('e', real=True)
axis0=s.Matrix([s.sqrt(1-e*e)*s.cos(t),s.sqrt(1-e*e)*s.sin(t),e*s.sin(2*t)/2])
zero(axis0.diff(t).dot(axis0.diff(t))-(1-e*e*s.sin(2*t)**2))

# Axis strength in sheared family at two toroidal angles.
S=s.symbols('S',positive=True); h=s.sqrt(4*S*S+e*e)
shear_axis_gap=s.simplify(1/(2*(h-e))-1/(2*(h+e)))
zero(shear_axis_gap-e/(4*S*S))

# Naively bending the cylinder into an axisymmetric torus fails GS.
R,R0,Z=s.symbols('R R0 Z',positive=True)
psitor=(a*(R-R0)**2+b*Z*Z)/2
gs=s.diff(psitor,R,2)-s.diff(psitor,R)/R+s.diff(psitor,Z,2)
zero(gs-(b+a*R0/R))

print(json.dumps({'cylinder_exact_checks':'passed',
 'affine_metric_commutator':str(comm),
 'affine_axis_cos4_coefficient':str(cos4),
 'integer_axis_strength_squared':'1 - e**2*sin(2*t)**2',
 'sheared_axis_strength_squared_gap':str(shear_axis_gap),
 'bent_cylinder_GS_operator':str(s.simplify(gs))},indent=2))
