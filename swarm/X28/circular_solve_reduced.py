import pickle,sympy as s,time
raw=pickle.load(open('swarm/X28/runs/circular_reduced_e1.pkl','rb'))
zs=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2');z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2=zs
E={n:[s.expand(c/s.I if c.has(s.I) else c) for key,c in rr.items() if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rr in raw['constraints']}
sub={b20:s.solve(E[2][0],b20)[0]}
eq=[s.factor(e.subs(sub)) for e in E[2]]
sub[b2c]=s.solve([e for e in eq if e!=0][0],b2c)[0]
print('order2',sub,flush=True)
e3=[s.factor(e.subs(sub)) for e in E[3]]
sol=s.solve(e3,[b31,b33,j,I4],dict=True)
print('order3',sol,flush=True)
if not sol:raise SystemExit
sub.update(sol[0]);sub={k:s.factor(v.subs(sub)) for k,v in sub.items()}
e4=[s.factor(e.subs(sub)) for e in E[4]]
print('e4 count',len(e4),flush=True)
# Linear equations in high profiles at fixed z.
A,b=s.linear_eq_to_matrix(e4,[b40,b42,b44,P2,I4])
print('rank',A.rank(),'augmented rank',A.row_join(b).rank(),flush=True)
sol4=s.linsolve((A,b),[b40,b42,b44,P2,I4]);print('sol4',sol4,flush=True)
print('rref augmented')
RR,piv=A.row_join(b).rref();print('pivots',piv)
for row in RR.tolist():print([s.factor(a) for a in row],flush=True)
pickle.dump({'raw':raw,'sub3':sub,'e4':e4,'augmented_rref':RR},open('swarm/X28/runs/circular_solve_reduced.pkl','wb'))
