"""Mixed-precision chord refinement of the full exact-rational vacuum jet equations.
Evaluates raw equations with mpmath at 90 digits, using a float64 pseudoinverse only for correction directions.
Float residuals never count as the final verification. Fixed level-1 slice, exact dot=1 adjustment.
"""
import sys,time,json
from fractions import Fraction
from math import factorial,comb
sys.path.insert(0,'swarm/M16')
import numpy as np
import mpmath as mp
from scipy.linalg import svd
from reduced import SparseStage,LowMetrics
from vj import Stage
from cont import scales
mp.mp.dps=90
f,L,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]
S=Stage(L); R=S.R; rows={r:i for i,r in enumerate(S.rows)}
terms={}; linear=[]
def term(row,c,u,v):
    if v:
        key=(row,c,u);terms[key]=terms.get(key,Fraction(0))+v
for comp in range(3):
    for uc in S.u_cols[comp]:
        m=R.mons[S.cols[uc][3]]
        if m[comp]:
            n=list(m);n[comp]-=1
            row=rows.get(('div',sum(m)+1,0,R.idx[tuple(n)]))
            if row is not None:linear.append((row,uc,m[comp]))
free=R.harmonic_basis()[2]
for cc in S.chi_cols:
    a,b,c=free[S.cols[cc][2]]
    assert c in (0,1)
    polys=[]
    for i in range(a//2+1):
        for j in range(b//2+1):
            k=i+j
            h=Fraction((-1)**k*comb(k,i)*factorial(a)*factorial(b)*factorial(c),
                       factorial(a-2*i)*factorial(b-2*j)*factorial(c+2*k))
            polys.append(((a-2*i,b-2*j,c+2*k),h))
    for m,h in polys:
        for comp in range(3):
            if not m[comp]:continue
            bm=list(m);bm[comp]-=1;bv=h*m[comp]
            for uc in S.u_cols[comp]:
                um=R.mons[S.cols[uc][3]];dm=tuple(bm[j]+um[j] for j in range(3));lev=sum(dm)+1
                if lev<=L:term(rows[('dot',lev,0,R.idx[dm])],cc,uc,bv)
            for adv in range(3):
                if bm[adv]:
                    hm=bm.copy();hm[adv]-=1
                    for uc in S.u_cols[adv]:
                        um=R.mons[S.cols[uc][3]];dm=tuple(hm[j]+um[j] for j in range(3));lev=sum(dm)+2
                        if lev<=L:term(rows[('br',lev,comp,R.idx[dm])],cc,uc,bv*bm[adv])
            for target in range(3):
                for uc in S.u_cols[target]:
                    um=list(R.mons[S.cols[uc][3]])
                    if not um[comp]:continue
                    uv=um[comp];um[comp]-=1
                    dm=tuple(bm[j]+um[j] for j in range(3));lev=sum(dm)+2
                    if lev<=L:term(rows[('br',lev,target,R.idx[dm])],cc,uc,-bv*uv)
items=[(r,c,u,mp.mpf(v.numerator)/v.denominator) for (r,c,u),v in terms.items() if v]

def evaluate(X):
    F=[mp.mpf(0) for _ in S.rows];F[0]=-mp.mpf(1)
    for r,c,u,v in items:F[r]+=v*X[c]*X[u]
    for r,c,v in linear:F[r]+=v*X[c]
    return F
if f.endswith('.json'):
    with open(f) as source:initial=json.load(source)['coefficients']
else:initial=np.load(f)
X=[mp.mpf(str(v)) for v in initial]
# Make the level-1 constraint exact without moving chi_1.
bcols=[]
for k in range(3):
    mon=tuple(int(i==k) for i in range(3))
    bcols.append(next(i for i in S.chi_cols if free[S.cols[i][2]]==mon))
ucols=[next(i for i in S.u_cols[k] if S.cols[i][1]==1) for k in range(3)]
k=max(range(3),key=lambda k:abs(X[bcols[k]]))
X[ucols[k]]=(1-sum(X[bcols[j]]*X[ucols[j]] for j in range(3) if j!=k))/X[bcols[k]]
Q=SparseStage(L);cs,rs=Q.cs,Q.rs;active=S.collev>1
J=Q.jacobian(np.array([float(v) for v in X])/cs)[:,active]
U,s,Vt=svd(J,full_matrices=False,check_finite=False)
rk=int(np.count_nonzero(s>1e-13*s[0]));Ji=(Vt[:rk].T/s[:rk])@U[:,:rk].T
print('START',tag,'L',L,'dps',mp.mp.dps,'terms',len(items),'rank',rk,'gap',s[rk-1]/s[0],s[rk]/s[0] if rk<len(s) else 0,flush=True)
t0=time.time();history=[]
for it in range(60):
    F=evaluate(X);err=max(abs(v) for v in F);history.append(mp.nstr(err,12))
    print('it',it,'max raw',mp.nstr(err,12),'sec',round(time.time()-t0,2),flush=True)
    if err<mp.mpf('1e-72'):break
    d=-Ji@(np.array([float(v) for v in F])*rs)
    for j,col in enumerate(np.flatnonzero(active)):X[col]+=mp.mpf(float(cs[col]*d[j]))
    if it>5 and err>mp.mpf(history[-2])*.99:break
F=evaluate(X);err=max(abs(v) for v in F)
with open(f'swarm/X3/runs/{tag}_decimal.json','w') as out:
    json.dump(dict(stage=L,dps=mp.mp.dps,source=f,coefficients=[mp.nstr(v,88) for v in X],
                   max_raw_residual=mp.nstr(err,12),history=history,rank=rk),out,indent=2)
np.save(f'swarm/X3/runs/{tag}_L{L}.npy',np.array([float(v) for v in X]))
M=LowMetrics(Q)
print('FINAL max raw',mp.nstr(err,12),'metrics',M.values(np.array([float(v) for v in X])/cs),flush=True)
