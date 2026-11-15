import json,time,argparse
from pathlib import Path
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx
import sympy as s
T=time.time();d=json.loads(Path('swarm/X19/runs/pencil_L11.json').read_text()); B=[fmpq_mat([[fmpq(x) for x in row] for row in block[:23]]) for block in d['blocks']]
ctx=fmpq_mpoly_ctx.get(['a','b','c']);a,b,c=ctx.gens(); gs=[a,b,c]
P=[[sum((B[k][i,j]*gs[k] for k in range(3)),ctx.constant(0)) for j in range(20)] for i in range(23)]
q=P[10][10]*P[11][11]-P[10][11]*P[11][10]
print('TAILDET',q,flush=True)
assert all(not P[i][j] for j in [10,11] for i in range(23) if i not in [10,11])
rows=[i for i in range(23) if i not in [10,11]];cols=[j for j in range(20) if j not in [10,11]]
M=[[P[i][j] for j in cols] for i in rows]
def det(A):
 A=[row[:] for row in A];n=len(A);last=ctx.constant(1);sgn=1
 for k in range(n-1):
  if not A[k][k]:
   p=next((i for i in range(k+1,n) if A[i][k]),None)
   if p is None:return ctx.constant(0)
   A[p],A[k]=A[k],A[p];sgn=-sgn
  pivot=A[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):A[i][j]=(A[i][j]*pivot-A[i][k]*A[k][j])//last
   A[i][k]=ctx.constant(0)
  last=pivot
  print('STEP',k,'secs',time.time()-T,flush=True)
 return sgn*A[-1][-1]
rec={'taildet':str(q),'minors':[]}
rowsets=[list(range(18))]
for k in range(12):
 rr=list(range(18));rr[(k*7)%18]=18+(k%3);rowsets.append(rr)
for k in range(9):
 rr=list(range(18));ii=k;jj=(7*k+5)%18
 if jj==ii:jj=(jj+1)%18
 rr[ii]=18+(k%3);rr[jj]=18+((k+1)%3);rowsets.append(rr)
for k in range(3):
 rr=list(range(18))
 for j in range(3):rr[(k+5*j)%18]=18+j
 rowsets.append(rr)
for replace,rr in enumerate(rowsets):
 p=det([M[i] for i in rr]);print('DET',replace,len(str(p)),'secs',time.time()-T,flush=True)
 rec['minors'].append({'rows':[rows[i] for i in rr],'poly':str(p)})
 Path('swarm/X19/runs/pencil_minors.json').write_text(json.dumps(rec,indent=2)+'\n')
 try:
  factors=p.factor();print('FACTOR_DEGREES',[(f.total_degree(),e) for f,e in factors[1]],flush=True)
 except Exception as e:print('factor error',str(e),flush=True)
print('seconds',time.time()-T,flush=True)
