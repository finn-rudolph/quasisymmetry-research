import pickle,sympy as s
raw=pickle.load(open('swarm/X28/runs/circular_solve_reduced.pkl','rb'))
b40,b42,b44,P2,z=s.symbols('b40 b42 b44 P2 z')
A,b=s.linear_eq_to_matrix(raw['e4'],[b40,b42,b44,P2])
for w in A.T.nullspace():
 c=s.factor((w.T*b)[0]);print('compatibility',c,flush=True)
 num,den=s.fraction(c);print('numerator factor',s.factor(num),'denominator factor',s.factor(den),flush=True)
 print('roots',s.polys.polytools.intervals(num,eps=s.Rational(1,10)**10),flush=True)
 print('numeric roots',s.nroots(num,maxsteps=200),flush=True)
 # root factors plus full prior substitutions stored for exact extension.
pickle.dump({'sub3':raw['sub3'],'A':A,'b':b,'compatibility':c},open('swarm/X28/runs/circular_compat.pkl','wb'))
