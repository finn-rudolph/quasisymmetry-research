import sympy as sp, time
P,m,e,v,sv,W,U,S,e1=sp.symbols('P m e v sv W U S e1')
C=(U-1+e**2)/(e*U); d=(1-e**2)/U
al=P**2*m**2*v*(1-e**2)/4
mu=-v*e1/(e*(2+v)); v1=(2*e*e1+mu*(2*e**2-v-v**2))/(2+v)
K=P*m*(2-v)/4; P1=sp.Rational(3,2)*P**2
a1=(2*P*P1*m**3*v*(1-e**2)+3*P**2*m**2*(mu*m)*v*(1-e**2)+P**2*m**3*v1*(1-e**2)-2*P**2*m**3*v*e*e1)/4
G=2*U*(a1*m*(U-al)/2+m*al*(m*al*P-2*K))/(P*m**4*sv*(1-e**2)*(U-al)**2*W)
Ue=U*(C*U-2*e)/(1-e**2)
RHS=P/2*(-(sv/2)*Ue/((v+U)*W)*e1+U/(2*sv*((v+U)*W))*v1)
ka=-P**3*m**2*v**2/8; kb=P/(2*(e**2-1))
Up=-e*S*U**2/(1-e**2)
QD=e1*(ka/sv*(C/((U-al)*W)-S*Up/((U-al)**2*W)-S*Up/(2*(U-al)*W**3))+kb*sv*(C/W-S*Up/(2*W**3)))
ex=sp.together(G-RHS-QD)
num=sp.expand(sp.numer(ex)); den=sp.denom(ex)
print('num terms',len(num.as_ordered_terms()))
print('den',sp.factor(den))
r=num
for var,rel in [(sv,sv**2-v),(W,W**2-(v+U)),(S,e**2*U**2*S**2-(e**2*U**2-(U-1+e**2)**2))]:
    r=sp.expand(sp.prem(sp.expand(r),sp.expand(rel),var)); print('after',var,len(r.as_ordered_terms()) if r!=0 else 0)
r=sp.expand(sp.prem(r,sp.expand(P*m**2*(v**2-4*e**2)*e1-8*e*(v+2)),e1)); print('after e1',len(r.as_ordered_terms()) if r!=0 else 0)
r=sp.expand(sp.rem(r,sp.expand(P**2*m**2*(v**2+4*v+4*e**2)-16),P)); print('after P',r==0)
