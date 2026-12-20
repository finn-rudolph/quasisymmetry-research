import sympy as sp, time, sys
P,m,e,v,sv,W,U,C,sg,e1,v1,mu,K,A2,a1,al=sp.symbols('P m e v sv W U C sg e1 v1 mu K A2 a1 al')
G=(a1*(m*U-A2)+2*A2*(A2*P-2*K))/(P*m**2*sv*(m*U-A2)**2*W*(1-e*C))
RHS=P/2*(-(sv/2)*(U*(C*U-2*e)/(1-e**2))/((v+U)*W)*e1+U/(2*sv*((v+U)*W))*v1)
ka=-P**3*m**2*v**2/8; kb=P/(2*(e**2-1))
QD=e1*(ka/sv*(C/((U-al)*W)+e*sg*U**2/((1-e**2)*(U-al)**2*W)+e*sg*U**2/(2*(1-e**2)*(U-al)*W**3))+kb*sv*(C/W+e*sg*U**2/(2*(1-e**2)*W**3)))
DEN=P*m**2*sv**2*(m*U-A2)**2*W**3*(1-e*C)*(1-e**2)*(v+U)*(U-al)**2*(e**2-1)*8
def termwise(E):
    return sum(sp.cancel(tm*DEN) for tm in sp.expand(E).as_ordered_terms())
NUM=sp.expand(sp.cancel(G*DEN)-termwise(RHS)-termwise(QD))
print('NUM terms',len(NUM.as_ordered_terms()))
sub={a1:(2*P*(sp.Rational(3,2)*P**2)*m**3*v*(1-e**2)+3*P**2*m**2*(mu*m)*v*(1-e**2)+P**2*m**3*v1*(1-e**2)-2*P**2*m**3*v*e*e1)/4,
     K:P*m*(2-v)/4, A2:P**2*m**3*v*(1-e**2)/4, al:P**2*m**2*v*(1-e**2)/4, sg:1-C**2}
N1=sp.expand(NUM.subs(sub))
N1=sp.expand(N1.subs(U,W**2-v))
N1=sp.expand(N1.subs(v,sv**2))
print('N1 terms',len(N1.as_ordered_terms()))
vv=sv**2; UU=W**2-sv**2
rels=[('R0',v1, v1*(2+vv)+mu*vv*(1+vv)-2*e*e1-2*e**2*mu),
      ('R1',mu, vv*e1+e*(2+vv)*mu),
      ('R2',e1, P*m**2*(vv**2-4*e**2)*e1-8*e*(vv+2)),
      ('hUC',C, UU*(1-e*C)-(1-e**2)),
      ('hS2',P, P**2*m**2*(vv**2+4*vv+4*e**2)-16)]
r=N1; info=[]
for name,var,rel in rels:
    rel=sp.expand(rel)
    dr=sp.Poly(r,var).degree(); dg=sp.Poly(rel,var).degree()
    if dr<dg: info.append((name,0,0)); continue
    q,rr=sp.pdiv(r,rel,var)
    info.append((name,dr-dg+1,sp.expand(q)))
    r=sp.expand(rr)
    print(name,'k',dr-dg+1,'rem',len(r.as_ordered_terms()) if r!=0 else 0,'q',len(sp.expand(q).as_ordered_terms()))
print('zero',r==0)
