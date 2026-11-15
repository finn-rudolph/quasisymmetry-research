import pickle,sympy as s
r=pickle.load(open('swarm/X28/runs/circular_exact_branch.pkl','rb'))
for k,v in r['sub'].items():print(k,'=',s.factor(v))
