"""Specialize before dividing at eta=-1, P=2, z=nu=1/4."""
import pickle,sympy as s
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.pkl','rb'))
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
E={n:[s.factor(s.expand(c/s.I if c.has(s.I) else c).subs({z:s.Rational(1,4),nu:s.Rational(1,4),P:2})) for key,c in rs.items() if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rs in raw['constraints']}
sub={b20:s.Rational(-505,32)}
print('order2 after b20', [s.factor(e.subs(sub)) for e in E[2]],flush=True)
e3=[s.factor(e.subs(sub)) for e in E[3]]
A,b=s.linear_eq_to_matrix(e3,[b31,b33,j,I4]);print('order3 rank',A.rank(),'aug',A.row_join(b).rank(),flush=True)
for w in A.T.nullspace():print('order3 compatibility',s.factor((w.T*b)[0]),flush=True)
sol=s.solve(e3,[b31,b33,j,I4],dict=True);print('order3 solutions',sol,flush=True)
for i,so in enumerate(sol):
 ss={**sub,**so};e4=[s.factor(e.subs(ss)) for e in E[4]]
 print('branch',i,'order4 equations',e4,flush=True)
 unknown=[x for x in [b31,b33,j,I4,b2c,b40,b42,b44,P2] if x not in ss]
 print('remaining unknown',unknown,flush=True)
 final=s.solve(e4,unknown,dict=True)
 print('final',final,flush=True)
 for ff in final:
  full={**ss,**ff};full={k:s.factor(v.subs(full)) for k,v in full.items()}
  print('full',full,flush=True)
  pickle.dump({'sub':full,'eta':-1,'nu':s.Rational(1,4),'P':2,'z':s.Rational(1,4)},open('swarm/X28/runs/circular_exceptional_seed.pkl','wb'))
