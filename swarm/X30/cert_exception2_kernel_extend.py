"""Extend a Toeplitz kernel using small exact coefficient constraints."""
import argparse,json,gzip,pathlib,time
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat
ap=argparse.ArgumentParser();ap.add_argument('--order',type=int,default=20);ap.add_argument('--pair',default='012_013');ap.add_argument('--resume');ap.add_argument('--low',action='store_true');a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');r=json.load(open(b/('cert_exception2_mod_resultant_'+a.pair+'_p32003.json')));kind='valuation' if a.low else 'degree';path=b/('cert_exception2_'+kind+'_toeplitz_'+a.pair+'.json.gz');old=json.load(open(a.resume)) if a.resume else json.load(gzip.open(path,'rt'));rows=old.get('nullspace')
if rows is None:rows=sum([json.load(gzip.open(p,'rt')) for p in old['nullspace_chunks']],[])
V=fmpq_mat(rows);free=old['free_coordinates'];m0=old['order'];a.order=max(a.order,m0);N=old['dimension']//(m0+1);assert N==sum(r['bounds']['w_degrees']);Q=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex');F=[fmpq_mpoly(json.load(gzip.open(b/('cert_exception2_clean_'+p+'.json.gz'),'rt'))['resultant'],Q) for p in r['pairs']];m,n=r['bounds']['w_degrees'];key='valuation_lower_negative' if a.low else 'degree_upper';u=r['bounds'][key]['row_potential'];v=r['bounds'][key]['column_potential'];lower=-r['bounds'][key]['value'];target=r['mod_valuation']-lower if a.low else -lower-r['mod_degree'];start=time.time()
assert all(V[i,j]==(k==j) for k,i in enumerate(free) for j in range(len(free)))
def coeffs(f):return {(int(ex[2]),int(ex[1])):int(c) for ex,c in zip(f.monoms(),f.coeffs())}
f,g=map(coeffs,F);As=[]
for k in range(a.order+1):
 A=[[0]*N for i in range(N)]
 for i in range(n):
  for j in range(m+1):A[i][i+j]=f.get((m-j,k-u[i]-v[i+j] if a.low else u[i]+v[i+j]-k),0)
 for i in range(m):
  for j in range(n+1):A[n+i][i+j]=g.get((n-j,k-u[n+i]-v[i+j] if a.low else u[n+i]+v[i+j]-k),0)
 As.append(fmpq_mat(A))
# Verify starting certificate blockwise before extending.
for k in range(m0+1):
 S=fmpq_mat(N,V.ncols())
 for j in range(k+1):S+=As[k-j]*fmpq_mat([[V[j*N+i,c] for c in range(V.ncols())] for i in range(N)])
 assert S==fmpq_mat(N,V.ncols())
print('START_KERNEL',m0,V.ncols(),'target',target,'seconds',time.time()-start,flush=True)
order=m0
def checkpoint(order,V,free):
 chunks=[]
 for j in range(0,V.nrows(),10):
  rows=[[str(V[i,c]) for c in range(V.ncols())] for i in range(j,min(j+10,V.nrows()))];cp=b/('cert_exception2_'+kind+'_'+a.pair+'_kernel_m'+str(order)+'_r'+str(j//10)+'.pkl');blob=gzip.compress(json.dumps(rows).encode(),compresslevel=1,mtime=0);assert len(blob)<1900000;cp.write_bytes(blob);chunks.append(str(cp))
 meta={'pairs':r['pairs'],'dimension':V.nrows(),'order':order,'nullity':V.ncols(),'free_coordinates':free,'nullspace_chunks':chunks,'refined_valuation_lower':lower+V.ncols(),'mod_valuation':r['mod_valuation'],'valuation_attained':lower+V.ncols()==r['mod_valuation'],'cache_only':True}
 meta.update(refined_degree_upper=-lower-V.ncols(),mod_degree=r['mod_degree'],degree_attained=-lower-V.ncols()==r['mod_degree']);(b/('cert_exception2_'+kind+'_'+a.pair+'_kernel_checkpoint.json')).write_text(json.dumps(meta,indent=2));print('CHECKPOINT',order,'seconds',time.time()-start,flush=True)
for order in range(m0+1,(m0 if V.ncols()==target else a.order)+1):
 oldk=V.ncols();R=fmpq_mat(N,oldk)
 for j in range(order):R+=As[order-j]*fmpq_mat([[V[j*N+i,c] for c in range(oldk)] for i in range(N)])
 W=fmpq_mat([[R[i,j] for j in range(oldk)]+[As[0][i,j] for j in range(N)] for i in range(N)]);WR,rank=W.rref();D=oldk+N;piv=[next(j for j in range(D) if WR[i,j]) for i in range(rank)];newfree=[j for j in range(D) if j not in piv];B=fmpq_mat(D,len(newfree))
 for k,j in enumerate(newfree):
  B[j,k]=1
  for i,p in enumerate(piv):B[p,k]=-WR[i,j]
 assert W*B==fmpq_mat(N,len(newfree))
 top=V*fmpq_mat([[B[i,j] for j in range(len(newfree))] for i in range(oldk)]);V=fmpq_mat([[top[i,j] for j in range(len(newfree))] for i in range(top.nrows())]+[[B[oldk+i,j] for j in range(len(newfree))] for i in range(N)]);choices=free+list(range(order*N,(order+1)*N));free=[choices[j] for j in newfree]
 assert all(V[i,j]==(k==j) for k,i in enumerate(free) for j in range(len(free)))
 assert len(free)<=target;print('EXTEND',order,'nullity',len(free),'valuation',lower+len(free),'seconds',time.time()-start,flush=True)
 checkpoint(order,V,free)
 if len(free)==target:break
out={'pairs':r['pairs'],'dimension':V.nrows(),'order':order,'rank':V.nrows()-V.ncols(),'nullity':V.ncols(),'free_coordinates':free,'nullspace':[[str(V[i,j]) for j in range(V.ncols())] for i in range(V.nrows())],'refined_valuation_lower':lower+V.ncols(),'mod_valuation':r['mod_valuation'],'valuation_attained':lower+V.ncols()==r['mod_valuation'],'method':'exact incremental kernel extension'};out.update(refined_degree_upper=-lower-V.ncols(),mod_degree=r['mod_degree'],degree_attained=-lower-V.ncols()==r['mod_degree']);raw=json.dumps(out).encode();data=gzip.compress(raw,mtime=0)
if len(data)>=1900000:
 rows=out.pop('nullspace');chunks=[]
 for j in range(0,len(rows),25):
  cp=b/('cert_exception2_'+kind+'_toeplitz_'+a.pair+'_rows_'+str(j//25)+'.json.gz');blob=gzip.compress(json.dumps(rows[j:j+25]).encode(),mtime=0);assert len(blob)<1900000;cp.write_bytes(blob);chunks.append(str(cp))
 out['nullspace_chunks']=chunks;data=gzip.compress(json.dumps(out).encode(),mtime=0)
assert len(data)<1900000;path.write_bytes(data);print('SAVED',out['valuation_attained' if a.low else 'degree_attained'],'seconds',time.time()-start,flush=True)
