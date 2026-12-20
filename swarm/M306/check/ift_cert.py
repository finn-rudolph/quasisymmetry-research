"""Cofactors for exists_shapePath: Vieta from three roots of the unit cubic, and the kernel of D(V)."""
import sympy as sp
K,P,A,x0,a,b=sp.symbols('K P A x0 a b')
def c(r): return r*1-A**2-r*(K-P*r/2)**2
V=(a-x0)*(b-x0)*(b-a)
s1=x0+a+b; s2=x0*a+x0*b+a*b; s3=x0*a*b
T={'T1':4*K-P*s1,'T2':4*K**2-4-P**2*s2,'T3':4*A**2+P**2*s3}
# Vieta by Lagrange interpolation (hand-derived multipliers), checked here by expansion
chk={'T1':(P*V*T['T1'], 4*(b-a)*c(x0)-4*(b-x0)*c(a)+4*(a-x0)*c(b)),
     'T2':(V*T['T2'], 4*(a+b)*(b-a)*c(x0)-4*(x0+b)*(b-x0)*c(a)+4*(x0+a)*(a-x0)*c(b)),
     'T3':(V*T['T3'], -4*a*b*(b-a)*c(x0)+4*x0*b*(b-x0)*c(a)-4*x0*a*(a-x0)*c(b))}
for k,(l,r) in chk.items(): print(k,'identity', sp.expand(l-r)==0)
m,e,v,m1,e1,v1=sp.symbols('m e v m1 e1 v1')
Xp=v**2+4*v+4*e**2
r1=(2-v)*m1-m*v1; r2=2*Xp*m1+m*(2*v+4)*v1+8*m*e*e1; r3=3*v*(1-e**2)*m1+m*(1-e**2)*v1-2*m*v*e*e1
M=sp.Matrix([[sp.diff(r,x) for x in (m1,e1,v1)] for r in (r1,r2,r3)])
print('det',sp.factor(M.det()))
adj=M.adjugate()
for i,x in enumerate((m1,e1,v1)):
    cf=[sp.factor(adj[i,j]) for j in range(3)]
    print('LEAN',x,'linear_combination (%s) * r1 + (%s) * r2 + (%s) * r3'%tuple(sp.sstr(y).replace('**','^') for y in cf))
