"""Exact elimination on the restricted family; rational identities saved."""
import sympy as s,json
D=json.load(open('swarm/X14/runs/selfsimilar_equations.json'))
g,h,P,k,j=s.symbols('g h P k j');vs=[g,h,P,k,j];eqs={}
for n in range(3,7):
 groups={}
 for m,c in D[f'phi{n}']:
  if m[1]<=0:continue
  key=tuple(m[:2]);expr=2*s.I*s.sympify(c)*s.prod(v**e for v,e in zip(vs,m[2:]))
  groups[key]=groups.get(key,0)+expr
 eqs[n]={key:s.factor(ex) for key,ex in groups.items()}
for key,ex in eqs[3].items():print('Phi3',key,ex,flush=True)
sol=s.solve(list(eqs[3].values()),g,dict=True);print('Phi3 solution',sol,flush=True)
subs=sol[0]
for n in range(4,7):
 print('ORDER',n,flush=True)
 reduced=[]
 for key,ex in eqs[n].items():
  re=s.factor(ex.subs(subs));print(key,re,flush=True);reduced.append(re)
 if n==4:
  polys=[s.fraction(re)[0] for re in reduced]
  G=s.groebner(polys,g,h,P,k,j,order='lex');print('phi4 GB',list(G),flush=True)
text=[]
for n,groups in eqs.items():
 for key,ex in groups.items():text.append(f'Phi{n} t^{key[0]} sin({key[1]} z): {ex}')
open('swarm/X14/runs/selfsimilar_factored.txt','w').write('\n'.join(text)+'\n')
