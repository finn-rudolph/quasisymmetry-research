"""Continue z=0 after its necessary order-three pressure relation."""
import pickle,sympy as s
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
raw=pickle.load(open('swarm/X28/runs/audit_z0_explore.pkl','rb'));E=raw['E']
Ap=2*nu**4+14*nu**2-3;Bp=nu**6-14*nu**4-10*nu**2+6
print('pressure coefficient gcd',s.gcd(Ap,Bp),flush=True)
sub={P:-Bp/Ap}
sub.update({v:s.factor(c.subs(sub)) for v,c in raw['sub2'].items()})
e3=[s.factor(e.subs(sub,simultaneous=True)) for e in E[3]]
A3,r3=s.linear_eq_to_matrix(e3,[b31,b33,I4])
print('order3 selected determinant',s.factor(A3[:3,:].det()),flush=True)
sol=A3[:3,:].inv()*r3[:3,:]
sub.update({v:s.factor(c) for v,c in zip([b31,b33,I4],sol)})
assert all(s.factor(e.subs(sub,simultaneous=True))==0 for e in E[3])
print('sub3',sub,flush=True)
e4=[s.factor(e.subs(sub,simultaneous=True)) for e in E[4]]
A4,r4=s.linear_eq_to_matrix(e4,[b40,b42,b44,P2,j])
det=s.factor(A4.det());print('order4 five-by-five determinant',det,flush=True)
print('order4 nullspace',A4.T.nullspace(),flush=True)
pickle.dump({'sub3':sub,'E':E,'e4':e4,'A4':A4,'r4':r4,'det4':det},open('swarm/X28/runs/audit_z0_stage4.pkl','wb'))
