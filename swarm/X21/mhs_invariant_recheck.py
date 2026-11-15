"""Independent X21 invariant pressure-mode prolongation, no lane imports.
Construct differential operators from the compatibility of the eliminated
strain equations, then evaluate them on Taylor monomials. Exact Q(h).
"""
import json
import time
from pathlib import Path
import sympy as s
from sympy.polys.matrices import DomainMatrix
start=time.time()
R,z,h=s.symbols('R z h')
f=s.Function('f')(R,z)
t=s.sqrt(4*z*z-2*R*R)
ZR=-R*s.diff(f,z)-(4*z*z-R*R)*s.diff(f,R)/(2*z)
ZZ=-2*f-R*s.diff(f,R)
QR=-4*z*f/(R*t)-(4*z*z+R*R)*s.diff(f,R)/(2*z*t)
QZ=4*f/t+(4*z*z+R*R)*s.diff(f,R)/(R*t)
raw=[2*z*z*(s.diff(ZR,z)-s.diff(ZZ,R)),
     2*z*z*R*R*t*(s.diff(QR,z)-s.diff(QZ,R))]
ops=[]
for expr in raw:
    coeff={}
    for i in range(3):
        for j in range(3-i):
            d=s.diff(f,R,i,z,j)
            c=s.simplify(s.expand(expr).coeff(d))
            if c: coeff[i,j]=s.factor(c)
    assert s.simplify(expr-sum(c*s.diff(f,R,i,z,j) for (i,j),c in coeff.items()))==0
    assert (0,0) not in coeff
    ops.append(coeff)
# Evaluate derivatives on factorial-normalized Taylor monomials. This
# assembles the prolongation without using the lane's Leibniz-row routine.
cols=[(i,d-i) for d in range(1,6) for i in range(d+1)]
rows=[(i,d-i) for d in range(4) for i in range(d+1)]
A=s.zeros(20,20)
for j,(i,k) in enumerate(cols):
    mon=(R-1)**i*(z-h)**k/(s.factorial(i)*s.factorial(k))
    for ell,op in enumerate(ops):
        val=s.expand(sum(c*s.diff(mon,R,a,z,b) for (a,b),c in op.items()))
        for n,(a,b) in enumerate(rows):
            A[10*ell+n,j]=s.expand(s.diff(val,R,a,z,b).subs({R:1,z:h}))
D=DomainMatrix.from_Matrix(A).to_field()
rr,pivots=D.rref()
rr=rr.to_Matrix()
assert len(pivots)==19
assert rr[0,:]==s.eye(20)[0,:]
assert rr[1,:]==s.eye(20)[1,:]
minor=s.factor(DomainMatrix.from_Matrix(A[:19,:19]).det().as_expr())
expected=14495514624*h**33*(2*h*h-1)**3*(4*h*h+1)**3*(144*h**4-128*h*h+31)
assert s.expand(minor-expected)==0
record={
 'assembly':'compatibility equations, action on factorial Taylor monomials; no lane imports',
 'operators':[{str(k):str(v) for k,v in op.items()} for op in ops],
 'shape':list(A.shape),'rank_Q_h':len(pivots),'pivot_columns':list(pivots),
 'gradient_rows_are_coordinates':True,'minor':str(minor),
 'rref_last_column':[str(s.factor(rr[i,19])) for i in range(19)],
 'minor_matches_written_factorization':True,
 'positive_final_factor_discriminant':int(s.discriminant(144*s.Symbol('q')**2-128*s.Symbol('q')+31,s.Symbol('q'))),
 'seconds':time.time()-start}
Path('swarm/X21/runs/mhs_invariant_recheck.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2),flush=True)
