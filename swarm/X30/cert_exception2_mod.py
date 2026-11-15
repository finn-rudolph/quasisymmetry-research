"""Exact modular resultants plus certified Sylvester x-degree bounds."""
import argparse,json,pathlib,time,math,gzip
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpz_mod_mpoly_ctx,fmpz_mod_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--pairs',default='012,013,014,023');ap.add_argument('--prime',type=int,default=32003);a=ap.parse_args();base=pathlib.Path('swarm/X30/runs');pairs=a.pairs.split(',');Q=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex');K=fmpz_mod_mpoly_ctx.get(['q','x','y'],a.prime,ordering='lex');F=[fmpq_mpoly(json.load(gzip.open(base/('cert_exception2_clean_'+p+'.json.gz'),'rt'))['resultant'],Q) for p in pairs];start=time.time()
def bounds(f,g):
 m=int(f.degrees()[2]);n=int(g.degrees()[2]);N=m+n
 def degrees(p):
  dd={};vv={}
  for ex,c in zip(p.monoms(),p.coeffs()):
   assert ex[0]==0 and c.denominator==1
   k=int(ex[2]);v=int(ex[1]);dd[k]=max(dd.get(k,-1),v);vv[k]=min(vv.get(k,10**9),v)
  return dd,vv
 fd,fv=degrees(f);gd,gv=degrees(g);hi=np.full((N,N),-10**6,dtype=np.int64);lo=np.full((N,N),-10**6,dtype=np.int64)
 for i in range(n):
  for j in range(m+1):
   if m-j in fd:hi[i,i+j]=fd[m-j];lo[i,i+j]=-fv[m-j]
 for i in range(m):
  for j in range(n+1):
   if n-j in gd:hi[n+i,i+j]=gd[n-j];lo[n+i,i+j]=-gv[n-j]
 def certify(W):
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
 return {'degree_upper':certify(hi),'valuation_lower_negative':certify(lo),'w_degrees':[m,n]}
common=None;records=[]
for j in range(1,len(F)):
 bb=bounds(F[0],F[j]);print('BOUNDS',pairs[0],pairs[j],bb['degree_upper']['value'],-bb['valuation_lower_negative']['value'],'seconds',time.time()-start,flush=True)
 f=fmpz_mod_mpoly(str(F[0]),K);g=fmpz_mod_mpoly(str(F[j]),K)
 assert int(f.degrees()[2])==int(F[0].degrees()[2]) and int(g.degrees()[2])==int(F[j].degrees()[2])
 R=f.resultant(g,'y');assert R
 degree=max(int(m[1]) for m in R.monoms());val=min(int(m[1]) for m in R.monoms());x=K.gens()[1];H=R//(x**val);common=H if common is None else common.gcd(H)
 rec={'pairs':[pairs[0],pairs[j]],'bounds':bb,'prime':a.prime,'mod_degree':degree,'mod_valuation':val,'degree_attained':degree==bb['degree_upper']['value'],'valuation_attained':val==-bb['valuation_lower_negative']['value'],'normalized_resultant':str(H),'common_gcd':str(common)};records.append(rec);(base/('cert_exception2_mod_resultant_'+pairs[0]+'_'+pairs[j]+'_p'+str(a.prime)+'.json')).write_text(json.dumps(rec,indent=2));print('MOD_RESULTANT',degree,val,'attained',rec['degree_attained'],rec['valuation_attained'],'gcddegree',common.degrees(),'seconds',time.time()-start,flush=True)
(base/('cert_exception2_mod_resultants_p'+str(a.prime)+'_summary.json')).write_text(json.dumps({'prime':a.prime,'records':[{'pairs':r['pairs'],'degree_attained':r['degree_attained'],'valuation_attained':r['valuation_attained']} for r in records],'gcd':str(common)},indent=2))
