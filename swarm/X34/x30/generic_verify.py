"""Independent certificate replay using exact products, Sylvester determinants,
certified degree bounds and a full finite-field evaluation grid.
No imported generator code or rational Groebner solver.
"""
import argparse,gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,nmod_poly,nmod_mat
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int);a=ap.parse_args();base=Path('swarm/X34/x30/runs');stem=f'resume_modes_eta1_n{a.mode}';start=time.time();prime=32003
A=fmpq_mpoly_ctx.get(['h','p','w','x'],ordering='lex');C=fmpq_mpoly_ctx.get(['p','w','x'],ordering='lex');p,w,x=C.gens()
d=json.loads((base/(stem+'_h.json')).read_text());assert d==json.loads((Path('swarm/X30/runs')/(stem+'_h.json')).read_text());assert d['guards']==['x','w','w-1'];assert d['equations'][-1]=='sat*w^2*x - sat*w*x - 1' or fmpq_mpoly(d['equations'][-1],fmpq_mpoly_ctx.get(['sat','w','x']))==fmpq_mpoly('sat*x*w*(w-1)-1',fmpq_mpoly_ctx.get(['sat','w','x']))
original=[fmpq_mpoly(v,A) for v in d['equations'][:-1]]
def drop(f,k):return C.from_dict({tuple(m[1:]):v for m,v in f.to_dict().items() if m[0]==k})
assert all(m[0]==0 for m in original[0].monoms());assert all(m[0]<=1 for f in original[1:] for m in f.monoms());F=drop(original[0],0);rows=[(drop(f,1),drop(f,0)) for f in original[1:]]
def coefficient(f,k):return C.from_dict({(0,m[1],m[2]):v for m,v in f.to_dict().items() if m[0]==k})
def proportional(f,g):
 assert f and g;c=f.leading_coefficient()/g.leading_coefficient();assert f==c*g;return str(c)
def unit(powers):
 ans=C.constant(1)
 for v,e in zip((x,w,w-1),powers):assert e>=0;ans*=v**e
 return ans

def bareiss(M):
 M=[list(r) for r in M];N=len(M);previous=C.constant(1);sign=1
 for k in range(N-1):
  if not M[k][k]:
   j=next(i for i in range(k+1,N) if M[i][k]);M[k],M[j]=M[j],M[k];sign=-sign
  pivot=M[k][k]
  for i in range(k+1,N):
   for j in range(k+1,N):
    q,r=divmod(pivot*M[i][j]-M[i][k]*M[k][j],previous);assert not r;M[i][j]=q
  for i in range(k+1,N):M[i][k]=C.constant(0)
  previous=pivot
 return sign*M[-1][-1]
G={};stage1=[]
for pair in ('01','02','03','12'):
 rec=json.loads((base/(stem+'_resultant_p_'+pair+'.json')).read_text());i,j=map(int,pair);aa,bb=rows[i];cc,dd=rows[j];E0=aa*dd-cc*bb;assert E0==fmpq_mpoly(rec['h_pair_minor'],C)
 assert F==fmpq_mpoly(rec['F'],C);lc=coefficient(F,3);assert F.degrees()[0]==3 and lc==fmpq_mpoly(rec['pressure_leading'],C)
 assert lc==(-72 if a.mode==3 else -9)*w**3
 exported=fmpq_mpoly(rec['E'],C);E=unit(rec['E_removed_units'])*exported;quot=fmpq_mpoly(rec['pressure_pseudoquotient'],C)
 assert lc**rec['pressure_pseudopower']*E0==quot*F+fmpq_mpoly(rec['E_scale'],C)*E
 m=int(F.degrees()[0]);n=int(exported.degrees()[0]);fc=[coefficient(F,k) for k in range(m,-1,-1)];ec=[coefficient(exported,k) for k in range(n,-1,-1)];zero=C.constant(0)
 M=[[zero]*i+fc+[zero]*(n-i-1) for i in range(n)]+[[zero]*i+ec+[zero]*(m-i-1) for i in range(m)]
 result=bareiss(M);g=fmpq_mpoly(rec['resultant'],C);assert result==fmpq_mpoly(rec['resultant_scale'],C)*unit(rec['resultant_removed_units'])*g;G[pair]=g
 stage1.append({'pair':pair,'sylvester_size':m+n});print('FIRST_RESULTANT_PASS',pair,flush=True)

def coefficients(f):
 ans={}
 for m,c in f.to_dict().items():
  assert m[0]==0 and c.denominator==1;ans.setdefault(int(m[1]),{})[int(m[2])]=int(c)
 return ans

def modpoly(f):
 cc=coefficients(f);assert set(cc)<=set([0]);dd=cc.get(0,{})
 return nmod_poly([dd.get(i,0)%prime for i in range(max(dd,default=0)+1)],prime)
