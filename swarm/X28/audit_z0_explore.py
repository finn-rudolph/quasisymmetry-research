"""Inspect the exact z=0 first-mode stratum, eta=-1 and nu!=0."""
import pickle, sympy as s
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.pkl','rb'))
E={n:[s.factor(s.expand(c/s.I if c.has(s.I) else c).subs(z,0)) for key,c in rs.items()
      if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rs in raw['constraints']}
A2,r2=s.linear_eq_to_matrix(E[2],[b20,b2c]);sol2=A2.inv()*r2
sub={v:s.factor(c) for v,c in zip([b20,b2c],sol2)}
print('order2 determinant',s.factor(A2.det()),'solution',sub,flush=True)
e3=[s.factor(e.subs(sub,simultaneous=True)) for e in E[3]]
A3,r3=s.linear_eq_to_matrix(e3,[b31,b33,j,I4])
print('order3 coefficient matrix',A3,'rhs',r3,'rank',A3.rank(),flush=True)
for w in A3.T.nullspace():
    print('left-nullvector',[s.factor(c) for c in w],flush=True)
    print('COMPATIBILITY',s.factor((w.T*r3)[0]),flush=True)
print('parametric linear solution',s.linsolve((A3,r3),[b31,b33,j,I4]),flush=True)
pickle.dump({'E':E,'sub2':sub,'A3':A3,'r3':r3},open('swarm/X28/runs/audit_z0_explore.pkl','wb'))
