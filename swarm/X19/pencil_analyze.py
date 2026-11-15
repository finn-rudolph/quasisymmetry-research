"""Exact rational mixed-pencil structure; only writes X19 outputs."""
import json,time
from pathlib import Path
from flint import fmpq,fmpq_mat
import sympy as s
T=time.time()
d=json.loads(Path('swarm/X19/runs/directional_L11.json').read_text())
B=[fmpq_mat([[fmpq(x) for x in row] for row in block]) for block in d['mixed_blocks']]
stack=fmpq_mat([list(row) for mat in B for row in mat.tolist()])
rr,r=stack.rref(); piv=[next(j for j in range(stack.ncols()) if rr[i,j]) for i in range(r)]
C=[fmpq_mat([[M[i,j] for j in piv] for i in range(M.nrows())]) for M in B]
a,b,c=s.symbols('a b c')
P=s.Matrix([[sum(s.Rational(str(C[k][i,j]))*[a,b,c][k] for k in range(3)) for j in range(r)] for i in range(C[0].nrows())])
rec={'rank':r,'pivot_columns':piv,'rows':P.rows,'nnz':sum(x!=0 for x in P),'row_nnz':[sum(x!=0 for x in P[i,:]) for i in range(P.rows)]}
print(json.dumps(rec),flush=True)
Path('swarm/X19/runs/pencil_L11.json').write_text(json.dumps({'blocks':[[[str(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())] for M in C],**rec},indent=2)+'\n')
for i in range(P.rows):print(i,[(j,str(P[i,j])) for j in range(P.cols) if P[i,j]],flush=True)
print('SECONDS',time.time()-T,flush=True)
