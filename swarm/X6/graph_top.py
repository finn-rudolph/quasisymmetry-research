import pickle,time,sys
import sympy as s
from reduced_top import *
from sympy.polys.matrices import DomainMatrix
obj=pickle.load(open('swarm/X6/runs/top_N6.pkl','rb')); T=obj['T']; N=obj['N']
z0=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==0]
z1=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==1]
z2=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==2]
mode=sys.argv[1] if len(sys.argv)>1 else 'crit'
sub={v:i+2 for i,v in enumerate(params) if v not in (a,b)}
if mode=='sigma':
    h,k=s.symbols('h k')
    sub={v:i+2 for i,v in enumerate(params)}; sub[p]=3+h; sub[t]=3-h; sub[q]=2+k; sub[r]=-2+k
if mode=='aligned':
    sub={b:0} # all other background variables symbolic
if mode=='w2':
    sub={v:i+2 for i,v in enumerate(params) if v not in (a,b,c[5],d[5])}
U=T[:,0:N+4].subs(sub)
W=U.extract(list(range(N-1))+z1,range(N+4)); Z=U.extract(z2,range(N+4))
start=time.time(); D=DomainMatrix.from_Matrix(W).to_field()
print('working',mode,flush=True)
Wi=D.inv().to_Matrix(); print('inverse seconds',time.time()-start,flush=True)
F=(Z*Wi).applyfunc(s.cancel)
print('graph shape',F.shape,'nonzeros',sum(v!=0 for v in F),flush=True)
for i in range(F.rows):
    for j in range(F.cols):
        if F[i,j]!=0: print('F',i,j,s.factor(F[i,j]),flush=True)
with open(f'swarm/X6/runs/graph_{mode}.pkl','wb') as fh: pickle.dump(F,fh)
print('done',time.time()-start,flush=True)
