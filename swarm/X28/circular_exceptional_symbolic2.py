"""Additional augmented minors on the entire P=2,z=nu stratum."""
import pickle,sympy as s,time
start=time.time();r=pickle.load(open('swarm/X28/runs/circular_exceptional_symbolic.pkl','rb'));raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n4.pkl','rb'))
z,c,k2,t2,nu,P=s.symbols('z b2c k2 t2 nu P');sub=r['sub'];F=r['F'];M0=r['matrix'];gcdpoly=s.Poly(r['resultant'],nu).monic()
# Remove the known excluded nu=0 divisor before looking for common exceptional transforms.
while gcdpoly.eval(0)==0:gcdpoly=s.div(gcdpoly,s.Poly(nu,nu))[0]
print('initial resultant degree',gcdpoly.degree(),flush=True)
minors=[]
for n,rs in raw['constraints']:
 if n!=4:continue
 for key,x in sorted(rs.items()):
  if key[2:]!=(2,2):continue
  ex=s.cancel(s.expand(x/s.I if x.has(s.I) else x).subs({z:nu,P:2}).subs(sub,simultaneous=True))
  po=s.Poly(ex,k2,t2);line=[s.factor(s.rem(po.coeff_monomial(v),F.as_expr(),c)) for v in [k2,t2,1]]
  M=s.Matrix([list(M0.row(0)),list(M0.row(1)),line]);rem=s.factor(s.rem(M.det(),F.as_expr(),c));N,den=s.fraction(rem)
  res=s.factor(s.resultant(F.as_expr(),N,c));rn,rd=s.fraction(res)
  gcdpoly=s.gcd(gcdpoly,s.Poly(rn,nu));print('row',key,'det remainder',rem,'seconds',time.time()-start,flush=True)
  print('resultant factor',res,flush=True)
  print('common resultant gcd',s.factor(gcdpoly.as_expr()),'seconds',time.time()-start,flush=True)
  minors.append({'row':key,'matrix':M,'det_remainder':rem,'resultant':res})
  pickle.dump({'base':r,'extra_minors':minors,'gcd':gcdpoly},open('swarm/X28/runs/circular_exceptional_symbolic2.pkl','wb'))
  if gcdpoly.degree()==0:raise SystemExit(0)
