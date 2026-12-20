import sympy as sp
P,m,e,v=sp.symbols('P m e v',positive=True)
m1,e1,v1=sp.symbols('m1 e1 v1')
Xp=v**2+4*v+4*e**2
S2=P**2*m**2*Xp-16
K=P*m*(2-v)/4; A2=P**2*m**3*v*(1-e**2)/4
P1=sp.Rational(3,2)*P**2
K1=(P1*m*(2-v)+P*m1*(2-v)-P*m*v1)/4
a1=(2*P*P1*m**3*v*(1-e**2)+3*P**2*m**2*m1*v*(1-e**2)+P**2*m**3*v1*(1-e**2)-2*P**2*m**3*v*e*e1)/4
E1=sp.expand(2*P*P1*m**2*Xp+2*P**2*m*m1*Xp+P**2*m**2*(2*v*v1+4*v1+8*e*e1))
E2=sp.expand(-4*K*P+2*K1+P1*A2-a1/2*P)
E3=sp.expand(2*K**2-2*A2*K1-2+K*a1)
Es=[E1,E2,E3]
xs=[m1,e1,v1]
M=sp.Matrix([[sp.diff(E,x) for x in xs] for E in Es])
c0=sp.Matrix([E.subs({m1:0,e1:0,v1:0}) for E in Es])
det=sp.factor(M.det())
print('det',det)
detr=sp.factor(sp.rem(sp.expand(M.det()),S2,P))
print('det mod S2 (in P)',detr)
R1=m*v*e1+e*(2+v)*m1
R0=m*v1*(2+v)+m1*v*(1+v)-2*m*e*e1-2*e**2*m1
adj=M.adjugate()
for name,R in [('R1',R1),('R0',R0)]:
    rho=sp.Matrix([[sp.diff(R,x) for x in xs]])
    c=(rho*adj)
    c=[sp.expand(ci) for ci in c]
    lhs=sp.expand(sum(ci*Ei for ci,Ei in zip(c,Es))-M.det()*R)
    q,r=sp.div(lhs,S2,P)
    print(name,'rem',sp.expand(r)==0)
    print(name,'c',[sp.factor(ci) for ci in c],'beta',sp.factor(q))

def lean(x):
    s=sp.sstr(sp.factor(x)).replace('**','^')
    return s
print('DET', lean(M.det()))
for name,R in [('R1',R1),('R0',R0)]:
    rho=sp.Matrix([[sp.diff(R,x) for x in xs]])
    c=[sp.expand(ci) for ci in (rho*adj)]
    lhs=sp.expand(sum(ci*Ei for ci,Ei in zip(c,Es))-M.det()*R)
    q,r=sp.div(lhs,S2,P)
    print('LEAN',name,'linear_combination (%s) * hD2 + (%s) * r2 + (%s) * r3 - (%s) * hS2'%(lean(c[0]),lean(c[1]),lean(c[2]),lean(q)))

# third relation R2: P m^2 (v^2 - 4 e^2) e1 = 8 e (v + 2)  (inhomogeneous)
R2=P*m**2*(v**2-4*e**2)*e1-8*e*(v+2)
rho=sp.Matrix([[sp.diff(R2,x) for x in xs]])
c=[sp.expand(ci) for ci in (rho*adj)]
lhs=sp.expand(sum(ci*Ei for ci,Ei in zip(c,Es))-M.det()*R2)
q,r=sp.div(lhs,S2,P)
print('R2 rem zero', sp.expand(r)==0)
print('LEAN R2 linear_combination (%s) * hD2 + (%s) * r2 + (%s) * r3 - (%s) * hS2'%(lean(c[0]),lean(c[1]),lean(c[2]),lean(q)))
