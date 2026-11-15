"""Exact check of the P2 mode's first angular-profile derivative."""
import sympy as s
rho,c=s.symbols('rho c',positive=True)
S=1-c*c
Y=(3*c*c-1)/2
C=-3*c*S/2
p=s.Function('p')(c)
q=-3*S/2
w=s.diff(p,c)/3+4*Y/3+1
P0=C/rho**2;Q0=0;V0=Y/rho**3
P1=(p+4*C*s.log(rho))/rho**2;Q1=q/rho**3;V1=(w+4*Y*s.log(rho))/rho**3
Dt=lambda a:S*s.diff(a,c)
A0=2*P0/rho
A1=2*P1/rho-2*c*Q1
checks={
'div':s.diff(P1,rho)+2*P1/rho+Dt(Q1)-2*c*Q1,
'radial':Dt(P1)/(rho*rho*S)+s.diff(Q1,rho)+s.diff(V1,rho)+Dt(P0)/(rho*rho*S),
'theta':A1+2*Dt(Q1)+Dt(V1)+A0,
'phi':Dt(V1)+A1+Dt(V0),
}
sub={s.diff(p,c,2):(-6*p-30*c*S)/S}
for name,expr in checks.items():
    val=s.factor(expr.subs(sub));print(name,val);assert val==0
h1=Q1+V1
lap=lambda f:s.diff(f,rho,2)+2*s.diff(f,rho)/rho+(S*s.diff(f,c,2)-2*c*s.diff(f,c))/rho**2
sub3=s.diff(sub[s.diff(p,c,2)],c).subs(sub)
val=s.factor(lap(h1).subs(s.diff(p,c,3),sub3).subs(sub));print('harmonic contraction',val);assert val==0
print('EXACT SYMBOLIC FIRST-ORDER P2 CONTINUATION PASSED')
