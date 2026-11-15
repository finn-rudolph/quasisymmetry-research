"""Symbolic-nu exceptional P=2,z=nu stratum; lightweight exact elimination."""
import pickle,sympy as s,time
start=time.time()
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.pkl','rb'));quad=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n3.pkl','rb'))
z,b20,c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
special={z:nu,P:2}
E={n:[s.factor(s.expand(x/s.I if x.has(s.I) else x).subs(special)) for key,x in rs.items() if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rs in raw['constraints']}
sub={b20:s.Rational(1,4)-nu**2/2-1/nu**2}
assert not any(s.factor(e.subs(sub)) for e in E[2])
e3=[s.factor(e.subs(sub)) for e in E[3]]
A,b=s.linear_eq_to_matrix(e3,[b31,b33,j,I4]);det3=s.factor(A.det());print('order3det',det3,'seconds',time.time()-start,flush=True)
sol=A.inv()*b
for sym,v in zip([b31,b33,j,I4],sol):sub[sym]=s.factor(v)
sub3=dict(sub)
print('sub3',sub,'seconds',time.time()-start,flush=True)
e4=[s.factor(e.subs(sub)) for e in E[4]]
A,b=s.linear_eq_to_matrix(e4,[b40,b42,b44,P2]);AA=A[:4,:];bb=b[:4,:];det4=s.factor(AA.det());print('order4det',det4,'seconds',time.time()-start,flush=True)
sol4=AA.inv()*bb
for sym,v in zip([b40,b42,b44,P2],sol4):sub[sym]=s.factor(v)
compat=s.factor(e4[4].subs(sub));num,den=s.fraction(compat)
content,F=s.Poly(num,c).primitive();print('compat content',s.factor(content),'den',s.factor(den),'F',F.as_expr(),'seconds',time.time()-start,flush=True)
checkpoint={'sub':sub,'sub3':sub3,'F':F,'det3':det3,'det4':det4,'den':den,'content':content}
pickle.dump(checkpoint,open('swarm/X28/runs/circular_exceptional_symbolic.pkl','wb'))
M=[]
for n,rs in quad['constraints']:
 for key,x in sorted(rs.items()):
  if key[2:]!=(2,2):continue
  ex=s.cancel(s.expand(x/s.I if x.has(s.I) else x).subs(special).subs(sub3,simultaneous=True))
  po=s.Poly(ex,k2,t2);assert po.total_degree()<=1
  M.append([s.factor(po.coeff_monomial(v)) for v in [k2,t2,1]])
M=s.Matrix(M);D=s.factor(M.det());rem=s.factor(s.rem(D,F.as_expr(),c));N,nd=s.fraction(rem)
print('augmented remainder',rem,'seconds',time.time()-start,flush=True)
checkpoint.update(matrix=M,det_remainder=rem)
pickle.dump(checkpoint,open('swarm/X28/runs/circular_exceptional_symbolic.pkl','wb'))
resultant=s.factor(s.resultant(F.as_expr(),N,c))
print('resultant',resultant,'seconds',time.time()-start,flush=True)
checkpoint['resultant']=resultant
pickle.dump(checkpoint,open('swarm/X28/runs/circular_exceptional_symbolic.pkl','wb'))
