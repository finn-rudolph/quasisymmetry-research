"""Exact finite-jet kernel proves determinant valuation/degree cancellation."""
import argparse,json,pathlib,time,gzip
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat
ap=argparse.ArgumentParser();ap.add_argument('pair',default='01_02',nargs='?');ap.add_argument('--prime',type=int,default=32003);ap.add_argument('--order',type=int,default=2);a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');r=json.load(open(b/('cert_mod_resultant_'+a.pair+'_p'+str(a.prime)+'.json')));Q=fmpq_mpoly_ctx.get(['P','x','w'],ordering='lex');F=[fmpq_mpoly(json.load(open(b/('cert_resultant_P_'+p+'.json')))['resultant'],Q) for p in r['pairs']];m,n=r['bounds']['w_degrees'];N=m+n;u=r['bounds']['degree_upper']['row_potential'];v=r['bounds']['degree_upper']['column_potential'];start=time.time()
def coeffs(f):return {(int(ex[2]),int(ex[1])):int(c) for ex,c in zip(f.monoms(),f.coeffs())}
f,g=map(coeffs,F);As=[]
for k in range(a.order+1):
 A=[[0]*N for i in range(N)]
 for i in range(n):
  for j in range(m+1):A[i][i+j]=f.get((m-j,u[i]+v[i+j]-k),0)
 for i in range(m):
  for j in range(n+1):A[n+i][i+j]=g.get((n-j,u[n+i]+v[i+j]-k),0)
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
assert M*V==fmpq_mat(D,len(free));upper=r['bounds']['degree_upper']['value']-len(free);out={'pairs':r['pairs'],'dimension':D,'order':a.order,'rank':rank,'nullity':len(free),'refined_degree_upper':upper,'mod_degree':r['mod_degree'],'degree_attained':upper==r['mod_degree'],'free_coordinates':free,'nullspace':[[str(V[i,j]) for j in range(len(free))] for i in range(D)]};raw=json.dumps(out,indent=2).encode();data=gzip.compress(raw,mtime=0);assert len(data)<1900000;(b/('cert_degree_toeplitz_'+a.pair+'.json.gz')).write_bytes(data);print({k:v for k,v in out.items() if k not in ['nullspace','free_coordinates']},'seconds',time.time()-start,flush=True)
