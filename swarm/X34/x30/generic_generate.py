"""Generate compact exact-Q degree certificates and finite-field resultants.
Adapted from X30 cert_mod_resultants.py / cert_degree_toeplitz.py.
"""
import argparse,json,pathlib,time,gzip
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,fmpz_mod_mpoly_ctx,fmpz_mod_mpoly
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int);ap.add_argument('--pairs',default='01,02,03,12');ap.add_argument('--prime',type=int,default=32003);a=ap.parse_args()
b=pathlib.Path('swarm/X34/x30/runs');stem=f'resume_modes_eta1_n{a.mode}';pairs=a.pairs.split(',');Q=fmpq_mpoly_ctx.get(['p','w','x'],ordering='lex');K=fmpz_mod_mpoly_ctx.get(['p','w','x'],a.prime,ordering='lex');F=[fmpq_mpoly(json.load(open(b/(stem+'_resultant_p_'+p+'.json')))['resultant'],Q) for p in pairs];start=time.time()
def entries(f,g):
 m=int(f.degrees()[1]);n=int(g.degrees()[1]);N=m+n
 def coefficients(p):
  dd={}
  for ex,c in p.to_dict().items():
   assert ex[0]==0 and c.denominator==1
   dd.setdefault(int(ex[1]),{})[int(ex[2])]=int(c)
  return dd
 fd,gd=coefficients(f),coefficients(g);E=[[{} for j in range(N)] for i in range(N)]
 for i in range(n):
  for j in range(m+1):E[i][i+j]=fd.get(m-j,{})
 for i in range(m):
  for j in range(n+1):E[n+i][i+j]=gd.get(n-j,{})
 return E,m,n

def certify(E,sign):
 N=len(E);W=np.full((N,N),-10**6,dtype=np.int64)
 for i in range(N):
  for j in range(N):
   if E[i][j]:W[i,j]=max(E[i][j]) if sign==1 else -min(E[i][j])
 row,col=linear_sum_assignment(W,maximize=True);sigma=list(map(int,col));assert list(row)==list(range(N));assert all(W[i,sigma[i]]>-10**5 for i in range(N));v=[0]*N
 for _ in range(N):
  changed=False
  for i in range(N):
   k=sigma[i];aik=int(W[i,k])
   for j in range(N):
    if W[i,j]<-10**5:continue
    lower=v[k]+int(W[i,j])-aik
    if v[j]<lower:v[j]=lower;changed=True
  if not changed:break
 u=[int(W[i,sigma[i]])-v[sigma[i]] for i in range(N)];assert all(u[i]+v[j]>=int(W[i,j]) for i in range(N) for j in range(N) if W[i,j]>-10**5)
 val=sum(u)+sum(v);assert val==sum(int(W[i,sigma[i]]) for i in range(N));return {'value':val,'assignment':sigma,'row_potential':u,'column_potential':v}

def kernel(E,bb,degree,pair):
 N=len(E);u=bb['degree_upper']['row_potential'];v=bb['degree_upper']['column_potential']
 for order in (1,2,3,4):
  D=N*(order+1);M=fmpq_mat(D,D)
  for bi in range(order+1):
   for bj in range(bi+1):
    ell=bi-bj
    for i in range(N):
     for j in range(N):
      c=E[i][j].get(u[i]+v[j]-ell,0)
      if c:M[bi*N+i,bj*N+j]=c
  R,rank=M.rref();piv=[next(j for j in range(D) if R[i,j]) for i in range(rank)];free=[j for j in range(D) if j not in piv];V=fmpq_mat(D,len(free))
  for k,j in enumerate(free):
   V[j,k]=1
   for i,p in enumerate(piv):V[p,k]=-R[i,j]
  assert M*V==fmpq_mat(D,len(free));upper=bb['degree_upper']['value']-len(free)
  print('KERNEL',pair,'order',order,'dim',D,'nullity',len(free),'upper',upper,'wanted',degree,'seconds',time.time()-start,flush=True)
  if upper==degree:break
 assert upper==degree
 out={'pairs':pair.split('_'),'dimension':D,'order':order,'rank':rank,'nullity':len(free),'refined_degree_upper':upper,'mod_degree':degree,'degree_attained':True,'free_coordinates':free,'nullspace':[[str(V[i,j]) for j in range(len(free))] for i in range(D)]}
 data=gzip.compress(json.dumps(out,indent=2).encode(),mtime=0);assert len(data)<1900000;(b/(stem+'_degree_'+pair+'.json.gz')).write_bytes(data)
 return out
common=None;records=[]
for j in range(1,len(F)):
 E,m,n=entries(F[0],F[j]);bb={'degree_upper':certify(E,1),'valuation_lower_negative':certify(E,-1),'w_degrees':[m,n]};pair=pairs[0]+'_'+pairs[j]
 print('BOUNDS',pair,bb['degree_upper']['value'],-bb['valuation_lower_negative']['value'],'seconds',time.time()-start,flush=True)
 f=fmpz_mod_mpoly(str(F[0]),K);g=fmpz_mod_mpoly(str(F[j]),K);assert f.degrees()[1]==m and g.degrees()[1]==n
 R=f.resultant(g,'w');assert R;degree=max(int(ex[2]) for ex in R.monoms());val=min(int(ex[2]) for ex in R.monoms());x=K.gens()[2];H=R//(x**val);common=H if common is None else common.gcd(H)
 rec={'pairs':[pairs[0],pairs[j]],'bounds':bb,'prime':a.prime,'mod_degree':degree,'mod_valuation':val,'normalized_resultant':str(H),'common_gcd':str(common)};(b/(stem+'_mod_'+pair+'.json')).write_text(json.dumps(rec,indent=2)+'\n')
 print('RESULTANT',pair,'degree',degree,'valuation',val,'gcddegree',common.degrees(),'seconds',time.time()-start,flush=True)
 kn=kernel(E,bb,degree,pair);records.append({'pair':pair,'degree':degree,'valuation':val,'kernel_nullity':kn['nullity']})
assert common.total_degree()==0
(b/(stem+'_generate.json')).write_text(json.dumps({'mode':a.mode,'records':records,'seconds':time.time()-start},indent=2)+'\n')
print('GENERIC_GENERATION_PASS',a.mode,time.time()-start,flush=True)
