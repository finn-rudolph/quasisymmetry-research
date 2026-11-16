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
