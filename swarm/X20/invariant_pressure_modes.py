"""Small exact-Q invariant-mode prolongation, X20 pressure exception.

Run only with: swarm/sw run X20 swarm/X20/invariant_pressure_modes.py
No numerical ranks. Each row differentiates one of the two written scalar
PDEs and evaluates at R=2,z=-3/2. The low projection is checked by row span.
"""
import json
import math
import sys
from pathlib import Path
import sympy as s

R,z=s.symbols('R z')
ops=[{
 (2,0):2*R*z*z, (0,2):-2*R*z*z,
 (1,1):-z*(4*z*z-R*R), (1,0):2*z*z-R*R,
},{
 (2,0):-2*z*z*R*(4*z*z+R*R),
 (1,1):-z*R*R*(4*z*z+R*R),
 (0,1):-8*z**3*R,
 (1,0):R**4-14*z*z*R*R+8*z**4,
}]
point={R:s.Integer(2),z:-s.Rational(3,2)}
def inds(n,lo=0):
 return [(i,d-i) for d in range(lo,n+1) for i in range(d+1)]
def matrix(n):
 cols=inds(n,1); ix={a:j for j,a in enumerate(cols)}; rows=[]; names=[]
 for opid,op in enumerate(ops):
  for a in inds(n-2):
   row=[s.S.Zero]*len(cols)
   for b,c in op.items():
    for i in range(a[0]+1):
     for j in range(a[1]+1):
      d=(b[0]+i,b[1]+j)
      fac=math.comb(a[0],i)*math.comb(a[1],j)
      row[ix[d]]+=fac*s.diff(c,R,a[0]-i,z,a[1]-j).subs(point)
   rows.append(row);names.append([opid,*a])
 return s.Matrix(rows),cols,names

if '--symbolic' in sys.argv:
 from sympy.polys.matrices import DomainMatrix
 f=s.Function('f')(R,z); t=s.sqrt(4*z*z-2*R*R)
 zr=-R*s.diff(f,z)-(4*z*z-R*R)*s.diff(f,R)/(2*z)
 zz=-2*f-R*s.diff(f,R)
 qr=-4*z*f/(R*t)-(4*z*z+R*R)*s.diff(f,R)/(2*z*t)
 qz=4*f/t+(4*z*z+R*R)*s.diff(f,R)/(R*t)
 expressions=[sum(c*s.diff(f,R,b[0],z,b[1]) for b,c in op.items()) for op in ops]
 assert s.simplify(2*z*z*(s.diff(zr,z)-s.diff(zz,R))-expressions[0])==0
 assert s.simplify(2*z*z*R*R*t*(s.diff(qr,z)-s.diff(qz,R))-expressions[1])==0
 h=s.symbols('h')
 point={R:s.Integer(1),z:h}
 A,cols,names=matrix(5)
 dm=DomainMatrix.from_Matrix(A).to_field()
 rr,pivots=dm.rref();rr=rr.to_Matrix()
 assert len(pivots)==19
 assert rr[0,:]==s.eye(20)[0,:]
 assert rr[1,:]==s.eye(20)[1,:]
 tail=[s.factor(rr[i,19]) for i in range(19)]
 det=s.factor(DomainMatrix.from_Matrix(A[:19,:19]).det().as_expr())
 rec={'rank_over_Q_h':len(pivots),'pivots':list(pivots),
      'columns':cols,'rref_tail':[str(v) for v in tail],
      'selected_minor':str(det),'gradient_rows_are_coordinate_rows':True}
 print(json.dumps(rec,indent=2),flush=True)
 Path('swarm/X20/runs/invariant_pressure_modes_symbolic.json').write_text(json.dumps(rec,indent=2)+'\n')
 raise SystemExit

records=[]
for n in range(3,9):
 A,cols,names=matrix(n)
 rank=A.rank(); select=s.zeros(2,len(cols))
 select[0,cols.index((1,0))]=1;select[1,cols.index((0,1))]=1
 augmented=A.col_join(select).rank()
 rec={'n':n,'rows':A.rows,'cols':A.cols,'rank':rank,'rank_with_gradient':augmented}
 records.append(rec);print(rec,flush=True)
 if rank==augmented:
  # Independent rows give a square nonsingular minor of the row-space map.
  _,rowids=A.T.rref();B=A[list(rowids),:]
  _,colids=B.rref();minor=B[:,list(colids)]
  rec['rowids']=list(rowids);rec['colids']=list(colids)
  rec['minor_determinant']=str(minor.det())
  cert=[]
  for e in (select[0,:],select[1,:]):
   weights=(minor.T).inv()*s.Matrix([e[j] for j in colids])
   assert (weights.T*B)==e
   cert.append([str(v) for v in weights])
  rec['gradient_certificates']=cert
  rec['row_labels']=[names[i] for i in rowids]
  break
out=Path('swarm/X20/runs/invariant_pressure_modes.json')
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(records,indent=2)+'\n')
