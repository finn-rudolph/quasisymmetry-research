import gzip,json,time,itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();root=Path('swarm/X35');d=json.load(gzip.open(root/'toric_generic.json.gz','rt'));C=fmpq_mpoly_ctx.get(('H','P','W','X','Y'),ordering='lex');H,P,W,X,Y=C.gens();f=[fmpq_mpoly(z,C).compose(H,P,W+Y-1,X,Y) for z in d['equations'][:-1]];mons=[np.array(q.monoms(),dtype=np.int64) for q in f];records=[]
for sign in [-1,1]:
 R=[];K=[];V=[];B=[];row=0
 for i,m in enumerate(mons):
  for mm in m:
   non=mm[[0,1,3,4]]
   for j,v in enumerate(non):R.append(row);K.append(j);V.append(-int(v))
   R.append(row);K.append(4+2*i);V.append(1);B.append(int(sign*mm[2]));row+=1
   for j,v in enumerate(non):R.append(row);K.append(j);V.append(int(v))
   R.extend([row,row]);K.extend([4+2*i,5+2*i]);V.extend([-1,-1]);B.append(int(-sum(non)-sign*mm[2]));row+=1
 A=coo_matrix((V,(R,K)),shape=(row,16)).tocsr();c=np.zeros(16);c[5::2]=1
 sol=linprog(c,A_ub=A,b_ub=B,bounds=[(-8,8)]*4+[(None,None)]*12,method='highs',options={'time_limit':2});assert sol.success;aa=sol.x[:4];print('LP',sign,aa.tolist(),float(sol.fun),flush=True)
 ints=[sorted(set([int(np.floor(v)),int(np.ceil(v))])) for v in aa];best=None
 for zz in itertools.product(*ints):
  ex=np.array(zz);degrees=[];mins=[]
  for m in mons:
   neww=sign*m[:,2]+m[:,[0,1,3,4]]@ex;mins.append(int(min(neww)));degrees.append(int(max(np.sum(m[:,[0,1,3,4]],axis=1)+neww)-min(neww)))
  key=(sum(degrees),max(degrees),degrees)
  if best is None or key<best[0]:best=(key,zz,mins)
 print('INTEGER',sign,best,flush=True);records.append({'sign':sign,'lp':aa.tolist(),'objective':float(sol.fun),'integer':best})
(root/'toric_second_support.json').write_text(json.dumps({'records':records,'seconds':time.time()-start},indent=2));print('DONE',time.time()-start,flush=True)
