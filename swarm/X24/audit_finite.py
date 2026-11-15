"""Independent complete high-column finite-difference and determinant audit.
Run only through swarm/sw run X24. No files outside X24 are written.
"""
import hashlib,json,sys,time
from fractions import Fraction
import numpy as np
sys.path.insert(0,'swarm/M19')
from cart import Cart,Ring
sys.path.insert(0,'swarm/X18')
from linearize import jacobian
sys.path.insert(0,'swarm/X24')
from rational_lowjet import make

class IntegerRing(Ring):
    """Exact integer convolution, independently replacing float bincount."""
    def mul(self,a,b):
        v=np.zeros(self.n,dtype=np.int64)
        np.add.at(v,self.K,(a[self.I]*b[self.J])%self.p)
        return v%self.p

def bottom_schur_det(M,p):
    """Column-pivot Schur elimination from bottom right; no imported rank code."""
    M=np.array(M,dtype=np.int64,copy=True)%p
    det=1
    for n in range(M.shape[0],0,-1):
        nonzero=np.flatnonzero(M[n-1,:n])
        assert len(nonzero),'singular audited minor'
        j=int(nonzero[-1])
        if j!=n-1:
            M[:n,[j,n-1]]=M[:n,[n-1,j]]
            det=-det
        pivot=int(M[n-1,n-1]);det=det*pivot%p
        if n>1:
            col=M[:n-1,n-1]*pow(pivot,-1,p)%p
            M[:n-1,:n-1]=(M[:n-1,:n-1]-col[:,None]*M[n-1,:n-1][None,:])%p
    return int(det%p)

p=32003;t0=time.time()
low=json.load(open('swarm/X24/runs/rational_generic_Z5.json'))
cert=json.load(open('swarm/X24/runs/finite_type_certificates.json'))['certificates'][0]
assert cert['prime']==p
# Re-evaluate every low row over Q from the saved coefficients.
SQ=make(5);XQ=np.array([Fraction(v) for v in low['values']],dtype=object)
assert len(XQ)==SQ.nunk
assert not any(SQ.residual(XQ))
print('Saved Z5 re-evaluated exactly over Q: all rows zero',flush=True)
fq=SQ.fields(XQ);Gq=SQ.adv(fq['B'],fq['F'])
gfq=np.array([v[0] for v in SQ.grad(fq['F'])],dtype=object)
ggq=np.array([v[0] for v in SQ.grad(Gq)],dtype=object)
Wq=gfq[0]*ggq[1]-gfq[1]*ggq[0]
Uq=np.array([[SQ.R.d(fq['u'][i],j)[0] for j in range(3)] for i in range(3)],dtype=object)
uq=np.array([v[0] for v in fq['u']],dtype=object)
gpq=np.array([v[0] for v in fq['gp']],dtype=object)
Hq=(Uq+Uq.T-(fq['dC'][0]-fq['D'][0])/fq['C'][0]*(np.outer(uq,gpq)+np.outer(gpq,uq)))/2
assert Gq[0]==2 and Wq==Fraction(-808,9)
assert Hq.tolist()==[[4,-1,0],[-1,-4,0],[0,0,0]]
S=Cart(10,p,ring=IntegerRing(10,p));X=np.zeros(S.nunk,dtype=np.int64)
for j,v in enumerate(low['values']):
    q=Fraction(v);assert q.denominator%p
    X[j]=(q.numerator%p)*pow(q.denominator,-1,p)%p
    name,lev,comp,m=S.cols[j]
    display=[name,lev,comp,list(S.R.mons[m]) if name in ('p','B') else m]
    assert display==low['columns'][j]
rows=np.flatnonzero(S.rowlev>=6);cols=np.flatnonzero(S.collev>=6)
r0=S.residual(X)
assert not r0[S.rowlev<=5].any()
M=np.zeros((len(rows),len(cols)),dtype=np.int64)
for k,col in enumerate(cols):
    Y=X.copy();Y[col]=(Y[col]+1)%p
    M[:,k]=(S.residual(Y)[rows]-r0[rows])%p
    if (k+1)%100==0 or k+1==len(cols):
        print('Independent finite-difference columns',k+1,'/',len(cols),'seconds',round(time.time()-t0,2),flush=True)
