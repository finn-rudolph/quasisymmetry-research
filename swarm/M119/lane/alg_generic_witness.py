"""Verify independence of 59 generic-kernel vectors at a modular specialization."""
import numpy as np
from math import comb
from functools import cache
from fractions import Fraction
from alg_components import top_forms
import sys
from alg_macaulay import weighted_degree, monomials

P=32003
h,g,s=2,5,3
def div(a,b):return a*pow(int(b),-1,P)%P
params={'h':h,'g':g,'s':s,'iiH':div(1,h),'iiG':div(1,g),'iiS':div(1,s),'iiE':div(1,2*h+s)}
def term_value(term):
 coefficient=-1 if term.startswith('-') else 1
 for factor in term.lstrip('+-').split('*'):
  name,*power=factor.split('^')
  if name in params:
   coefficient*=pow(params[name],int(power[0]) if power else 1,P)
  else:
   q=Fraction(name);coefficient*=div(q.numerator,q.denominator)
 return coefficient%P
forms=[{m:sum(map(term_value,terms))%P for m,terms in f.items()} for f in top_forms(sys.argv[1],4)]
assert len(forms)==10
wt=(4,3,2,2,1)
basis=[m+(18-weighted_degree(m),) for m in monomials(wt,18) if weighted_degree(m)>=15]
def extend(rows,base):
 added=[]
 for row in rows:
  z=row.copy()%P
  for ix,v in base:
   if z[ix]:
    z=(z-z[ix]*v)%P
  nz=np.flatnonzero(z)
  if len(nz):
   ix=nz[0];z=(z*div(1,z[ix]))%P
   base.append((ix,z));added.append(ix)
 return added
def kernel(M):
 pivots=[]
 extend(M,pivots)
 free=set(range(len(M[0])))-{j for j,_ in pivots}
 K=np.eye(len(M[0]),dtype=np.int64)[sorted(free)]
 for j,row in reversed(pivots):
  K[:,j]=(-K@row)%P
 return K
@cache
def part(n,k):
 if n==0:return [()] if k>=0 else []
 return [(j,)+m for j in range(k+1) for m in part(n-1,k-j)]
def local(chart, x,bound):
 # Dehomogenize by setting chart=1. Other spatial variables and t are local coordinates.
 delbase=lambda m:m[:chart]+m[chart+1:]
 point=x[:chart]+x[chart+1:]+(0,)
 assert x[chart]==1
 ids=[d for d in part(5,bound) if d[-1]<=3]
 pos={d:i for i,d in enumerate(ids)}
 monall=list(set(m for f in forms for m in f)|set(basis))
 # exponents are small (<=18); precompute univariate divided derivatives.
 tabs=[[[comb(a,b)*pow(int(y),a-b,P)%P if b<=a else 0 for b in range(bound+1)] for a in range(19)] for y in point]
 V={}; n=len(ids)
 for orig in monall:
  m=delbase(orig); row=np.zeros(n,dtype=np.int64)
  for di,d in enumerate(ids):
   if d[-1]!=m[-1]:continue
   val=1
   for i in range(4):
    val=val*tabs[i][m[i]][d[i]]%P
    if not val:break
   row[di]=val
  V[orig]=row
 constraints=[]
 for f in forms:
  frow=sum(c*V[m] for m,c in f.items())%P
  if frow[0]:
   raise AssertionError(('nonzero',chart,x,frow[0]))
  for shift in ids:
   if sum(shift)>=bound:continue
   row=np.zeros(n,dtype=np.int64)
   for j,d in enumerate(ids):
    gam=tuple(a+b for a,b in zip(d,shift))
    if gam in pos:row[pos[gam]]=frow[j]
   if np.any(row):constraints.append(row)
 k=kernel(constraints) if constraints else np.eye(n,dtype=np.int64)
 outputs=k@np.column_stack([V[m] for m in basis])%P
 return k.shape[0],outputs

points=[]
def E(label,a,b,c,d):points.append((label,4,(div(a,h**3),div(b,h**2),div(c,h),div(d,h),1)))
for j in range(24):
 points.append(('I',3,(j,0,3,1,0)))
 E('II',0,0,3*j,j)
 E('III',0,0,div(24*j,7),j)
 v=j-4; dz=div(2*(1-v*v),3);bz=4*(1-3*v*v+2*v**3);az=div(8*bz-54*dz*dz,3)
 E('IV',az,bz,6*dz,dz)
for t in (div(4*h,2*h-g),div(2*h,s)):
 E('V',div(2*t**4,3)-t**3,t*t,t*t,div(t*t-t,3))
moving_d=div(-4,3*s)
points.append(('moving',4,(0,0,3*moving_d%P,moving_d,1)))
base=[]
for tag,chart,x in points:
 k,rows=local(chart,x,0)
 extend(rows,base)
print('Point-evaluation rank',len(base))
assert len(base)==41
for tag,chart,x in points:
 if tag=='moving':
  k,rows=local(chart,x,1)
  assert k==3
  extend(rows,base)
  print('With the extra tangent direction',len(base))
assert len(base)==42
k,rows=local(4,(0,0,0,0,1),6)
assert k==35
extend(rows,base)
print('Order-six local length',k)
print('Total independent functionals',len(base))
assert len(base)==59
