"""Exact Laurent/Fourier tower on a restricted self-similar planar family.
No sampled angular grid and no floating arithmetic. A separate geometry check
is required before treating the resulting compatibility equations as evidence.
"""
import sys,json,time,os
from fractions import Fraction as Q
sys.path.insert(0,'swarm/X1')
from interval_tower import harmonic_inverse
from exact_tower import harms
from sympy.polys.domains import QQ_I

# Laurent monomials in t, exp(i z), g, h, P, k, j.
NV=9;MON0=(0,)*NV;I=QQ_I.imag_unit
class L:
 def __init__(self,d=None):self.d={m:c for m,c in (d or {}).items() if c}
 @staticmethod
 def scalar(a):
  if isinstance(a,L):return a
  if isinstance(a,Q):a=QQ_I.convert(a.numerator)/a.denominator
  else:a=QQ_I.convert(a)
  return L({MON0:a})
 def __add__(a,b):
  b=L.scalar(b);d=a.d.copy()
  for m,c in b.d.items():d[m]=d.get(m,QQ_I.zero)+c
  return L(d)
 __radd__=__add__
 def __neg__(a):return L({m:-c for m,c in a.d.items()})
 def __sub__(a,b):return a+-L.scalar(b)
 def __rsub__(a,b):return L.scalar(b)+-a
 def __mul__(a,b):
  b=L.scalar(b);d={}
  for m,c in a.d.items():
   for n,e in b.d.items():
    key=tuple(v+w for v,w in zip(m,n));d[key]=d.get(key,QQ_I.zero)+c*e
  return L(d)
 __rmul__=__mul__
 def __truediv__(a,b):
  b=L.scalar(b);assert len(b.d)==1,('nonmonomial division',len(b.d))
  (m,c),=b.d.items();return a*L({tuple(-x for x in m):1/c})
 def __rtruediv__(a,b):return L.scalar(b)/a
 def ds(a):
  d={}
  for m,c in a.d.items():
   if m[0]:n=list(m);n[0]-=1;d[tuple(n)]=m[0]*c
  return L(d)
 def dz(a):return L({m:m[1]*I*c for m,c in a.d.items() if m[1]})
 def iz(a):return L({m:c/(m[1]*I) for m,c in a.d.items() if m[1]})
 def mean(a):return L({m:c for m,c in a.d.items() if m[1]==0})
 def coeff(a,z):
  return L({tuple(0 if q==1 else v for q,v in enumerate(m)):c for m,c in a.d.items() if m[1]==z})
 def hcoef(a,k,typ):
  if k==0:return a.mean()
  return a.coeff(k)+a.coeff(-k) if typ=='c' else I*(a.coeff(k)-a.coeff(-k))
 def to_json(a):return [[list(m),str(c)] for m,c in sorted(a.d.items())]

def var(i,n=1):e=list(MON0);e[i]=n;return L({tuple(e):QQ_I.one})
def co(k):return (var(1,k)+var(1,-k))/2 if k else L.scalar(1)
def si(k):return (var(1,k)-var(1,-k))/(2*I)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
Z=L.scalar(0);t=var(0);g=var(2);h=var(3);P=var(4);kap=var(5);j=var(6)
sig=1/t;A=t/kap;beta=-j*kap;sk=sig*kap

def dth(v):return [v[0].ds()-sk*v[1],v[1].ds()+sk*v[0],v[2].ds()]
def vz(v):return [a.dz() for a in v]
def jac(n,X,Xt,Xz):return sum((a+1)*dot(X[a+1],cross(Xt[b],Xz[n-a-b])) for a in range(n) for b in range(n-a) if n-a-b>=1)
def nonmean(a):return a-a.mean()
def qmean(m,X,Xt):
 E=sum(dot(Xt[a],Xt[m+1-a]) for a in range(m+2)).mean()
 G=sum(a*dot(X[a],Xt[m+1-a]) for a in range(1,m+2)).mean()
 return -(m+1)*E+G.ds()-(P if m==1 else 0)
