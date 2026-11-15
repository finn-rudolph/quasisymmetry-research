"""Specialize before dividing at eta=-1, P=2, z=nu=1/4; no radicals."""
import pickle,sympy as s,itertools
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.pkl','rb'))
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
special={z:s.Rational(1,4),nu:s.Rational(1,4),P:2}
E={n:[s.factor(s.expand(c/s.I if c.has(s.I) else c).subs(special)) for key,c in rs.items() if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rs in raw['constraints']}
sub={b20:s.Rational(-505,32)}
assert not any(s.factor(e.subs(sub)) for e in E[2])
e3=[s.factor(e.subs(sub)) for e in E[3]]
sol=s.solve(e3,[b31,b33,j,I4],dict=True);assert len(sol)==1;sub.update(sol[0])
print('order3',sub,flush=True)
e4=[s.factor(e.subs(sub)) for e in E[4]]
A,b=s.linear_eq_to_matrix(e4,[b40,b42,b44,P2])
rows=next(ids for ids in itertools.combinations(range(5),4) if A[list(ids),:].det()!=0)
AA=A[list(rows),:];bb=b[list(rows),:]
print('order4 rows',rows,'determinant',AA.det(),flush=True)
vv=AA.inv()*bb
for x,vv1 in zip([b40,b42,b44,P2],vv):sub[x]=s.factor(vv1)
remaining=[s.factor(e.subs(sub)) for e in E[4]]
F=s.Poly(s.fraction(next(e for e in remaining if e!=0))[0],b2c).primitive()[1]
if F.LC()<0:F=-F
print('compatibility F',F.as_expr(),flush=True)
print('irreducible',F.is_irreducible,'real intervals',F.intervals(),flush=True)
for x,val in sub.items():print(x,'=',val,flush=True)
for n,ee in E.items():
 for e in ee:
  num,den=s.fraction(s.cancel(e.subs(sub,simultaneous=True)))
  assert s.rem(num,F.as_expr(),b2c)==0
print('all eleven first-order equations zero modulo F over Q',flush=True)
# n<=3 second-order reduced equations already suffice if their augmented minor is nonzero.
e2=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n3.pkl','rb'))
mat=[];labs=[]
for n,rs in e2['constraints']:
 for key,c in sorted(rs.items()):
  if key[2:]!=(2,2):continue
  ex=s.expand(c/s.I if c.has(s.I) else c).subs(special)
  ex=s.cancel(ex.subs(sub,simultaneous=True))
  po=s.Poly(ex,k2,t2);assert po.total_degree()<=1
  line=[s.rem(po.coeff_monomial(v),F.as_expr(),b2c) for v in [k2,t2,1]]
  mat.append(line);labs.append((n,key))
M=s.Matrix(mat);det=s.factor(M.det());rem=s.factor(s.rem(det,F.as_expr(),b2c));print('quadratic rows',labs,flush=True)
print('quadratic augmented determinant remainder',rem,flush=True)
print('gcd with F',s.gcd(s.Poly(s.fraction(rem)[0],b2c),F).as_expr(),flush=True)
assert s.gcd(s.Poly(s.fraction(rem)[0],b2c),F).degree()==0
out={'sub':sub,'F':F,'special':special,'matrix':M,'det_remainder':rem,'rows':labs}
pickle.dump(out,open('swarm/X28/runs/circular_exceptional_seed.pkl','wb'))
