"""Certify leading-degree cancellation by exact weighted Sylvester nullspace."""
import argparse,json,pathlib,time
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat
ap=argparse.ArgumentParser();ap.add_argument('pair',default='01_02',nargs='?');ap.add_argument('--prime',type=int,default=32003);a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');r=json.load(open(b/('cert_mod_resultant_'+a.pair+'_p'+str(a.prime)+'.json')));Q=fmpq_mpoly_ctx.get(['P','x','w'],ordering='lex');F=[fmpq_mpoly(json.load(open(b/('cert_resultant_P_'+p+'.json')))['resultant'],Q) for p in r['pairs']];m,n=r['bounds']['w_degrees'];N=m+n;u=r['bounds']['degree_upper']['row_potential'];v=r['bounds']['degree_upper']['column_potential'];A=[[0]*N for i in range(N)]
def coeffs(f):return {(int(ex[2]),int(ex[1])):int(c) for ex,c in zip(f.monoms(),f.coeffs())}
f,g=map(coeffs,F)
for i in range(n):
 for j in range(m+1):A[i][i+j]=f.get((m-j,u[i]+v[i+j]),0)
for i in range(m):
 for j in range(n+1):A[n+i][i+j]=g.get((n-j,u[n+i]+v[i+j]),0)
M=fmpq_mat(A);R,rank=M.rref();piv=[]
for i in range(rank):piv.append(next(j for j in range(N) if R[i,j]))
free=[j for j in range(N) if j not in piv];V=fmpq_mat(N,len(free))
for k,j in enumerate(free):
 V[j,k]=1
 for i,p in enumerate(piv):V[p,k]=-R[i,j]
assert M*V==fmpq_mat(N,len(free));upper=r['bounds']['degree_upper']['value']-len(free);out={'pairs':r['pairs'],'dimension':N,'rank':rank,'nullity':len(free),'refined_degree_upper':upper,'mod_degree':r['mod_degree'],'degree_attained':upper==r['mod_degree'],'leading_matrix':A,'free_coordinates':free,'nullspace':[[str(V[i,j]) for j in range(len(free))] for i in range(N)]}
A1=[[0]*N for i in range(N)]
for i in range(n):
 for j in range(m+1):A1[i][i+j]=f.get((m-j,u[i]+v[i+j]-1),0)
for i in range(m):
 for j in range(n+1):A1[n+i][i+j]=g.get((n-j,u[n+i]+v[i+j]-1),0)
M1=fmpq_mat(A1);rhs=-(M1*V);aug=fmpq_mat([[M[i,j] for j in range(N)]+[rhs[i,j] for j in range(len(free))] for i in range(N)]);AR,arank=aug.rref();out['first_lift_augmented_rank']=arank
if arank==rank:
 V1=fmpq_mat(N,len(free))
 for i,p in enumerate(piv):
  for j in range(len(free)):V1[p,j]=AR[i,N+j]
 assert M*V1+M1*V==fmpq_mat(N,len(free))
 out['first_lift']=[[str(V1[i,j]) for j in range(len(free))] for i in range(N)];out['refined_degree_upper']-=len(free);out['degree_attained']=out['refined_degree_upper']==r['mod_degree']
text=json.dumps(out,indent=2);assert len(text)<1900000;(b/('cert_degree_nullity_'+a.pair+'.json')).write_text(text);print({k:v for k,v in out.items() if k not in ['leading_matrix','nullspace','first_lift','free_coordinates']})
