"""Validated contraction certificate for a real nonsymmetric stage-9 vacuum jet.
Interval exact-rational residual/Jacobian; conservative IEEE-754 matrix-product bounds.
All equations follow from the retained square subsystem by the divergence syzygy.
"""
import sys,runpy,json,time,itertools
from fractions import Fraction
from math import factorial,comb
import numpy as np
from scipy.linalg import qr,inv
import mpmath as mp
# Reuse exact assembly; its short polish writes only X3 artifacts.
sys.argv=['mp_polish.py','swarm/X3/runs/cal9mp_decimal.json','9','certcenter']
ns=runpy.run_path('swarm/X3/mp_polish.py')
S,R,Q=ns['S'],ns['R'],ns['Q'];terms,linear=ns['terms'],ns['linear']
mp.mp.dps=110;mp.iv.dps=110
iv=mp.iv; t0=time.time()
with open('swarm/X3/runs/certcenter_decimal.json') as f:data=json.load(f)
xs=data['coefficients']; x=[iv.mpf(s) for s in xs]
keep=[i for i,r in enumerate(S.rows) if not(r[0]=='br' and r[2]==2 and R.mons[r[3]][2]>0)]
rm={j:i for i,j in enumerate(keep)};n=len(keep)
X=np.array([float(s) for s in xs]); Jfull=Q.jacobian(X/Q.cs)/Q.rs[:,None]/Q.cs[None,:]
_,_,piv=qr(Jfull[keep],pivoting=True,mode='economic',check_finite=False)
cols=piv[:n];cm={int(j):i for i,j in enumerate(cols)}
Fi=[iv.mpf(0) for _ in S.rows];Fi[0]=iv.mpf(-1);Ji={};hrows=[Fraction(0) for _ in keep]
def add(k,v):Ji[k]=Ji.get(k,iv.mpf(0))+v
for (r,c,u),q in terms.items():
    if not q:continue
    v=iv.mpf(q.numerator)/q.denominator
    Fi[r]+=v*x[c]*x[u]
    if r in rm:
        rr=rm[r]
        if c in cm:add((rr,cm[c]),v*x[u])
        if u in cm:add((rr,cm[u]),v*x[c])
        if c in cm and u in cm:hrows[rr]+=2*abs(q)
for r,c,v in linear:
    Fi[r]+=v*x[c]
    if r in rm and c in cm:add((rm[r],cm[c]),iv.mpf(v))
def endpoints(v):return mp.mpf(v._mpi_[0]),mp.mpf(v._mpi_[1])
def upper(v):
    a,b=endpoints(v);return max(abs(a),abs(b))
def flup(v):return np.nextafter(float(v),np.inf)
A=np.zeros((n,n));E=np.zeros((n,n))
for k,v in Ji.items():
    a,b=endpoints(v);m=float((a+b)/2);A[k]=m
    E[k]=flup(max(abs(mp.mpf(m)-a),abs(mp.mpf(m)-b)))
C=inv(A,check_finite=False)
eps=2.**-53; gamma=n*eps/(1-n*eps)
absprod=np.abs(C)@np.abs(A); prod=C@A
errprod=gamma/(1-gamma)*absprod
errsubtract=eps*(np.eye(n)+np.abs(prod))
errA=(np.abs(C)@E)/(1-gamma)
Z=float(np.max(np.sum(np.abs(np.eye(n)-prod)+errprod+errsubtract+errA,axis=1)))*1.00000001
Cnorm=float(np.max(np.sum(np.abs(C),axis=1)))*1.00000001
Hnorm=flup(max(hrows));Fmax=max(upper(v) for v in Fi)
# All coarse values inflated before entering the interval inequalities.
rad=mp.mpf('1e-40');Y=mp.mpf(Cnorm)*Fmax*mp.mpf('1.00000001')
Lip=mp.mpf(Cnorm)*mp.mpf(Hnorm)*mp.mpf('1.00000001')
contract=mp.mpf(Z)+Lip*rad
mapping=Y+contract*rad
print('CERT rows',n,'Cnorm',Cnorm,'Hnorm',Hnorm,'Fmax',mp.nstr(Fmax,12),'Z0',Z,
      'Y',mp.nstr(Y,12),'radius',rad,'contract',mp.nstr(contract,12),'mapping/radius',mp.nstr(mapping/rad,12),flush=True)
