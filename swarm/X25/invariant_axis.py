"""Exact invariant strain recurrences at an elliptic circular magnetic axis."""
import argparse
import json
from pathlib import Path
import sympy as s
from sympy.polys.matrices import DomainMatrix

ap=argparse.ArgumentParser(); ap.add_argument('--degree',type=int,default=4); ap.add_argument('--c',default='c'); ap.add_argument('--verify',default=''); ap.add_argument('--exception',action='store_true'); args=ap.parse_args()
x,y=s.symbols('x y'); c=s.Symbol('c',real=True) if args.c=='c' else s.Rational(args.c); R=1+x
psi=(R**2-1)**2+c*R**2*y**2
pr,pz=s.diff(psi,x),s.diff(psi,y)
N=args.degree; inds=[(i,j) for n in range(N+1) for i in range(n+1) for j in [n-i]]
vs=s.symbols('v:'+str(3*len(inds))); A,E,Z=[sum(vs[k*len(inds)+j]*x**i*y**l for j,(i,l) in enumerate(inds)) for k in range(3)]
eq=[R*s.diff(A,x)+A+R*s.diff(Z,y),2*pz*s.diff(A,x)+R*s.diff(E,x)-pr*(s.diff(A,y)+s.diff(Z,x)),pz*(s.diff(A,y)+s.diff(Z,x))+R*s.diff(E,y)-2*pr*s.diff(Z,y),R**2*(pz*s.diff(E,x)-pr*s.diff(E,y))+2*A]
# All unknowns through order N; PDE through N-1. Remove axial Killing freedoms,
# and normalize the only possible non-Killing leading shear.
rows=[]
for f in eq:
 p=s.Poly(s.expand(f),x,y)
 rows.extend(p.coeff_monomial(x**i*y**j) for i,j in inds if i+j<N)
rows += [A.subs({x:0,y:0}),E.subs({x:0,y:0}),Z.subs({x:0,y:0}),s.diff(Z,x).subs({x:0,y:0})-1]
M,b=s.linear_eq_to_matrix(rows,vs)
print('degree',N,'shape',M.shape,'c',c,flush=True)
if args.exception:
 poly=7040*c**3-35248*c**2+32229*c-9472
 assert s.Poly(poly,c).is_irreducible
 alpha=s.CRootOf(poly,0); K=s.QQ.algebraic_field(alpha)
 dm=DomainMatrix.from_Matrix(M.row_join(b).subs(c,alpha)).convert_to(K)
 dmM=dm.extract(range(M.rows),range(M.cols)); dmB=dm.extract(range(M.rows),[M.cols])
 rank=dmM.rank(); augrank=dm.rank()
 print('exact algebraic field',K,'rank',rank,'augmented_rank',augrank,flush=True)
 if augrank>rank:
  for row in dmM.transpose().nullspace().to_list():
   val=sum((a*bb[0] for a,bb in zip(row,dmB.to_list())),K.zero)
   if val:
    qp=s.Matrix([K.to_sympy(a/val).subs(alpha,c) for a in row])
    assert all(s.rem(a,poly,c)==0 for a in qp.T*M)
    assert s.rem((qp.T*b)[0]-1,poly,c)==0
    path=Path(__file__).parent/'runs'/'invariant_axis_cubic_certificate.json'
    path.write_text(json.dumps({'degree':N,'shape':list(M.shape),'minimal_polynomial':str(poly),'rank':rank,'augmented_rank':augrank,'left_null_mod_polynomial':[str(a) for a in qp]},indent=2)+'\n')
    print('verified exact polynomial-remainder contradiction; certificate',str(path),flush=True)
    break
 raise SystemExit(0)
if args.verify:
 data=json.loads(Path(args.verify).read_text()); obs=[]
 assert data['degree']==N and data['shape']==list(M.shape)
 if 'left_null_mod_polynomial' in data:
  poly=s.sympify(data['minimal_polynomial'],locals={'c':c})
  q=s.Matrix([s.sympify(a,locals={'c':c}) for a in data['left_null_mod_polynomial']])
  assert all(s.rem(a,poly,c)==0 for a in q.T*M)
  assert s.rem((q.T*b)[0]-1,poly,c)==0
  print('verified exact polynomial-remainder contradiction modulo',poly,flush=True)
  raise SystemExit(0)
 for cert in data['certificates']:
  q=s.Matrix([s.sympify(a,locals={'c':c}) for a in cert['left_null']]); ob=s.sympify(cert['obstruction'],locals={'c':c})
  assert all(s.cancel(a)==0 for a in q.T*M)
  assert s.cancel((q.T*b)[0]-ob)==0
  obs.append(ob)
 assert s.cancel(s.gcd_list(obs)-s.sympify(data['gcd'],locals={'c':c}))==0
 print('verified',len(obs),'polynomial left-null certificates; gcd',s.factor(s.gcd_list(obs)),flush=True)
 raise SystemExit(0)
sol=s.linsolve((M,b),vs)
print('consistent',sol is not s.EmptySet,flush=True)
if sol is not s.EmptySet:
 t=next(iter(sol)); print('free',len(set().union(*(q.free_symbols for q in t))-{c}),flush=True)
 print('low',[(str(v),str(q)) for v,q in zip(vs,t) if q!=v and v in vs[:len(inds)]],flush=True)
elif args.c=='c':
 obs=[]; cert=[]
 basis=DomainMatrix.from_Matrix(M.T).to_field().nullspace().to_Matrix()
 for row in basis.tolist():
  q=s.Matrix(row)
  den=s.lcm([s.denom(s.cancel(a)) for a in q]); qp=q.applyfunc(lambda a:s.cancel(a*den))
  content=s.gcd_list([a for a in qp if a!=0]); qp=qp.applyfunc(lambda a:s.cancel(a/content))
  ob=s.factor((qp.T*b)[0])
  if ob!=0:
   assert all(s.cancel(a)==0 for a in qp.T*M)
   obs.append(ob); cert.append({'left_null':[str(a) for a in qp],'obstruction':str(ob)}); print('obstruction',ob,flush=True)
 print('gcd',s.factor(s.gcd_list(obs)),flush=True)
 path=Path(__file__).parent/'runs'/f'invariant_axis_degree{N}_certificate.json'
 path.write_text(json.dumps({'degree':N,'shape':list(M.shape),'variables':[str(v) for v in vs],'indices':inds,'certificates':cert,'gcd':str(s.factor(s.gcd_list(obs)))},indent=2)+'\n')
 print('certificate',str(path),flush=True)
