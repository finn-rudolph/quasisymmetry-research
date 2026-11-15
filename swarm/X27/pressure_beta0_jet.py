"""Build and exactly verify a rational invariant pressure jet on beta=0.
Run only via swarm/sw run X27. Outputs stay under swarm/X27/runs.
"""
import sys,json
from pathlib import Path
import numpy as np
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'M19'))
from cart import Cart
from vj import Ring

class ExactRing(Ring):
    def __init__(self,N):
        super().__init__(N,p=None)
    def zero(self):
        return np.array([sp.Integer(0)]*self.n,dtype=object)
    def mul(self,a,b):
        out=self.zero()
        ia=np.flatnonzero(a); ib=np.flatnonzero(b)
        for i in ia:
            mi=self.mons[i]
            for j in ib:
                mj=self.mons[j]
                if self.deg[i]+self.deg[j]>self.N: continue
                k=self.idx[tuple(mi[t]+mj[t] for t in range(3))]
                out[k]+=a[i]*b[j]
        return out
    def inverse(self,a):
        a0=sp.sympify(a[0]); b=self.zero(); b[0]=1/a0
        h=-a/a0; h[0]=0
        term=b.copy()
        for _ in range(self.N):
            term=self.mul(term,h); b+=term
        return b

N=int(sys.argv[1]) if len(sys.argv)>1 else 4
assert N in (4,5,6)
R=ExactRing(N); S=Cart(N,p=None,ring=R); S.dt=object
X=np.array([sp.Integer(0)]*S.nunk,dtype=object)
for i,(name,lev,comp,m) in enumerate(S.cols):
    if name=='p' and R.mons[m]==(1,0,0):X[i]=1
    if name=='B':
        if comp==2 and R.mons[m]==(0,0,0):X[i]=1
        if comp in (1,2) and R.mons[m]==(1,0,0):X[i]=-1
    if name=='c' and m==0:X[i]=1
par=lambda m:(m[1]+m[2])%2
keepcol=np.array([(par(R.mons[v[3]])==0) if v[0]=='p' else
                 (par(R.mons[v[3]])==(1 if v[2]==0 else 0)) if v[0]=='B' else True for v in S.cols])
keeprow=np.array([(par(R.mons[v[3]])==(1 if v[2]==0 else 0)) if v[0]=='E1' else
                 par(R.mons[v[3]])==1 for v in S.rows])
assert not any(S.residual(X)[S.rowlev<=2])

def Ggrad(X):
    f=S.fields(X); G=S.adv(f['B'],f['F'])
    return [sp.simplify(R.d(G,k)[0]) for k in range(3)]

for levs in ((3,),tuple(range(4,N+1))):
    lev=max(levs)
    rows=np.flatnonzero(keeprow & np.isin(S.rowlev,levs)); cols=np.flatnonzero(keepcol & np.isin(S.collev,levs))
    base=S.residual(X)
    columns=[]
    for col in cols:
        Y=X.copy();Y[col]+=1
        columns.append(list((S.residual(Y)-base)[rows]))
    M=sp.Matrix.hstack(*(sp.Matrix(v) for v in columns))
    sol,params=M.gauss_jordan_solve(-sp.Matrix(list(base[rows])))
    particular=sol.subs({q:0 for q in params})
    Y=X.copy();Y[cols]=list(particular)
    if lev==3 and Ggrad(Y)==[0,0,0]:
        for q in params:
            Z=X.copy();Z[cols]=list(sol.subs({v:int(v==q) for v in params}))
            if Ggrad(Z)!=[0,0,0]:Y=Z;break
        else:raise AssertionError('All Z3 extensions have dG=0')
    X=Y
    assert not any(S.residual(X)[S.rowlev<=lev])
    print('exact Z%d: matrix %s, free %d, grad G=%s'%(lev,M.shape,len(params),Ggrad(X)),flush=True)

f=S.fields(X)
su=sp.Matrix([[R.d(f['u'][i],j)[0] for j in range(3)] for i in range(3)])
su=(su+su.T)/2
print('strain=',su,'grad F=',[R.d(f['F'],k)[0] for k in range(3)],flush=True)
terms=[]
for i,v in enumerate(X):
    if v:
        name,lev,comp,m=S.cols[i]
        terms.append(dict(name=name,level=int(lev),component=int(comp),
                          monomial=list(R.mons[m]) if name in ('p','B') else int(m),value=str(v)))
out=Path(__file__).parent/'runs'/('pressure_beta0_Z%d.json'%N)
out.write_text(json.dumps(dict(stage=N,beta=0,t=-1,gradient_G=list(map(str,Ggrad(X))),terms=terms),indent=2)+'\n')
print('PASS all full rows through stage%d, exactly over Q; saved'%N,out)
