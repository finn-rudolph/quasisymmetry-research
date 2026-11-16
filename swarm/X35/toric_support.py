import gzip,json,time,itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from flint import fmpq_mpoly_ctx,fmpq_mpoly
from pathlib import Path
start=time.time();C=fmpq_mpoly_ctx.get(('h','p','w','x','y'),ordering='lex');source=json.load(gzip.open('swarm/X30/runs/generic_h.json.gz','rt'))
polys=[fmpq_mpoly(z,C) for z in source['equations'][:-1]];mons=[np.array(f.monoms(),dtype=np.int64) for f in polys];N=len(mons)
res=[]
for sx,sy in itertools.product([-1,1],repeat=2):
 R=[];K=[];V=[];B=[];row=0
 for i,m in enumerate(mons):
  for mm in m:
   for j in range(3):R.append(row);K.append(j);V.append(-int(mm[j]))
   R.append(row);K.append(6+3*i);V.append(1);B.append(int(sx*mm[3]));row+=1
   for j in range(3):R.append(row);K.append(j+3);V.append(-int(mm[j]))
   R.append(row);K.append(7+3*i);V.append(1);B.append(int(sy*mm[4]));row+=1
   for j in range(3):
    R.extend([row,row]);K.extend([j,j+3]);V.extend([int(mm[j]),int(mm[j])])
   R.extend([row]*3);K.extend([6+3*i,7+3*i,8+3*i]);V.extend([-1,-1,-1]);B.append(int(-sum(mm[:3])-sx*mm[3]-sy*mm[4]));row+=1
 A=coo_matrix((V,(R,K)),shape=(row,6+3*N)).tocsr();c=np.zeros(6+3*N);c[8::3]=1
 sol=linprog(c,A_ub=A,b_ub=B,bounds=[(-8,8)]*6+[(None,None)]*(3*N),method='highs',options={'time_limit':3})
 if not sol.success:print('LP_FAIL',sx,sy,sol.message,flush=True);continue
 aa=sol.x[:6];print('LP',sx,sy,aa.tolist(),float(sol.fun),flush=True)
 ints=[sorted(set([int(np.floor(v)),int(np.ceil(v))])) for v in aa]
 best=None
 for zz in itertools.product(*ints):
  a=np.array(zz[:3]);b=np.array(zz[3:]);degrees=[];widths=[]
  for m in mons:
   xx=sx*m[:,3]+m[:,:3]@a;yy=sy*m[:,4]+m[:,:3]@b
   dg=int(np.max(np.sum(m[:,:3],axis=1)+xx+yy)-np.min(xx)-np.min(yy));degrees.append(dg);widths.append([int(np.min(xx)),int(np.min(yy))])
  key=(sum(degrees),max(degrees),tuple(degrees))
  if best is None or key<best[0]:best=(key,zz,widths)
 print('INTEGER',sx,sy,best,flush=True);res.append({'sx':sx,'sy':sy,'lp':aa.tolist(),'objective':float(sol.fun),'integer':best})
Path('swarm/X35/toric_support.json').write_text(json.dumps({'results':res,'seconds':time.time()-start},indent=2));print('DONE',time.time()-start,flush=True)
