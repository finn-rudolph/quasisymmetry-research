import pickle,sys
import sympy as s
from reduced_top import *
obj=pickle.load(open('swarm/X6/runs/top_N6.pkl','rb')); T=obj['T']; N=obj['N']
# lower z=0 rows are generically saturated by degree N+1 modes.
zi=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==0]
zd=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]>0]
rows=list(range(N-1))+zd
U=T.extract(rows,range(N+4)); U=U.applyfunc(s.factor)
print('U rows:', ['R'+str(i) for i in range(N-1)]+[str(obj['lowerexp'][i-(N-1)]) for i in zd])
print('U shape',U.shape)
for label,sub in [('crit',{a:0,b:0}),('sigma',{a:1,b:0,t:p,r:-q})]:
    V=U.subs(sub)
    print(label,'U ranksample',V.subs({v:i+2 for i,v in enumerate(params) if v not in sub}).rank())
    print(label,'nonzero row indices',[i for i in range(V.rows) if any(V[i,j]!=0 for j in range(V.cols))])
# output formulas split chi and f, at general a,b
for i in range(U.rows):
    vals=[(j,s.factor(U[i,j])) for j in range(U.cols) if U[i,j]!=0]
    if vals: print(i,vals)
with open('swarm/X6/runs/U.pkl','wb') as f: pickle.dump((U,rows,zi),f)
