import sympy as sp
m,e,v,c=sp.symbols('m e v c',positive=True)
m1,e1,v1,K1,a1=sp.symbols('m1 e1 v1 K1 a1')
L=1/sp.sqrt(e**2+v+v**2/4)
K=L*(1-v/2); P=2*L/m; A2=m*L**2*v*(1-e**2)
P1=sp.Rational(3,2)*P**2
Kl=sp.diff(K,e)*e1+sp.diff(K,v)*v1
Pl=sp.diff(P,m)*m1+sp.diff(P,e)*e1+sp.diff(P,v)*v1
al=sp.diff(A2,m)*m1+sp.diff(A2,e)*e1+sp.diff(A2,v)*v1
eqs=[sp.Eq(Pl,P1), sp.Eq(2*Kl-P*al/2, 4*K*P-P1*A2), sp.Eq(-2*A2*Kl+K*al, 2-2*K**2)]
sol=sp.solve(eqs,[m1,e1,v1],dict=True)[0]
for k in sol: print(k,'=',sp.factor(sp.simplify(sol[k])))

# closure: D q^{3/2} = r [c(1+v) + e c^2/2 + e/2] with D = De e1 + Dv v1 + lam f
lam,r=sp.symbols('lam r')
E1,V1,M1=sol[e1],sol[v1],sol[m1]
Dq = E1*c*(4+3*v+2*e*c)/2 + V1*(2+v)/2 + lam*(v+2*e*c)*(1+v+e*c)
Rq = r*(c*(1+v) + e*c**2/2 + e/2)
pol = sp.Poly(sp.expand(Dq-Rq), c)
s2 = sp.solve(pol.coeffs(), [lam, r], dict=True)
print('closure ansatz', s2)
if s2:
    print('lam =', sp.simplify(s2[0][lam]), ' m1/(2m) =', sp.simplify(M1/(2*m)))
