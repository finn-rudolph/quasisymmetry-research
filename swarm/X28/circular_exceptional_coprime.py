"""Small modular Bezout certificate for the two symbolic exceptional resultants."""
import pickle,sympy as s,json
r1=pickle.load(open('swarm/X28/runs/circular_exceptional_symbolic.pkl','rb'));r2=pickle.load(open('swarm/X28/runs/circular_exceptional_symbolic2.pkl','rb'));nu,w=s.symbols('nu w')
a=s.Poly(r1['resultant'],nu).primitive()[1];b=s.Poly(r2['extra_minors'][0]['resultant'],nu).primitive()[1]
while a.eval(0)==0:a=s.div(a,s.Poly(nu,nu))[0]
while b.eval(0)==0:b=s.div(b,s.Poly(nu,nu))[0]
def evenpoly(a):
 assert all(i[0]%2==0 for i,c in a.terms())
 return s.Poly(sum(c*w**(i[0]//2) for i,c in a.terms()),w)
a,b=evenpoly(a),evenpoly(b)
p=next(prime for prime in s.primerange(101,300) if int(a.LC())%prime and int(b.LC())%prime and s.gcd(s.Poly(a,w,modulus=prime),s.Poly(b,w,modulus=prime)).degree()==0)
ap,bp=s.Poly(a,w,modulus=p),s.Poly(b,w,modulus=p);u,v,g=s.gcdex(ap,bp);assert g.as_expr()==1;assert u*ap+v*bp==g
arr=lambda f:[int(f.nth(i))%p for i in range(f.degree()+1)]
cert={'prime':int(p),'A':arr(ap),'B':arr(bp),'u':arr(u),'v':arr(v)}
print('degrees',a.degree(),b.degree(),'prime',p,'leading modprime',int(a.LC())%p,int(b.LC())%p)
for key in ('A','B','u','v'):print(key,cert[key])
print('u*A+v*B=1 exact in Fp[w]')
json.dump(cert,open('swarm/X28/runs/circular_exceptional_coprime.json','w'),indent=2)