records=[];rawmod=[]
for pair in ('01_02','01_03','01_12'):
 rec=json.loads((base/(stem+'_mod_'+pair+'.json')).read_text());ker=json.loads(gzip.decompress((base/(stem+'_degree_'+pair+'.json.gz')).read_bytes()));assert rec['prime']==prime and ker['pairs']==rec['pairs']
 f,g=[G[v] for v in rec['pairs']];fd,gd=coefficients(f),coefficients(g);m,n=max(fd),max(gd);N=m+n;assert [m,n]==rec['bounds']['w_degrees'];E=[[{} for j in range(N)] for i in range(N)]
 for i in range(n):
  for j in range(m+1):E[i][i+j]=fd.get(m-j,{})
 for i in range(m):
  for j in range(n+1):E[n+i][i+j]=gd.get(n-j,{})
 for key,sgn in (('degree_upper',1),('valuation_lower_negative',-1)):
  cert=rec['bounds'][key];u=cert['row_potential'];v=cert['column_potential'];sigma=cert['assignment'];assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N));assert sum(u)+sum(v)==cert['value'];sel=0
  for i in range(N):
   for j in range(N):
    if E[i][j]:assert u[i]+v[j]>=(max(E[i][j]) if sgn==1 else -min(E[i][j]))
   assert E[i][sigma[i]];sel+=max(E[i][sigma[i]]) if sgn==1 else -min(E[i][sigma[i]])
  assert sel==cert['value']
 upper=rec['bounds']['degree_upper'];u=upper['row_potential'];v=upper['column_potential'];order=ker['order'];D=N*(order+1);assert D==ker['dimension'];V=fmpq_mat(ker['nullspace']);k=V.ncols();free=ker['free_coordinates'];assert V.nrows()==D and k==ker['nullity']==len(free);assert all(V[free[i],j]==int(i==j) for i in range(k) for j in range(k));Toe=fmpq_mat(D,D)
 for bi in range(order+1):
  for bj in range(bi+1):
   ell=bi-bj
   for i in range(N):
    for j in range(N):
     value=E[i][j].get(u[i]+v[j]-ell,0)
     if value:Toe[bi*N+i,bj*N+j]=value
 assert Toe*V==fmpq_mat(D,k);refined=upper['value']-k;assert refined==ker['refined_degree_upper']==rec['mod_degree']
 fq=[nmod_poly([fd.get(j,{}).get(i,0)%prime for i in range(max(fd.get(j,{}),default=0)+1)],prime) for j in range(m,-1,-1)];gq=[nmod_poly([gd.get(j,{}).get(i,0)%prime for i in range(max(gd.get(j,{}),default=0)+1)],prime) for j in range(n,-1,-1)];assert fq[0] and gq[0]
 H=modpoly(fmpq_mpoly(rec['normalized_resultant'],C));Rmod=H*nmod_poly([0,1],prime)**rec['mod_valuation'];assert Rmod.degree()==refined and refined<prime
 for value in range(refined+1):
  fv=[int(q(value)) for q in fq];gv=[int(q(value)) for q in gq];M=[[0]*i+fv+[0]*(n-i-1) for i in range(n)]+[[0]*i+gv+[0]*(m-i-1) for i in range(m)];assert int(nmod_mat(M,prime).det())==int(Rmod(value)),(pair,value)
 lower=-rec['bounds']['valuation_lower_negative']['value']
 if pair=='01_02':assert lower==rec['mod_valuation'] and H[0]!=0;rawmod.append(H)
 else:rawmod.append(Rmod)
 records.append({'pair':pair,'degree_bound':upper['value'],'kernel_nullity':k,'degree':refined,'valuation_lower':lower,'grid_points':refined+1});print('DEGREE_AND_GRID_PASS',pair,time.time()-start,flush=True)
g,u,v=rawmod[0].xgcd(rawmod[1]);h,aa,bb=g.xgcd(rawmod[2]);one=nmod_poly([1],prime);assert h==one;mult=[aa*u,aa*v,bb];assert sum((m*f for m,f in zip(mult,rawmod)),nmod_poly([],prime))==one
out={'verified':True,'mode':a.mode,'prime':prime,'stage1':stage1,'degree_certificates':records,'modular_bezout_ascending':[[int(c) for c in f] for f in mult],'meaning':'exact characteristic-zero coprimality after the proved x-power removal, hence generic eta=+-1 chart empty','seconds':time.time()-start};(base/(stem+'_verify.json')).write_text(json.dumps(out,indent=2)+'\n');print('GENERIC_EXACT_Q_PASS',a.mode,time.time()-start,flush=True)
