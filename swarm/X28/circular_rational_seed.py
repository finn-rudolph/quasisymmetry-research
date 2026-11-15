"""Construct a numerical bordered seed with rationally prescribed independent coordinates."""
import sys,pickle,time
import numpy as np
from scipy.linalg import qr
import jax,jax.numpy as jnp
sys.path.insert(0,'swarm/M10')
from m10tools import Bif,lm,tree_np
from jax.flatten_util import ravel_pytree
raw=pickle.load(open('swarm/M10/sym_N5_n2_a.pkl','rb'))
raw['z0']['G'][0]=1.
b=Bif(raw['z0'],5,2,sym=True,free_pp=True)
w=np.r_[b.za0,np.array(raw['v_sym'])]
labels=jax.tree_util.tree_map(lambda a: np.zeros(a.shape),b.pa.zeros())
labels['B'][0][0,0]=1;labels['iota'][0]=2;labels['pp'][0]=3
lab=np.array(ravel_pytree(labels)[0])[b.pa._idx]
li=np.array([np.where(lab==i)[0][0] for i in (1,2,3)])
val=np.array([-0.7,0.2,1/7])
rows=np.eye(len(w))[li]
def F(w):return np.r_[b.cons(w[:b.na],w[b.na:]),w[li]-val]
def J(w):return np.r_[b.cons_jac(w[:b.na],w[b.na:]),rows]
t=time.time();w,nr=lm(F,J,w,maxit=15,tol=2e-13,every=1)
print('fixed lambda',nr,'seconds',time.time()-t,flush=True)
_,s,Vt=np.linalg.svd(J(w),full_matrices=False);K=Vt[np.sum(s>1e-10*s[0]):].T
inds=qr(K.T,pivoting=True)[2][:K.shape[1]]
vals=np.round(w[inds]*10)/10
rr=np.eye(len(w))[inds]
def FF(w):return np.r_[F(w),w[inds]-vals]
def JJ(w):return np.r_[J(w),rr]
w,nr=lm(FF,JJ,w,maxit=15,tol=2e-13,every=1)
print('gauge coordinates',list(zip(inds.tolist(),vals.tolist())),'residual',nr,'seconds',time.time()-t,flush=True)
print('lambda',li,w[li],flush=True)
print('base')
pp=tree_np(b.pa.unpack(jnp.array(w[:b.na])))
for k,v in pp.items():
 print(k,flush=True)
 if isinstance(v,list):
  for i,a in enumerate(v):print(i,np.asarray(a)[:,0],flush=True)
 else:print(v,flush=True)
from fractions import Fraction
for i,a in enumerate(w):
 f=Fraction(float(a)).limit_denominator(100000)
 print('w',i,'%.16g'%a,str(f),'err %.2g'%(float(f)-a),flush=True)
pickle.dump({'z0':pp,'v_sym':w[b.na:],'N':5,'n':2,'sym':True,'w':w,'lambda_indices':li,'free_indices':inds,'free_values':vals},open('swarm/X28/runs/circular_rational_seed.pkl','wb'))
