"""Interval nonextension of the accepted X3 stage9 coefficient box.
Independent exact-rational assembly copied from X3/mp_polish.py, without its I/O.
The universal symbol rank upper bound is proved in extension_certificate.md.
"""
import sys,json,time
from pathlib import Path
from fractions import Fraction
from math import comb,factorial
import numpy as np
from scipy.linalg import qr,solve
sys.path.insert(0,'swarm/X3')
from reduced import SparseStage
from vj import Stage
from flint import arb,arb_mat,ctx
L=10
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
start=time.time();ctx.dps=120
Q=SparseStage(10);data=json.loads(Path('swarm/X3/runs/certcenter_decimal.json').read_text());xs=data['coefficients'];X=np.r_[np.array(xs,float),np.zeros(S.nunk-len(xs))]
ri=np.flatnonzero(S.rowlev==10);ci=np.flatnonzero(S.collev==10)
F=Q.residual(X/Q.cs)/Q.rs;J=Q.jacobian(X/Q.cs)/Q.rs[:,None]/Q.cs[None,:];A=J[np.ix_(ri,ci)];b=F[ri]
s=np.linalg.svd(A,compute_uv=False);rank=171
_,_,cp=qr(A,pivoting=True,mode='economic');cp=cp[:rank]
_,_,rp=qr(A[:,cp].T,pivoting=True,mode='economic');rp=rp[:rank]
coef=solve(A[np.ix_(rp,cp)],b[rp]);rem=b-A[:,cp]@coef;extra=int(np.argmax(abs(rem)))
assert extra not in rp
rr=np.r_[rp,extra];cc=ci[cp];rows_global=ri[rr];rm={int(v):i for i,v in enumerate(rows_global)};cm={int(v):i for i,v in enumerate(cc)}
print('symbol',A.shape,'singulars',s[170],s[171],'selected Schur residual',rem[extra],flush=True)
print('minor shape172, rank bound171 (proof file)',flush=True)
results=[];Cfixed=None;identity=arb_mat(np.eye(172,dtype=int).tolist())
for radius in ['1e-40','1e-12','1e-9','1e-7','1e-6','1e-5','1e-4','1e-3','1e-2']:
    xx=[arb(s,radius) for s in xs]+[arb(0)]*(S.nunk-len(xs));mat=[[arb(0) for _ in range(172)] for _ in range(172)]
    for (r,c,u),q in terms.items():
        if r not in rm or not q:continue
        i=rm[r];v=arb(q.numerator)/q.denominator
        mat[i][-1]+=v*xx[c]*xx[u]
        if c in cm:mat[i][cm[c]]+=v*xx[u]
        if u in cm:mat[i][cm[u]]+=v*xx[c]
    for r,c,v in linear:
        if r in rm:
            mat[rm[r]][-1]+=v*xx[c]
            if c in cm:mat[rm[r]][cm[c]]+=v
    M=arb_mat(mat);det=M.det();ok=not det.contains(0)
    if radius=='1e-40':
        expected=np.column_stack([A[np.ix_(rr,cp)],b[rr]])
        midpoint=np.array([[float(v.mid()) for v in row] for row in mat])
        assembly_error=float(np.max(np.abs(midpoint-expected)))
        print('independent float assembly discrepancy',assembly_error,flush=True)
        assert assembly_error<1e-8
        Ci=M.inv();Cfixed=arb_mat([[Ci[i,j].mid() for j in range(172)] for i in range(172)])
        dual0norm=sum(abs(Cfixed[171,j]) for j in range(172))
    print('radius',radius,'det',str(det),'excludes_zero',ok,'seconds',time.time()-start,flush=True)
    bound=None
    if ok:
        rhs=arb_mat([[arb(int(i==171))] for i in range(172)])
        dual=M.transpose().solve(rhs)
        norm=sum(abs(dual[i,0]) for i in range(172))
        bound=1/norm
        assert bound>0
        if radius=='1e-7':assert bound>arb('7.565')
        print('uniform raw max-residual lower bound',str(bound),flush=True)
    defect=identity-M*Cfixed
    q=max(sum(abs(defect[i,j]) for j in range(172)).upper() for i in range(172))
    nb=(1-q)/dual0norm if q<1 else None
    if radius=='1e-4':assert nb is not None and nb>arb('5.50')
    print('Neumann q upper',str(q),'uniform residual lower bound',str(nb),flush=True)
    weighted=None
    if q>=1:
        positive=np.array([[float(abs(defect[i,j]).upper()) for j in range(172)] for i in range(172)])
        rho=float(np.max(np.abs(np.linalg.eigvals(positive))))
        if rho<1:
            w=np.linalg.solve(np.eye(172)-positive,np.ones(172));w/=np.min(w)
            if np.all(w>0):
                wa=[arb(float(x)) for x in w]
                qw=max((sum(abs(defect[i,j])*wa[j] for j in range(172))/wa[i]).upper() for i in range(172))
                if qw<1:
                    bw=(1-qw)*min(wa)/sum(abs(Cfixed[171,j])*wa[j] for j in range(172))
                    weighted=dict(q_upper=str(qw),residual_bound=str(bw),weights=w.tolist())
        print('weighted proposal spectral radius',rho,'verified',None if weighted is None else {k:v for k,v in weighted.items() if k!='weights'},flush=True)
    if radius=='1e-3':assert weighted is not None and bw>arb('.33008')
    results.append(dict(radius=radius,determinant=str(det),excludes_zero=ok,
                        raw_max_residual_lower_bound_interval=str(bound) if ok else None,
                        neumann_q_upper=str(q),neumann_proved=bool(q<1),
                        neumann_residual_bound=str(nb) if nb is not None else None,weighted_neumann=weighted))
    if radius=='1e-40':assert ok
rec=dict(source='swarm/X3/runs/certcenter_decimal.json',stage=10,precision_digits=ctx.dps,rank_upper_bound=171,
         selected_rows=rows_global.tolist(),selected_columns=cc.tolist(),results=results,seconds=time.time()-start)
Path('swarm/X12/runs/extension_certificate.json').write_text(json.dumps(rec,indent=2));print('CERTIFICATE PASSED',flush=True)
