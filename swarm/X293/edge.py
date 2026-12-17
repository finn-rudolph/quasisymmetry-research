"""H2 singularity at y=Y, d=-12/Y, arbitrary sign in signed coordinates."""
import sys
sys.path.insert(0,"swarm/X153")
from hnormal import *
q=Normal()
q.prepare(2,8,False)
V='a b s u v y K'.split()
Z=sp.symbols(' '.join(V))
Y,H=sp.symbols('Y H')
env={'J':sp.I,'d':-12/Y,'y':Y+Z[5]}
F=[sp.expand(expr(q,f,env)) for f in [*(q.field[j] for j in V),q.R]]
zero=dict.fromkeys(Z,0)
J=sp.Matrix(F).jacobian(Z).subs(zero)
print('J',J)
M=J[:-1,:]
print('ev',M.eigenvals())
for e,m,W in M.eigenvects():
 for w in W: print(e,w,sp.factor((J[-1:,:]*w)[0]))
A,B,C,W=sp.symbols('A B C W')
if globals().get("zero_A",False):
    A=sp.S.Zero
vals=[sp.Poly(p,*Z) for p in F]
responses={}
history=[[0] for z in Z]
from functools import lru_cache
@lru_cache(None)
def mulcoef(indices,r):
    if not indices:return int(r==0)
    return sum(history[indices[-1]][j]*mulcoef(indices[:-1],r-j) for j in range(1,r-len(indices)+2))
def rhs(p,i):
    return sp.expand(sum(c*mulcoef(tuple(k for k,a in enumerate(e) for _ in range(a)),i) for e,c in p.terms() if sum(e)>1))
for i in range(1,1+int(sys.argv[1])):
    T=M+sp.eye(7)*sp.Rational(i,2)
    free={2:[([0,0,0,0,1,0,0],A)],3:[([0,0,1,0,0,0,0],B)],6:[([0,0,0,1,-1,0,0],C),([0,0,0,0,0,0,1],W)]}.get(i,[])
    data=[-rhs(p,i) for p in vals[:-1]]
    for row,h in free:
        T=T.col_join(sp.Matrix([row]))
        data.append(h)
    ind=T.T.rref()[1]
    result=(T[ind,:].inv()*sp.Matrix([data[j] for j in ind])).applyfunc(sp.expand)
    for k,j in enumerate(history): j.append(result[k])
    assert all(sp.expand(x)==0 for x in T*result-sp.Matrix(data))
    obs=sp.factor((J[-1:,:]*result)[0]+rhs(vals[-1],i))
    responses[i]=obs
    if obs:print('R',i,obs,flush=True)
