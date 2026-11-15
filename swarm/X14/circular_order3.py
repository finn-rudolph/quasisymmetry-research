"""Exact Phi3/Phi4 with ALL Phi3 solutions on sigma=1/t, kappa=k.
Work in a rational function field with H standing for atan(t/(j*k^2));
D(H)=j*k^2/(t^2+j^2*k^4). This may be expensive, so output is incremental.
"""
import sys,json,time,os
sys.path.insert(0,'swarm/X1')
from sympy.polys.fields import field
from sympy.polys.domains import QQ_I
from interval_tower import harmonic_inverse
from fractions import Fraction
symbols='t,k,j,P,A,C,c,H'
R,t,k,j,P,A,C,c,H=field(symbols,QQ_I)
if os.environ.get('X14_UNIT_CIRCLE','0')=='1':k=R.one;j=R.one
I=R(QQ_I.imag_unit);zero=R.zero;one=R.one
w=t*t+j*j*k**4;a=j*k*k

def pd(v,idx):return v.new(v.numer.diff(idx)*v.denom-v.numer*v.denom.diff(idx),v.denom**2)
def der(v):return pd(v,0)+pd(v,7)*a/w
class F:
 def __init__(self,d=None):self.d={m:v for m,v in (d or {}).items() if v}
 @staticmethod
 def scalar(v):return v if isinstance(v,F) else F({0:R(v)})
 def __add__(a,b):
  b=F.scalar(b);d=a.d.copy()
  for m,v in b.d.items():d[m]=d.get(m,zero)+v
  return F(d)
 __radd__=__add__
 def __neg__(a):return F({m:-v for m,v in a.d.items()})
 def __sub__(a,b):return a+-F.scalar(b)
 def __rsub__(a,b):return F.scalar(b)+-a
 def __mul__(a,b):
  b=F.scalar(b);d={}
  for m,v in a.d.items():
   for n,q in b.d.items():d[m+n]=d.get(m+n,zero)+v*q
  return F(d)
 __rmul__=__mul__
 def __truediv__(a,b):return a*(1/R(b))
 def ds(a):return F({m:der(v) for m,v in a.d.items()})
 def dz(a):return F({m:m*I*v for m,v in a.d.items() if m})
 def iz(a):return F({m:v/(m*I) for m,v in a.d.items() if m})
 def mean(a):return a.d.get(0,zero)
 def hcoef(a,m,typ):
  if m==0:return a.mean()
  return a.d.get(m,zero)+a.d.get(-m,zero) if typ=='c' else I*(a.d.get(m,zero)-a.d.get(-m,zero))

def co(n):return F({n:one/2,-n:one/2}) if n else F.scalar(1)
def si(n):return F({n:1/(2*I),-n:-1/(2*I)})
def dot(a,b):return sum(v*q for v,q in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
sig=1/t;kap=k;sk=k/t;AA=t/k;beta=-j*k;Z=F()
def dth(v):return [v[0].ds()-v[1]*sk,v[1].ds()+v[0]*sk,v[2].ds()]
def vz(v):return [q.dz() for q in v]
def jac(n,X,Xt,Xz):return sum((u+1)*dot(X[u+1],cross(Xt[v],Xz[n-u-v])) for u in range(n) for v in range(n-u) if n-u-v>=1)
def nonmean(f):return f-f.mean()
def qmean(n,X,Xt):
 E=sum(dot(Xt[u],Xt[n+1-u]) for u in range(n+2)).mean()
 G=sum(u*dot(X[u],Xt[n+1-u]) for u in range(1,n+2)).mean()
 return -(n+1)*E+der(G)-P
G=(4*P*k**4-2*P*k*k-3*k*k-3)/(12*k*k)
g2=G*t*t+A*t+C*(-one/2+(a/(2*t)+t/(2*a))*H)
print('START',symbols,'unit',os.environ.get('X14_UNIT_CIRCLE','0'),flush=True)
X=[None,[co(1)*t,co(1)*AA,si(1)*beta]];Xt=[[F.scalar(sig),Z,Z],dth(X[1])];Xz=[None,vz(X[1])];start=time.monotonic()
for n in [2,3]:
 Ln=sum(dot(Xt[u],Xz[n-u]) for u in range(1,n))
 T=((si(2)*c if n==2 else Z)-nonmean(Ln))/sig;T=T.iz()
 if n==2:T=T+g2
 xn=[T,Z,Z];xt=dth(xn)
 E=sum(dot(xt if u==n else Xt[u],xt if n-u==n else Xt[n-u]) for u in range(n+1))
 pn=nonmean(E)/(2*sig*sig*kap)
 if n==2:
  xn=[T,pn,Z];xt=dth(xn);pn=pn-qmean(n-1,X+[xn],Xt+[xt])/(2*n*sig*sig*kap)
 xn=[T,pn,Z];xt=dth(xn);xz=vz(xn);Jr=jac(n,X+[xn],Xt+[xt],Xz+[xz])
 inv,dom,cod=harmonic_inverse(n);yc=[Jr.hcoef(*hh)/(sig*AA) for hh in cod]
 pb=F()
 for i,(m,typ) in enumerate(dom):
  v=sum(R(QQ_I.convert(q.numerator)/q.denominator)*yc[u] for u,q in enumerate(inv[i][:len(cod)]))
  pb=pb+(co(m) if typ=='c' else si(m))*v
 xn=[T,pn,pb];X.append(xn);Xt.append(dth(xn));Xz.append(vz(xn))
 print('BUILT',n,'seconds',round(time.monotonic()-start,2),flush=True)
 Ec=sum(dot(Xt[u],Xt[n-u]) for u in range(n+1));Cc=sum(dot(Xt[u],Xz[n-u]) for u in range(n))
 assert not nonmean(Ec).d
 assert not (Cc-(si(2)*c if n==2 else Z)).d
 assert not jac(n,X,Xt,Xz).d
 if n==2:assert not qmean(n-1,X,Xt)
 print('CONSTRUCTION CHECKS PASS',n,flush=True)
 results={}
 for q in range(3,n+2):
  phi=sum(u*dot(X[u],Xt[q-u]).dz()-q*dot(Xt[u],Xz[q-u]) for u in range(1,q)).ds()
  results[str(q)]={str(m):str(v.as_expr()) for m,v in phi.d.items()}
  print('PHI',q,'nonzero harmonics',list(phi.d),'seconds',round(time.monotonic()-start,2),flush=True)
 json.dump(results,open('swarm/X14/runs/circular_order3'+('_unit' if os.environ.get('X14_UNIT_CIRCLE','0')=='1' else '')+'.json','w'),indent=2)
print('COMPLETE',round(time.monotonic()-start,2),flush=True)
