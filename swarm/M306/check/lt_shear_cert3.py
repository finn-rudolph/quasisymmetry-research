import sympy as sp, time
P,m,e,v,sv,W,U,C,S,e1,v1,mu,K,A2,a1,al=sp.symbols('P m e v sv W U C S e1 v1 mu K A2 a1 al')
G=(a1*(m*U-A2)+2*A2*(A2*P-2*K))/(P*m**2*sv*(m*U-A2)**2*W*(1-e*C))
RHS=P/2*(-(sv/2)*(U*(C*U-2*e)/(1-e**2))/((v+U)*W)*e1+U/(2*sv*((v+U)*W))*v1)
ka=-P**3*m**2*v**2/8; kb=P/(2*(e**2-1))
QD=e1*(ka/sv*(C/((U-al)*W)+e*S**2*U**2/((1-e**2)*(U-al)**2*W)+e*S**2*U**2/(2*(1-e**2)*(U-al)*W**3))+kb*sv*(C/W+e*S**2*U**2/(2*(1-e**2)*W**3)))
DEN=P*m**2*sv**2*(m*U-A2)**2*W**3*(1-e*C)*(1-e**2)*(v+U)*(U-al)**2*(e**2-1)*8
t=time.time()
def termwise(E):
    return sum(sp.cancel(tm*DEN) for tm in sp.expand(E).as_ordered_terms())
NUM=sp.expand(sp.cancel(G*DEN)-termwise(RHS)-termwise(QD))
print('NUM den', sp.factor(sp.denom(sp.together(NUM))), 'terms', len(NUM.as_ordered_terms()), time.time()-t)
# triangular elimination: (var, rel) ; rel = lhs - rhs of the Lean hypothesis
rels=[('ha1',a1, 4*a1-(2*P*(sp.Rational(3,2)*P**2)*m**3*v*(1-e**2)+3*P**2*m**2*(mu*m)*v*(1-e**2)+P**2*m**3*v1*(1-e**2)-2*P**2*m**3*v*e*e1)),
      ('R0',v1, v1*(2+v)+mu*v*(1+v)-2*e*e1-2*e**2*mu),
      ('R1',mu, v*e1+e*(2+v)*mu),
      ('hS1',K, 4*K-P*m*(2-v)),
      ('hS3',A2, 4*A2-P**2*m**3*v*(1-e**2)),
      ('hal',al, 4*al-P**2*m**2*v*(1-e**2)),
      ('hSC',S, S**2+C**2-1),
      ('hW2',W, W**2-(v+U)),
      ('hsv2',sv, sv**2-v),
      ('R2',e1, P*m**2*(v**2-4*e**2)*e1-8*e*(v+2)),
      ('hUC',C, U*(1-e*C)-(1-e**2)),
      ('hS2',P, P**2*m**2*(v**2+4*v+4*e**2)-16)]
r=NUM; Ms=[]; Qs=[]
for name,var,rel in rels:
    rel=sp.expand(rel)
    q,rr=sp.pdiv(r,rel,var)
    lc=sp.LC(sp.Poly(rel,var)); k=sp.Poly(r,var).degree()-sp.Poly(rel,var).degree()+1
    if sp.Poly(r,var).degree()<sp.Poly(rel,var).degree(): k=0; q=0; rr=r
    Ms.append((name,lc,k)); Qs.append((name,sp.expand(q)))
    r=sp.expand(rr)
    print(name,'k',k,'lc',lc,'rem terms',len(r.as_ordered_terms()) if r!=0 else 0,'q terms',len(sp.expand(q).as_ordered_terms()) if q!=0 else 0)
print('final remainder zero:', r==0)

import pickle
pickle.dump((NUM,Ms,Qs),open('/tmp/claude-1000/m306cert.pkl','wb')) if False else None