J=jacobian(S,X)[np.ix_(rows,cols)]
assert np.array_equal(M,J),'full-column Jacobian mismatch'
assert hashlib.sha256(M.tobytes()).hexdigest()==cert['matrix_sha256']
ri=np.array(cert['selected_block_rows'],dtype=int);ci=np.array(cert['selected_block_columns'],dtype=int)
assert np.array_equal(rows[ri],cert['selected_global_rows'])
assert np.array_equal(cols[ci],cert['selected_global_columns'])
lev6=np.flatnonzero(S.collev[cols]==6)
assert len(lev6)==93 and set(lev6)<=set(ci)
assert len(ri)==len(ci)==769
minor=M[np.ix_(ri,ci)]
det=bottom_schur_det(minor,p)
assert det==cert['minor_determinant_mod_p']==28933
result=dict(prime=p,shape=list(M.shape),all_columns_checked=len(cols),
            exact_integer_convolution=True,exact_Q_low_rows_zero=True,
            full_matrix_equal_to_imported_jacobian=True,
            certificate_matrix_hash_matches=True,
            selected_minor_dimension=769,selected_minor_contains_all_93_level6_columns=True,
            independent_bottom_schur_determinant=det,
            integer_safety_bound=int(S.R.n*(p-1)**2),
            seconds=round(time.time()-t0,3))
with open('swarm/X24/runs/finite_type_audit.json','w') as out:json.dump(result,out,indent=2)
print(json.dumps(result),flush=True)
print('PASS complete independent affine-column and selected-minor audit',flush=True)

# Explicit Schur-complement handoff using the 800 rows retained by core_export.
retained=np.array([not(S.rows[i][0]=='E1' and S.rows[i][2]==2 and S.R.mons[S.rows[i][3]][2]>0) for i in rows])
rr=rows[retained];Tmat=M[retained]
assert Tmat.shape==(800,795)
V=Tmat.copy();ori=np.arange(len(rr));oci=np.arange(len(cols))
nr,nc=V.shape;selected_r=[];selected_c=[]
while nr and nc:
    candidates=np.flatnonzero(np.any(V[:nr,:nc]!=0,axis=1))
    if not len(candidates):break
    ir=int(candidates[-1]);ic=int(np.flatnonzero(V[ir,:nc])[-1])
    if ir!=nr-1:V[[ir,nr-1],:nc]=V[[nr-1,ir],:nc];ori[[ir,nr-1]]=ori[[nr-1,ir]]
    if ic!=nc-1:V[:nr,[ic,nc-1]]=V[:nr,[nc-1,ic]];oci[[ic,nc-1]]=oci[[nc-1,ic]]
    selected_r.append(int(ori[nr-1]));selected_c.append(int(oci[nc-1]))
    pv=int(V[nr-1,nc-1])
    if nr>1 and nc>1:
        mult=V[:nr-1,nc-1]*pow(pv,-1,p)%p
        V[:nr-1,:nc-1]=(V[:nr-1,:nc-1]-mult[:,None]*V[nr-1,:nc-1][None,:])%p
    nr-=1;nc-=1
assert len(selected_r)==len(selected_c)==769
assert set(lev6)<=set(selected_c)
rdet=bottom_schur_det(Tmat[np.ix_(selected_r,selected_c)],p)
assert rdet
retcert=dict(prime=p,source_rational_jet='rational_generic_Z5.json',matrix_shape=[800,795],
            retained_rule='row level >=6; omit E1 component2 if monomial z exponent >0',
            rank_lower_bound=769,selected_retained_rows=selected_r,selected_block_columns=selected_c,
            selected_global_rows=rr[selected_r].tolist(),selected_global_columns=cols[selected_c].tolist(),
            minor_determinant_mod_p=rdet,all_93_level6_columns_selected=True,
            matrix_sha256=hashlib.sha256(Tmat.tobytes()).hexdigest(),
            independent_complete_affine_column_check=True,
            determinant_method='bottom-right column-pivot Schur elimination',
            remaining_consistency_rows=31)
with open('swarm/X24/runs/core_retained_minor.json','w') as out:json.dump(retcert,out,indent=2)
print('RETAINED CORE: exact rank769 minor; determinant',rdet,'remaining consistency rows31',flush=True)
