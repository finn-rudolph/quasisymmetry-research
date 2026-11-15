"""Exact Q verification of the necessary branch, independent of modular vanishing."""
import pickle,sympy as s,time
raw=pickle.load(open('swarm/X28/runs/circular_reduced_e1.pkl','rb'));branch=pickle.load(open('swarm/X28/runs/circular_exact_branch.pkl','rb'))
sub=branch['sub'];F=branch['F'];z=F.gens[0];count=0;start=time.time()
for n,rs in raw['constraints']:
 for key,c in sorted(rs.items()):
  if not ((key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)):continue
  ex=s.cancel(c.subs(sub,simultaneous=True));num,den=s.fraction(ex)
  rem=s.rem(num,F.as_expr(),z)
  assert rem==0,(n,key,s.factor(rem))
  assert s.gcd(s.Poly(den,z),F).degree()==0
  count+=1
  print('exact Q residual',n,key,'zero modulo F; denominator coprime',flush=True)
print('checked',count,'scalar equations; gcd(F,Fprime)',s.gcd(F,F.diff()).as_expr(),'seconds',time.time()-start,flush=True)
