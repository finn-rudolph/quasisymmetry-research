import sympy as sp, time
P,m,e,v,sm,sv,se,W,C,S,e1=sp.symbols('P m e v sm sv se W C S e1')
d=1-e*C; U=(1-e**2)/d; y=(C-e)/d
A=P*m/2*sm*sv*se
mu=-v*e1/(e*(2+v)); v1=(2*e*e1+mu*(2*e**2-v-v**2))/(2+v)
K=P*m*(2-v)/4; P1=sp.Rational(3,2)*P**2
A1=(2*P*P1*m**3*v*(1-e**2)+3*P**2*m**2*(mu*m)*v*(1-e**2)+P**2*m**3*v1*(1-e**2)-2*P**2*m**3*v*e*e1)/(8*A)
x=m*(1+e*y)
G=((A1*1-0*A/2)*(x*1-A**2)+A*(A**2*P-2*1*K))/((x*1-A**2)**2*(sm*W))*(se/d)
Ue=(-2*e*d+(1-e**2)*C)/d**2
RHS=P/2*(-(sv/2)*Ue/((v+U)*W)*e1+U/(2*sv*((v+U)*W))*v1)
al=P**2*m**2*v*(1-e**2)/4
ka=-P**3*m**2*v**2/8; kb=P/(2*(e**2-1))
Up=-(1-e**2)*e*S/d**2
QD=e1*(ka/sv*(C/((U-al)*W)-S*Up/((U-al)**2*W)-S*Up/(2*(U-al)*W**3))+kb*sv*(C/W-S*Up/(2*W**3)))
t0=time.time()
ex=sp.together(G-RHS-QD)
num=sp.expand(sp.numer(ex)); den=sp.denom(ex)
print('num terms',len(num.as_ordered_terms()),'time',time.time()-t0)
print('den',sp.factor(den))
rels=[(sm,sm**2-m),(sv,sv**2-v),(se,se**2-(1-e**2)),(S,S**2-(1-C**2)),(W,W**2*d-(v*d+1-e**2))]
r=num
for var,rel in rels:
    r=sp.rem(sp.expand(r),sp.expand(rel),var) if var!=W else sp.prem(sp.expand(r),sp.expand(rel),var)
    r=sp.expand(r)
    print('after',var,len(r.as_ordered_terms()) if r!=0 else 0)
r2=sp.prem(r,sp.expand(P*m**2*(v**2-4*e**2)*e1-8*e*(v+2)),e1)
r2=sp.expand(r2); print('after e1',len(r2.as_ordered_terms()) if r2!=0 else 0)
r3=sp.rem(r2,sp.expand(P**2*m**2*(v**2+4*v+4*e**2)-16),P); r3=sp.expand(r3)
print('after P', r3==0, len(r3.as_ordered_terms()) if r3!=0 else 0)