assert contract<mp.mpf('.5') and mapping<rad
# Interval exclusion of degeneracies and Killing fields on the certified coefficient box.
xb=[iv.mpf(s) for s in xs]
for c in cols:xb[int(c)]+=iv.mpf([-rad,rad])
phi={}; free=R.harmonic_basis()[2]
for cc in S.chi_cols:
    a,b,c=free[S.cols[cc][2]]
    for i in range(a//2+1):
        for j in range(b//2+1):
            k=i+j
            v=iv.mpf((-1)**k*comb(k,i)*factorial(a)*factorial(b)*factorial(c))/(factorial(a-2*i)*factorial(b-2*j)*factorial(c+2*k))
            m=(a-2*i,b-2*j,c+2*k);phi[m]=phi.get(m,iv.mpf(0))+v*xb[cc]
def deriv(inds):
    m=tuple(inds.count(i) for i in range(3))
    return phi.get(m,iv.mpf(0))*int(np.prod([factorial(v) for v in m]))
b=[deriv([i]) for i in range(3)];H=[[deriv([i,j]) for j in range(3)] for i in range(3)]
T=[[[deriv([i,j,k]) for k in range(3)] for j in range(3)] for i in range(3)]
gF=[2*sum(H[i][j]*b[j] for j in range(3)) for i in range(3)]
G=sum(b[i]*gF[i] for i in range(3))
gG=[4*sum(H[i][j]*H[j][k]*b[k] for j in range(3) for k in range(3))+2*sum(T[i][j][k]*b[j]*b[k] for j in range(3) for k in range(3)) for i in range(3)]
e=[gF[(i+1)%3]*gG[(i+2)%3]-gF[(i+2)%3]*gG[(i+1)%3] for i in range(3)]
def away(v):
    a,b=endpoints(v);return a>0 or b<0
assert away(G) and any(away(v) for v in e)
Ug=[[iv.mpf(0) for _ in range(3)] for _ in range(3)]
for col,c in enumerate(S.cols):
    if c[0]=='u' and c[1]==2:
        j=R.mons[c[3]].index(1);Ug[c[2]][j]=xb[col]
strain=[(Ug[i][j]+Ug[j][i])/2 for i in range(3) for j in range(3)]
strain_index=max(range(9),key=lambda i:abs(sum(endpoints(strain[i]))))
assert away(strain[strain_index])
# Six columns of K.chi, with K = translations / infinitesimal rotations.
mons=[m for m in R.mons if 1<=sum(m)<=4];mi={m:i for i,m in enumerate(mons)}
K=[[iv.mpf(0) for _ in range(6)] for _ in mons]
for m,v in phi.items():
    for j in range(3):
        if not m[j]:continue
        mm=list(m);mm[j]-=1;vv=m[j]*v;mm=tuple(mm)
        if mm in mi:K[mi[mm]][j]+=vv
        for a in range(3):
            # (e_a cross x)_j = epsilon(j,a,l) x_l
            for l in range(3):
                if len({j,a,l})<3:continue
                sign=1 if (j,a,l) in [(0,1,2),(1,2,0),(2,0,1)] else -1
                nn=list(mm);nn[l]+=1;nn=tuple(nn)
                if nn in mi:K[mi[nn]][3+a]+=sign*vv
Km=np.array([[float(sum(endpoints(v))/2) for v in row] for row in K])
_,_,kp=qr(Km.T,pivoting=True,mode='economic');km=kp[:6]
det=iv.mpf(0)
for p in itertools.permutations(range(6)):
    sgn=(-1)**sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))
    v=iv.mpf(sgn)
    for i,j in enumerate(p):v*=K[int(km[i])][j]
    det+=v
assert away(det)
def interval_strings(v):
    a,b=endpoints(v);scale=mp.mpf(10)**60
    return [mp.nstr(mp.floor(a*scale)/scale,90),mp.nstr(mp.ceil(b*scale)/scale,90)]
record=dict(stage=9,rows=n,columns=[int(v) for v in cols],center='certcenter_decimal.json',radius=str(rad),
            Cnorm_upper=Cnorm,Hnorm_upper=Hnorm,Fmax_upper=mp.nstr(Fmax,30),Z0_upper=Z,
            Y_upper=mp.nstr(Y,30),contraction_upper=mp.nstr(contract,30),
            G0_interval=interval_strings(G),eFG_component_intervals=[interval_strings(v) for v in e],
            strain_component=[strain_index//3,strain_index%3],strain_interval=interval_strings(strain[strain_index]),
            killing_minor_rows=[mons[int(i)] for i in km],killing_minor_det_interval=interval_strings(det),
            arithmetic='mpmath interval110 digits plus conservative IEEE754 gamma_n BLAS error bounds',seconds=time.time()-t0)
with open('swarm/X3/runs/certificate9.json','w') as f:json.dump(record,f,indent=2)
print('G0',record['G0_interval'],'eFG',record['eFG_component_intervals'],'Killing det',record['killing_minor_det_interval'],'seconds',record['seconds'],flush=True)
print('CERTIFICATE PASSED: a real stage9 solution in the stated box; nondegenerate and no Euclidean Killing symmetry of its retained magnetic jet.',flush=True)
