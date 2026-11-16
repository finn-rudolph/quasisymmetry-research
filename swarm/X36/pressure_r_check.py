"""Exact symbolic checks of X36 pressure G=0 family and normal form."""
import sympy as s
R = s.symbols('R', positive=True)
f = s.Function('f')(R)
g = s.Function('g')(R)
D = s.Function('D')(R)
F=f*f+g*g
pprime=-s.diff(F,R)/2-f*f/R
u_phi=s.diff(g,R)-D*f
u_z=-s.diff(f,R)-f/R-D*g
assert s.simplify(f*u_z-g*u_phi-pprime)==0
assert s.simplify(f*(-s.diff(f,R)-f/R)-g*s.diff(g,R)-pprime)==0
vphi=-1/R; vz=2/R
srphi=s.diff(vphi,R)/2-vphi/(2*R)
srz=s.diff(vz,R)/2
assert srphi==1/R**2 and srz==-1/R**2
assert s.simplify(srphi*R+srz*R)==0
f0,g0,fp,gp,fpp,gpp,d,c1,eps=s.symbols('f0 g0 fp gp fpp gpp d c1 eps')
alpha=-f0*g0/R; beta=-eps*f0*f0/R; q=eps*g0*g0/R
assert s.expand(alpha**2+beta*q).subs(eps**2,1)==0
# Check radial C derivative used to prescribe the independent C' profile.
C=f*s.diff(g,R)-g*(s.diff(f,R)+f/R)-D*F
subs={f:f0,g:g0,s.diff(f,R):fp,s.diff(g,R):gp,
      s.diff(f,R,2):fpp,s.diff(g,R,2):gpp,D:d}
Dr=s.symbols('Dr')
subs[s.diff(D,R)]=Dr
cp=s.diff(C,R).subs(subs)
expected=f0*gpp-g0*fpp-g0*fp/R-f0*gp/R+g0*f0/R**2-d*2*(f0*fp+g0*gp)-Dr*(f0*f0+g0*g0)
assert s.simplify(cp-expected)==0
print('PRESSURE_R_EXACT_IDENTITIES_PASS')
# Exact Cartesian rational Taylor control in Section 6.
x,y,z=s.symbols('x y z', real=True)
rr=s.sqrt((s.Rational(3,2)-x)**2+(z-y)**2/2)
xyz=(x,y,z)
BB=s.Matrix([(z-y)/3,(rr-s.Rational(3,2)+x)/3,(rr+s.Rational(3,2)-x)/3])
pp=s.Rational(3,4)-rr**2/3
FF=s.simplify(BB.dot(BB))
def grad(h): return s.Matrix([s.diff(h,a) for a in xyz])
JJ=s.Matrix([s.diff(BB[2],y)-s.diff(BB[1],z),s.diff(BB[0],z)-s.diff(BB[2],x),s.diff(BB[1],x)-s.diff(BB[0],y)])
uu=-JJ
CC=-2*rr/9
assert all(s.simplify(a)==0 for a in JJ.cross(BB)-grad(pp))
assert s.simplify(sum(s.diff(BB[i],xyz[i]) for i in range(3)))==0
assert s.simplify(BB.dot(grad(FF)))==0
assert s.simplify(uu.dot(BB)-CC)==0
origin={x:0,y:0,z:0}
expectedDB=s.Matrix([[0,-s.Rational(1,3),s.Rational(1,3)],[0,0,0],[-s.Rational(2,3),0,0]])
assert BB.jacobian(xyz).subs(origin)==expectedDB
vv=uu/(2*rr/3)
SS=(vv.jacobian(xyz)+vv.jacobian(xyz).T)/2
assert s.simplify(SS[0,1].subs(origin))==-s.Rational(4,9)
assert s.diff(pp+FF/2,x).subs(origin)==s.Rational(1,3)
print('PRESSURE_R_CARTESIAN_CONTROL_PASS')
# All finite cylinder-matching targets: cone, matrix Riccati, magnetic
# normal Hessian. Evaluate at the exact rational normal-form origin.
normal=(y,z)
px0=s.diff(pp,x).subs(origin)
HH=s.Matrix([[s.diff(pp,aa,bb).subs(origin)/px0 for bb in normal] for aa in normal])
HHprime=s.Matrix([[(s.diff(pp,aa,bb,x)/s.diff(pp,x)-s.diff(pp,aa,bb)*s.diff(pp,x,2)/s.diff(pp,x)**2).subs(origin) for bb in normal] for aa in normal])
assert HH.det()==0
assert s.simplify(HHprime+HH*HH)==s.zeros(2)
Bline0=BB.subs(origin)
Blineprime=BB.diff(x).subs(origin)
HB0=s.Matrix([0,*(HH*s.Matrix([Bline0[1],Bline0[2]]))])
for ai,aa in enumerate(normal):
    for bi,bb in enumerate(normal):
        lhs=BB.diff(aa,bb).subs(origin)
        rhs=HH[ai,bi]*(Blineprime-HB0)
        assert all(s.simplify(v)==0 for v in lhs-rhs)
print('PRESSURE_R_FINITE_MATCHING_TARGETS_PASS')
