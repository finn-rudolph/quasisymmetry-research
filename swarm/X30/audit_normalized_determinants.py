"""Exact low-profile pivot determinants from unsolved normalized equations."""
import gzip,pickle,json,time,sys,itertools
from pathlib import Path
import sympy as s
nmax=int(sys.argv[1]) if len(sys.argv)>1 else 3
mode=int(sys.argv[2]) if len(sys.argv)>2 else 2
raw=pickle.load(gzip.open('swarm/X30/runs/audit_normalized_mode%d_e2_n%d.pkl.gz'%(mode,nmax),'rb'))
start=time.time();matrices={};result={}
unknowns={2:s.symbols('c20 c2c'),3:s.symbols('c31 c33 J K'),4:s.symbols('c40 c42 c44 Q')}
for n,rs in raw['constraints']:
    rows=[s.expand(c/s.I if c.has(s.I) else c) for key,c in sorted(rs.items()) if (key[3],key[2]) in ((0,0),(1,1))]
    A,b=s.linear_eq_to_matrix(rows,unknowns[n])
    determinants=[]
    for ids in itertools.combinations(range(A.rows),A.cols):
        det=s.factor(A[list(ids),:].det(method='domain-ge'))
        determinants.append({'rows':ids,'determinant':str(det)})
        print('physical',n,'rows',ids,'determinant',det,flush=True)
    result[str(n)]={'unknowns':[str(u) for u in unknowns[n]],'matrix':[[str(e) for e in row] for row in A.tolist()],'minors':determinants}
result['seconds']=time.time()-start
Path('swarm/X30/runs/audit_normalized_determinants_n%d.json'%nmax).write_text(json.dumps(result,indent=2)+'\n')
print('COMPLETE seconds',result['seconds'],flush=True)
