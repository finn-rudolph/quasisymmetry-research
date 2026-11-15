"""Exact invariant strain recurrences at an elliptic circular magnetic axis."""
import argparse
import sympy as s

ap=argparse.ArgumentParser(); ap.add_argument('--degree',type=int,default=4); ap.add_argument('--c',default='c'); args=ap.parse_args()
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
sol=s.linsolve((M,b),vs)
print('consistent',sol is not s.EmptySet,flush=True)
if sol is not s.EmptySet:
 t=next(iter(sol)); print('free',len(set().union(*(q.free_symbols for q in t))-{c}),flush=True)
 print('low',[(str(v),str(q)) for v,q in zip(vs,t) if q!=v and v in vs[:len(inds)]],flush=True)
elif args.c=='c':
 obs=[]
 for q in M.T.nullspace():
  den=s.lcm([s.denom(s.cancel(a)) for a in q]); qp=q.applyfunc(lambda a:s.cancel(a*den)); ob=s.factor((qp.T*b)[0])
  if ob!=0:
   assert all(s.cancel(a)==0 for a in qp.T*M)
   obs.append(ob); print('obstruction',ob,flush=True)
 print('gcd',s.factor(s.gcd_list(obs)),flush=True)
