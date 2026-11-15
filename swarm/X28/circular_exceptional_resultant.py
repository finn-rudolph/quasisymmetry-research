import pickle,sympy as s
r=pickle.load(open('swarm/X28/runs/circular_exceptional_seed.pkl','rb'));F=r['F'];c=F.gens[0];N=s.fraction(s.factor(r['det_remainder']))[0]
print('resultant(F,N)=',s.resultant(F.as_expr(),N,c))
print('discriminant(F)=',s.discriminant(F.as_expr(),c))
