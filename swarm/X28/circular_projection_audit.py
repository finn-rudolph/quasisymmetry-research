"""Audit literal vs covariant differential of M10's LS residual. No writes except stdout."""
import sys,pickle,time
import numpy as np
import jax, jax.numpy as jnp
sys.path.insert(0,'swarm/M10')
from m10tools import Bif
from jax.flatten_util import ravel_pytree
raw=pickle.load(open('swarm/M10/sym_N5_n2_a.pkl','rb'))
b=Bif(raw['z0'],5,2,sym=True,free_pp=True)
za,vf,nc=b.project(b.za0.copy(),np.array(raw['v_sym']))
o,q,J,U=b.obstruction(za,vf)
print('seed',nc,'Q',np.linalg.norm(o),'na/nv',b.na,b.nv,flush=True)
C=b.cons_jac(za,vf); _,s,Vt=np.linalg.svd(C,full_matrices=False)
rk=np.sum(s>1e-10*s[0]); K=Vt[rk:].T
ordt=jax.tree_util.tree_map(lambda a: np.zeros(a.shape),b.pa.zeros())
for j,a in enumerate(ordt['x']): a[...] = j
for j,a in enumerate(ordt['B']): a[...] = j+1
for j,a in enumerate(ordt['beta']): a[...] = j+1
for key,first in [('G',0),('I',2),('iota',0),('pp',0)]: ordt[key]=np.array([first+2*i for i in range(len(ordt[key]))],float)
mk=np.array(ravel_pytree(b.pa.mask())[0])>0.5
od=np.array(ravel_pytree(ordt)[0])[mk]
P=K[:b.na][od<=1]
_,s,Vt=np.linalg.svd(P,full_matrices=True); rp=np.sum(s>1e-9*s[0]); F=K@Vt[rp:].T
print('fibre dim',F.shape[1],flush=True)
for j in range(F.shape[1]):
 d=F[:,j]; h=1e-4
 op=b.obstruction(za+h*d[:b.na],vf+h*d[b.na:])[0]
 om=b.obstruction(za-h*d[:b.na],vf-h*d[b.na:])[0]
 do=(op-om)/(2*h)
 print('direction',j,'raw',np.linalg.norm(do),'covariant',np.linalg.norm(do-U@(U.T@do)),'norm derivative',o@do/np.linalg.norm(o),flush=True)