X=[None,[t*co(1),A*co(1),beta*si(1)]];Xt=[[sig,Z,Z],dth(X[1])];Xz=[None,vz(X[1])];start=time.monotonic()
N=3;gpow=int(os.environ.get("X14_G2_POWER","2"));hpow=int(os.environ.get("X14_G4_POWER","4"))
for n in range(2,N+1):
 Ln=sum(dot(Xt[a],Xz[n-a]) for a in range(1,n))
 Cn=var(7)*si(2) if n==2 else Z
 T=nonmean((Cn-Ln)/sig).iz()
 if n==2:T=T+g*t*t+h*t+var(8)
 if n==4:T=T+h*var(0,hpow)
 xn=[T,Z,Z];xt=dth(xn)
 E=sum(dot(xt if a==n else Xt[a],xt if n-a==n else Xt[n-a]) for a in range(n+1))
 pn=nonmean(E)/(2*sig*sig*kap)
 if n%2==0:
  xn=[T,pn,Z];xt=dth(xn);pn=pn-qmean(n-1,X+[xn],Xt+[xt])/(2*n*sig*sig*kap)
 xn=[T,pn,Z];xt=dth(xn);xz=vz(xn);Jr=jac(n,X+[xn],Xt+[xt],Xz+[xz])
 inv,dom,cod=harmonic_inverse(n)
 yc=[Jr.hcoef(*hh)/(sig*A) for hh in cod]
 pb=sum(sum(Q(inv[i][q])*yc[q] for q in range(len(cod)))*(co(k) if typ=='c' else si(k)) for i,(k,typ) in enumerate(dom))
 xn=[T,pn,pb];X.append(xn);Xt.append(dth(xn));Xz.append(vz(xn))
 print('ORDER',n,'terms',[len(a.d) for a in xn],'seconds',round(time.monotonic()-start,2),flush=True)
 # Checks of eliminated equations: E_z=0, c_s=0, J=j1*r, mean force.
 Ec=sum(dot(Xt[a],Xt[n-a]) for a in range(n+1))
 Cc=sum(dot(Xt[a],Xz[n-a]) for a in range(n))
 assert not nonmean(Ec).d,('E',n)
 assert not (Cc-Cn).d,('C',n)
 assert not jac(n,X,Xt,Xz).d,('J',n)
 if n%2==0:assert not qmean(n-1,X,Xt).d,('Q',n)
results={}
for n in range(2,N+2):
 phi=sum(m*dot(X[m],Xt[n-m]).dz()-n*dot(Xt[m],Xz[n-m]) for m in range(1,n)).ds()
 results[f'phi{n}']=phi.to_json()
 print('PHI',n,'terms',len(phi.d),'theta_powers',sorted(set(m[0] for m in phi.d)),flush=True)
 # Give polynomial compatibility equations grouped by t and Fourier powers.
 eqs={}
 for m,c in phi.d.items():
  key=str(m[:2]);eqs.setdefault(key,[]).append([list(m[2:]),str(c)])
 results[f'equations{n}']=eqs
json.dump(results,open('swarm/X14/runs/circular_leading.json','w'),indent=2)
print('COMPLETE',round(time.monotonic()-start,2),flush=True)
# The t^2 sine-two coefficient of d_s Phi4 has no h, c2 or constant
# homogeneous perturbation: compare it exactly with the baseline.
import sympy as sym
kk,pp,gg=sym.symbols('k P g');expr=0
for m,cc in phi.d.items():
 if m[0]==2 and m[1]==2:
  assert m[3]==m[7]==m[8]==0
  assert m[6]==0
  expr+=2*sym.I*sym.sympify(str(cc))*kk**m[5]*pp**m[4]*gg**m[2]
GG=(4*pp*kk**4-2*pp*kk**2-3*kk**2-3)/(12*kk**2)
expr=sym.factor(expr.subs(gg,GG))
assert sym.simplify(expr+3*pp*(kk*kk+1)/(kk*kk))==0
print('EXACT LEADING TERM',expr,flush=True)
