"""Exact finite-jet kernel proves determinant valuation/degree cancellation."""
import argparse,json,pathlib,time,gzip
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat
ap=argparse.ArgumentParser();ap.add_argument('pair',default='012_013',nargs='?');ap.add_argument('--prime',type=int,default=32003);ap.add_argument('--order',type=int,default=2);ap.add_argument('--low',action='store_true');a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');r=json.load(open(b/('cert_exception2_mod_resultant_'+a.pair+'_p'+str(a.prime)+'.json')));Q=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex');F=[fmpq_mpoly(json.load(gzip.open(b/('cert_exception2_clean_'+p+'.json.gz'),'rt'))['resultant'],Q) for p in r['pairs']];m,n=r['bounds']['w_degrees'];N=m+n;key='valuation_lower_negative' if a.low else 'degree_upper';u=r['bounds'][key]['row_potential'];v=r['bounds'][key]['column_potential'];start=time.time()
def coeffs(f):return {(int(ex[2]),int(ex[1])):int(c) for ex,c in zip(f.monoms(),f.coeffs())}
f,g=map(coeffs,F);As=[]
for k in range(a.order+1):
 A=[[0]*N for i in range(N)]
 for i in range(n):
  for j in range(m+1):A[i][i+j]=f.get((m-j,k-u[i]-v[i+j] if a.low else u[i]+v[i+j]-k),0)
 for i in range(m):
  for j in range(n+1):A[n+i][i+j]=g.get((n-j,k-u[n+i]-v[i+j] if a.low else u[n+i]+v[i+j]-k),0)
 As.append(A)
D=N*(a.order+1);M=fmpq_mat(D,D)
for i in range(a.order+1):
 for j in range(i+1):
  for p in range(N):
   for q in range(N):
    if As[i-j][p][q]:M[i*N+p,j*N+q]=As[i-j][p][q]
print('TOEPLITZ',D,'built',time.time()-start,flush=True);R,rank=M.rref();piv=[next(j for j in range(D) if R[i,j]) for i in range(rank)];free=[j for j in range(D) if j not in piv];V=fmpq_mat(D,len(free))
for k,j in enumerate(free):
 V[j,k]=1
 for i,p in enumerate(piv):V[p,k]=-R[i,j]
assert M*V==fmpq_mat(D,len(free));out={'pairs':r['pairs'],'dimension':D,'order':a.order,'rank':rank,'nullity':len(free),'free_coordinates':free,'nullspace':[[str(V[i,j]) for j in range(len(free))] for i in range(D)]}
if a.low:
 lower=-r['bounds'][key]['value']+len(free);out.update(refined_valuation_lower=lower,mod_valuation=r['mod_valuation'],valuation_attained=lower==r['mod_valuation']);kind='valuation'
else:
 upper=r['bounds'][key]['value']-len(free);out.update(refined_degree_upper=upper,mod_degree=r['mod_degree'],degree_attained=upper==r['mod_degree']);kind='degree'
raw=json.dumps(out,indent=2).encode();data=gzip.compress(raw,mtime=0)
if len(data)>=1900000:
 rows=out.pop('nullspace');paths=[]
 for j in range(0,len(rows),25):
  path=b/('cert_exception2_'+kind+'_toeplitz_'+a.pair+'_rows_'+str(j//25)+'.json.gz');chunk=gzip.compress(json.dumps(rows[j:j+25]).encode(),mtime=0);assert len(chunk)<1900000;path.write_bytes(chunk);paths.append(str(path))
 out['nullspace_chunks']=paths;data=gzip.compress(json.dumps(out,indent=2).encode(),mtime=0)
assert len(data)<1900000;(b/('cert_exception2_'+kind+'_toeplitz_'+a.pair+'.json.gz')).write_bytes(data);print({k:v for k,v in out.items() if k not in ['nullspace','free_coordinates','nullspace_chunks']},'seconds',time.time()-start,flush=True)
