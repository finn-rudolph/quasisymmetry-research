"""Exact Toeplitz kernels represented by short injective transitions.

Maintain future convolution residuals rather than an ever taller kernel matrix.
All saved transitions have an identity row submatrix and an exact zero constraint
product. These give an inductively checkable independent kernel without expanding
the final tall rational matrix. A prime run is a forecast, never a Q certificate.
"""
import argparse,json,gzip,pathlib,time
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,nmod_mat
ap=argparse.ArgumentParser();ap.add_argument('--prefix',default='cert_exception2');ap.add_argument('--pair',default='012_013');ap.add_argument('--source',default='clean');ap.add_argument('--kind',choices=['degree','valuation'],default='degree');ap.add_argument('--order',type=int,default=20);ap.add_argument('--prime',type=int,default=0);ap.add_argument('--initial');ap.add_argument('--resume');a=ap.parse_args();base=pathlib.Path('swarm/X30/runs');record=json.load(open(base/(a.prefix+'_mod_resultant_'+a.pair+'_p32003.json')));ctx=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex');polys=[fmpq_mpoly(json.load(gzip.open(base/(a.prefix+'_'+a.source+'_'+s+'.json.gz'),'rt'))['resultant'],ctx) for s in record['pairs']];m,n=record['bounds']['w_degrees'];N=m+n;low=a.kind=='valuation';key='valuation_lower_negative' if low else 'degree_upper';weights=record['bounds'][key];u,v=weights['row_potential'],weights['column_potential'];target=record['mod_valuation']+weights['value'] if low else weights['value']-record['mod_degree'];tag=a.prefix+'_'+a.kind+'_'+a.pair+'_factor';start=time.time()
def matrix(rows,ncols=None):
 if isinstance(rows,int):return nmod_mat(rows,ncols,a.prime) if a.prime else fmpq_mat(rows,ncols)
 return nmod_mat(rows,a.prime) if a.prime else fmpq_mat(rows)
def save_rows(name,M,cache=False):
 paths=[]
 for lo in range(0,M.nrows(),8):
  data=[[str(M[i,j]) for j in range(M.ncols())] for i in range(lo,min(lo+8,M.nrows()))];blob=gzip.compress(json.dumps(data).encode(),compresslevel=1,mtime=0);assert len(blob)<1900000;path=base/(name+'_r'+str(lo//8)+('.pkl' if cache else '.json.gz'));path.write_bytes(blob);paths.append(str(path))
 return paths
def read_rows(paths):return sum([json.load(gzip.open(p,'rt')) for p in paths],[])
def get_matrix(paths):return matrix(read_rows(paths))
def coeffs(f):return {(int(ex[2]),int(ex[1])):int(c) for ex,c in zip(f.monoms(),f.coeffs())}
f,g=map(coeffs,polys);As=[]
for k in range(a.order+1):
 rows=[[0]*N for _ in range(N)]
 for i in range(n):
  for j in range(m+1):rows[i][i+j]=f.get((m-j,k-u[i]-v[i+j] if low else u[i]+v[i+j]-k),0)
 for i in range(m):
  for j in range(n+1):rows[n+i][i+j]=g.get((n-j,k-u[n+i]-v[i+j] if low else u[n+i]+v[i+j]-k),0)
 As.append(matrix(rows))
steps=[];initial=None;free=[];oldk=0;m0=-1;residuals={j:matrix(N,0) for j in range(a.order+1)}
if a.resume:
 d=json.load(open(a.resume));assert d['order_limit']==a.order and not a.prime;steps=d['steps'];initial=d['initial'];free=d['free_coordinates'];oldk=d['nullity'];m0=d['order'];residuals={int(k):get_matrix(p) for k,p in d['residuals'].items()}
elif a.initial:
 assert not a.prime;d=json.load(gzip.open(a.initial,'rt')) if a.initial.endswith('.gz') else json.load(open(a.initial));initial=a.initial;rows=d.get('nullspace')
 if rows is None:rows=read_rows(d['nullspace_chunks'])
 V=matrix(rows);m0=d['order'];oldk=V.ncols();free=d['free_coordinates'];assert V.nrows()==N*(m0+1);assert all(V[i,j]==(k==j) for k,i in enumerate(free) for j in range(oldk))
 blocks=[matrix([[V[j*N+i,k] for k in range(oldk)] for i in range(N)]) for j in range(m0+1)]
 for ell in range(a.order+1):
  R=matrix(N,oldk)
  for j in range(min(ell,m0)+1):R+=As[ell-j]*blocks[j]
  if ell<=m0:assert R==matrix(N,oldk)
  else:residuals[ell]=R
print('START',a.pair,a.kind,'prime',a.prime,'order',m0,'nullity',oldk,'target',target,'seconds',time.time()-start,flush=True)
for order in range(m0+1,a.order+1):
 R=residuals.pop(order);W=matrix([[R[i,j] for j in range(oldk)]+[As[0][i,j] for j in range(N)] for i in range(N)]);WR,rank=W.rref();D=oldk+N;piv=[next(j for j in range(D) if WR[i,j]) for i in range(rank)];localfree=[j for j in range(D) if j not in piv];k=len(localfree);B=matrix(D,k)
 for j,col in enumerate(localfree):
  B[col,j]=1
  for i,p in enumerate(piv):B[p,j]=-WR[i,col]
 assert W*B==matrix(N,k);assert all(B[i,j]==(r==j) for r,i in enumerate(localfree) for j in range(k));top=matrix([[B[i,j] for j in range(k)] for i in range(oldk)]) if oldk else matrix(0,k);bottom=matrix([[B[oldk+i,j] for j in range(k)] for i in range(N)])
 choices=free+list(range(order*N,(order+1)*N));free=[choices[i] for i in localfree]
 for ell in range(order+1,a.order+1):residuals[ell]=residuals[ell]*top+As[ell-order]*bottom
 print('STEP',order,'nullity',k,'seconds',time.time()-start,flush=True)
 step={'order':order,'old_nullity':oldk,'nullity':k,'free_rows':localfree}
 if not a.prime:
  step['matrix_chunks']=save_rows(tag+'_step'+str(order),B);steps.append(step);paths={str(ell):save_rows(tag+'_cache_m'+str(order)+'_future'+str(ell),R,True) for ell,R in residuals.items()};checkpoint={'prefix':a.prefix,'pair':a.pair,'kind':a.kind,'order_limit':a.order,'order':order,'nullity':k,'free_coordinates':free,'steps':steps,'initial':initial,'residuals':paths};(base/(tag+'_checkpoint.json')).write_text(json.dumps(checkpoint,indent=2))
 oldk=k
 if k==target:break
 if not a.prime:assert k<target
result={'prefix':a.prefix,'pair':a.pair,'kind':a.kind,'prime':a.prime,'order':order,'dimension':N*(order+1),'nullity':oldk,'target':target,'attained':oldk==target,'free_coordinates':free,'initial':initial,'steps':steps,'representation':'injective kernel transitions','seconds':time.time()-start}
(base/(tag+('_p'+str(a.prime) if a.prime else '')+'.json')).write_text(json.dumps(result,indent=2));print('FINISHED',result['attained'],'order',order,'nullity',oldk,'seconds',time.time()-start,flush=True)
