import pickle,json,sympy as s
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4')
raw=pickle.load(open('swarm/X28/runs/circular_reduced_e1.pkl','rb'));base=pickle.load(open('swarm/X28/runs/circular_solve_reduced.pkl','rb'));cert=json.load(open('swarm/X28/runs/circular_certificate.json'))
E={n:[s.expand(c/s.I if c.has(s.I) else c) for key,c in rs.items() if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rs in raw['constraints']}
print('z=1/4 equations order2:',[s.factor(e.subs({z:s.Rational(1,4),b20:s.Rational(5,32)})) for e in E[2]],flush=True)
e3=[s.factor(e.subs({z:0,b20:s.Rational(5,32),b2c:s.Rational(-19,4)})) for e in E[3]]
A,b=s.linear_eq_to_matrix(e3,[b31,b33,j,I4]);print('z=0 rank',A.rank(),A.row_join(b).rank())
for w in A.T.nullspace():print('z=0 left',list(w),'compatibility',(w.T*b)[0])
e4=[s.factor(e.subs(z,s.Rational(-1,2))) for e in base['e4']]
A,b=s.linear_eq_to_matrix(e4,[b40,b42,b44,P2]);print('z=-1/2 rank',A.rank(),A.row_join(b).rank())
for w in A.T.nullspace():print('z=-1/2 left',list(w),'compatibility',(w.T*b)[0])
p=cert['prime'];fm=cert['modulus_ascending'];f=s.Poly(sum(c*z**i for i,c in enumerate(fm)),z,modulus=p)
def powmod(a,n):
 out=s.Poly(1,z,modulus=p)
 while n:
  if n&1:out=(out*a)%f
  a=(a*a)%f;n//=2
 return out
zz=s.Poly(z,z,modulus=p)
r8=powmod(zz,p**8);h=(powmod(zz,p**4)-zz)%f
print('Rabin z^(107^8) residue',r8.as_expr(),'gcd',s.gcd(h,f).as_expr())
u=s.invert(h,f)
print('Rabin h ascending',[int(h.nth(i))%p for i in range(8)])
print('Rabin inverse h ascending',[int(u.nth(i))%p for i in range(8)])
assert (h*u)%f==s.Poly(1,z,modulus=p)
assert r8==zz
