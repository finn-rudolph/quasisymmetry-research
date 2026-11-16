import gzip,json,time,itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();root=Path('swarm/X35');d=json.load(gzip.open(root/'toric_generic.json.gz','rt'));C=fmpq_mpoly_ctx.get(('H','P','v','X','z'),ordering='lex');H,P,v,X,z=C.gens();O=fmpq_mpoly_ctx.get(('H','P','W','X','Y'),ordering='lex');oh,op,ow,ox,oy=O.gens();f=[fmpq_mpoly(q,O).compose(H,P,v*(z-1),X,1+v*z) for q in d['equations'][:-1]]
for i,q in enumerate(f):print('RAW',i,'terms',len(q),'degree',q.total_degree(),flush=True)
mons=[np.array(q.monoms(),dtype=np.int64) for q in f];records=[]
for sign in [-1,1]:
 R=[];K=[];V=[];B=[];row=0
 for i,m in enumerate(mons):
  for mm in m:
   shear=mm[[0,1,3]];non=mm[[0,1,3,4]]
   for j,val in enumerate(shear):R.append(row);K.append(j);V.append(-int(val))
   R.append(row);K.append(3+2*i);V.append(1);B.append(int(sign*mm[2]));row+=1
   for j,val in enumerate(shear):R.append(row);K.append(j);V.append(int(val))
   R.extend([row,row]);K.extend([3+2*i,4+2*i]);V.extend([-1,-1]);B.append(int(-sum(non)-sign*mm[2]));row+=1
 A=coo_matrix((V,(R,K)),shape=(row,15)).tocsr();cc=np.zeros(15);cc[4::2]=1
 sol=linprog(cc,A_ub=A,b_ub=B,bounds=[(-8,8)]*3+[(None,None)]*12,method='highs',options={'time_limit':2});assert sol.success;aa=sol.x[:3];print('LP',sign,aa.tolist(),float(sol.fun),flush=True)
 ints=[sorted(set([int(np.floor(q)),int(np.ceil(q))])) for q in aa];best=None
 for zz in itertools.product(*ints):
  ex=np.array(zz);degrees=[];mins=[]
  for m in mons:
   nv=sign*m[:,2]+m[:,[0,1,3]]@ex;mins.append(int(min(nv)));degrees.append(int(max(np.sum(m[:,[0,1,3,4]],axis=1)+nv)-min(nv)))
  key=(sum(degrees),max(degrees),degrees)
  if best is None or key<best[0]:best=(key,zz,mins)
 print('INTEGER',sign,best,flush=True);records.append({'sign':sign,'lp':aa.tolist(),'objective':float(sol.fun),'integer':best})
(root/'divisor_support.json').write_text(json.dumps({'raw_terms':[len(q) for q in f],'records':records,'seconds':time.time()-start},indent=2));print('DONE',time.time()-start,flush=True)
