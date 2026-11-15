"""Exact modular certificate for one fixed-parameter nearly-circular LS problem.
A finite-field certificate proves nonzero rational functions on an irreducible
Q-branch; it is not a numerical obstruction test.
"""
import pickle,sympy as s,itertools,json
raw=pickle.load(open('swarm/X28/runs/circular_solve_reduced.pkl','rb'))
co=pickle.load(open('swarm/X28/runs/circular_compat.pkl','rb'))
rr=pickle.load(open('swarm/X28/runs/circular_reduced_e2.pkl','rb'))
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2')
sub=raw['sub3'];sub[b20]=s.Rational(5,32)
A,b=s.linear_eq_to_matrix(raw['e4'],[b40,b42,b44,P2])
# First four independent equations furnish the generic branch. The fifth is F(z)=0.
rows=next(ids for ids in itertools.combinations(range(5),4) if s.factor(A[list(ids),:].det())!=0)
AA=A[list(rows),:];bb=b[list(rows),:]
print('base rows',rows,'determinant',s.factor(AA.det()),flush=True)
sol=AA.inv()*bb
for symbol,value in zip((b40,b42,b44,P2),sol):sub[symbol]=s.factor(value)
F=s.Poly(s.fraction(co['compatibility'])[0],z).primitive()[1]
if F.LC()<0:F=-F
print('F',F.as_expr(),flush=True)
print('Q irreducible',F.is_irreducible,flush=True)
# Audit singular z values before dividing.
all1=pickle.load(open('swarm/X28/runs/circular_reduced_e1.pkl','rb'))
E={n:[s.expand(c/s.I if c.has(s.I) else c) for key,c in rs.items() if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rs in all1['constraints']}
for exceptional in (s.Rational(0),s.Rational(1,4),s.Rational(-1,2),s.Rational(1,2)):
 pols=[s.factor(e.subs({z:exceptional,b20:s.Rational(5,32)})) for e in E[2]+E[3]+E[4]]
 # Groebner only 10 small equations after specialization; eliminates impossible branches.
 gb=s.groebner(pols,b2c,b31,b33,j,I4,b40,b42,b44,P2)
 print('exceptional',exceptional,'unit ideal',list(gb)==[1],flush=True)
 if list(gb)!=[1]:raise RuntimeError('exceptional branch survives')
# Find a good prime with irreducible reduction, proving irreducibility over Q too.
prime=next(p for p in list(s.primerange(101,400)) if int(F.LC())%p and s.Poly(F.as_expr(),z,modulus=p).is_irreducible)
p=int(prime);degree=F.degree();coeff=[int(c)%p for c in reversed(F.all_coeffs())];lead=pow(coeff[-1],-1,p);fm=[c*lead%p for c in coeff]
print('certificate prime',p,'monic modulus ascending',fm,flush=True)
def norm(a):return tuple((list(a)+[0]*degree)[:degree])
def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
def neg(a):return tuple(-x%p for x in a)
def mul(a,b):
 c=[0]*(2*degree-1)
 for i,x in enumerate(a):
  for k,y in enumerate(b):c[i+k]=(c[i+k]+x*y)%p
 for i in range(len(c)-1,degree-1,-1):
  cc=c[i]
  if cc:
   for k in range(degree):c[i-degree+k]=(c[i-degree+k]-cc*fm[k])%p
 return tuple(c[:degree])
zero=norm([]);one=norm([1]);alpha=norm([0,1])
def power(a,n):
 out=one
 while n:
  if n&1:out=mul(out,a)
  a=mul(a,a);n//=2
 return out
def inv(a):
 assert a!=zero
 return power(a,p**degree-2)
def rational(a):
 a=s.Rational(a);return norm([int(a.p)%p*pow(int(a.q)%p,-1,p)%p])
def epoly(expr):
 out=zero
 for c in s.Poly(expr,z).all_coeffs():out=add(mul(out,alpha),rational(c))
 return out
def erational(expr):
 nn,dd=s.fraction(s.cancel(expr));return mul(epoly(nn),inv(epoly(dd)))
vals={z:alpha}
for sym in (b20,b2c,b31,b33,b40,b42,b44,j,P2,I4):vals[sym]=erational(sub[sym])
syms=[z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4]
cache={(x,0):one for x in syms}
def multivar(expr):
 po=s.Poly(expr,*syms,domain=s.QQ);out=zero
 for mon,c in po.terms():
  term=rational(c)
  for x,k in zip(syms,mon):
   if not k:continue
   if (x,k) not in cache:cache[x,k]=power(vals[x],k)
   term=mul(term,cache[x,k])
  out=add(out,term)
 return out
mat=[];labels=[]
for n,rs in rr['constraints']:
 for key,c in sorted(rs.items()):
  if key[2:]!=(2,2):continue
  expr=s.expand(c/s.I if c.has(s.I) else c)
  po=s.Poly(expr,k2,t2)
  assert po.total_degree()<=1
  line=[multivar(po.coeff_monomial(k2)),multivar(po.coeff_monomial(t2)),multivar(po.coeff_monomial(1))]
  labels.append((n,key));mat.append(line)
assert len(mat)==6
print('quadratic rows',labels,flush=True)
def det2(a,b):return add(mul(a[0],b[1]),neg(mul(a[1],b[0])))
def det3(a,b,c):
 return add(add(mul(a[0],det2(b[1:],c[1:])),neg(mul(a[1],det2((b[0],b[2]),(c[0],c[2]))))),mul(a[2],det2(b[:2],c[:2])))
pair=next(ids for ids in itertools.combinations(range(6),2) if det2(mat[ids[0]][:2],mat[ids[1]][:2])!=zero)
tri=next(ids for ids in itertools.combinations(range(6),3) if det3(*(mat[i] for i in ids))!=zero)
print('nonzero coefficient minor rows',pair,'value',det2(mat[pair[0]][:2],mat[pair[1]][:2]),flush=True)
print('nonzero augmented minor rows',tri,'value',det3(*(mat[i] for i in tri)),flush=True)
# Verify all base/first-harmonic equations vanish modulo the branch polynomial.
for nn,rs in all1['constraints']:
 for key,c in rs.items():
  if key[3]==0 or key[3]==1:
   expr=s.expand(c/s.I if c.has(s.I) else c)
   assert multivar(expr)==zero,(nn,key)
print('all base/linear equations exactly zero in certificate field',flush=True)
cert={'prime':p,'modulus_ascending':fm,'row_labels':labels,'matrix':mat,'coefficient_minor_rows':pair,'augmented_minor_rows':tri,'augmented_minor':det3(*(mat[i] for i in tri))}
json.dump(cert,open('swarm/X28/runs/circular_certificate.json','w'),indent=2)
pickle.dump({'sub':sub,'F':F,'rows':rows},open('swarm/X28/runs/circular_exact_branch.pkl','wb'))
