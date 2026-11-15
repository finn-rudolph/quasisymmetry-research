"""Continuation to rational parameters; no claim of a certified exact seed."""
import sys,pickle,time
import numpy as np
import jax,jax.numpy as jnp
sys.path.insert(0,'swarm/M10')
from m10tools import Bif,tree_np
from jax.flatten_util import ravel_pytree
raw=pickle.load(open('swarm/M10/sym_N5_n2_a.pkl','rb'))
b=Bif(raw['z0'],5,2,sym=True,free_pp=True)
za,vf,_=b.project(b.za0.copy(),np.array(raw['v_sym']))
p=tree_np(b.pa.unpack(za)); R=p['G'][0]
v=b.M1.unr(b.V1(vf));v=tree_np(v)
for key in ('x','B','beta'):
 for j,a in enumerate(p[key]):
  power=j-1 if key=='x' else j+1
  p[key][j]=a*R**power
 for j,a in enumerate(v[key]):
  power=j if key=='x' else j+2
  v[key][j]=a*R**power
for key,first in [('G',0),('I',2),('iota',0),('pp',2)]:
 power0=first-1 if key in ('G','I') else first
 p[key]=np.array([x*R**(power0+2*j) for j,x in enumerate(p[key])])
p['G'][0]=1.
b=Bif(p,5,2,sym=True,free_pp=True)
w=np.r_[b.za0,np.array(ravel_pytree(v)[0])[b.g1]]
labels=jax.tree_util.tree_map(lambda a:np.zeros(a.shape),b.pa.zeros())
labels['B'][0][0,0]=1;labels['iota'][0]=2;labels['pp'][0]=3
lab=np.array(ravel_pytree(labels)[0])[b.pa._idx];li=np.array([np.where(lab==i)[0][0] for i in (1,2,3)])
start=w[li].copy();target=np.array([-0.7,0.2,1/7]); rows=np.eye(len(w))[li]
print('scaled start',np.linalg.norm(b.cons(w[:b.na],w[b.na:])),start,flush=True)
t=time.time()
for tt in np.linspace(0,1,11):
 val=start+(target-start)*tt
 def F(w):return np.r_[b.cons(w[:b.na],w[b.na:]),w[li]-val]
 for it in range(12):
  f=F(w);nr=np.linalg.norm(f)
  if nr<1e-12:break
  J=np.r_[b.cons_jac(w[:b.na],w[b.na:]),rows]
  d=-np.linalg.lstsq(J,f,rcond=1e-9)[0]
  print("step",np.linalg.norm(d),"linear",np.linalg.norm(J@d+f),"fd",np.linalg.norm((F(w+1e-5*d)-f)/1e-5-J@d),flush=True)
  best=(nr,w)
  for scale in [1.,.5,.25,.125,.0625,.03125]:
   wn=w+scale*d; nn=np.linalg.norm(F(wn))
   if nn<best[0]:best=(nn,wn)
  w=best[1]
  if best[0]>=nr:break
 print('t',tt,'res',np.linalg.norm(F(w)),'it',it,'wnorm',np.linalg.norm(w),'sec',time.time()-t,flush=True)
 if np.linalg.norm(F(w))>1e-8:break
pickle.dump({'z0':tree_np(b.pa.unpack(jnp.array(w[:b.na]))),'v_sym':w[b.na:],'N':5,'n':2,'sym':True,'w':w,'residual':np.linalg.norm(F(w))},open('swarm/X28/runs/circular_rational_seed2.pkl','wb'))
for i,a in enumerate(w):
 from fractions import Fraction
 f=Fraction(float(a)).limit_denominator(100000)
 print('w',i,'%.16g'%a,str(f),'err %.2g'%(float(f)-a))
