"""Laurent-coefficient implementation of the audited normalized recurrence.

CLI: audit_laurent_generate.py [epsilon_max=1] [order_max=4] [nmode=2]
Use U=eta*u_old,V=eta*v_old,Y=eta^2*Y_old and y=eta^4.
The metric becomes diag(1,1/y,1), while the Jacobian is unchanged.
Original pressure coefficients satisfy P_old=eta^2*p and P2_old=eta^4*Q.
Python locals P and P2 below denote the normalized symbols p and Q,
respectively, so P=P_old/eta^2 and P2=P2_old/eta^4 in this implementation.
All writes stay in swarm/X30/runs/audit_laurent*. No run at import.
This computes conditions, not an inconsistency or existence certificate.
"""
import sys,pickle,time,json,gzip
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ_I
R,y,nu,P,w,b20,b2c,b31,b33,b40,b42,b44,J,P2,K4,k2,T2=ring('y,nu,p,w,c20,c2c,c31,c33,c40,c42,c44,J,Q,K,k2,T',QQ_I)
# Only y and nu occur in denominators. Sparse Laurent exponent vectors make
# those inverses exact without a polynomial gcd after every field operation.
iy=R.from_dict({(-1,)+(0,)*15:QQ_I.one})
inu=R.from_dict({(0,-1)+(0,)*14:QQ_I.one})
assert y*iy==R.one and nu*inu==R.one
eta=sp.Integer(1)
j=R(nu)*J
I4=nu*iy*K4
EMAX=int(sys.argv[1]) if len(sys.argv)>1 else 1
ORDER_MAX=int(sys.argv[2]) if len(sys.argv)>2 else 4
assert EMAX in (1,2) and ORDER_MAX in (2,3,4)
nmode=int(sys.argv[3]) if len(sys.argv)>3 else 2
# key = (u degree,v degree,phi Fourier multiplier,epsilon degree)
def const(c):
 c=R(c)
 return {} if not c else {(0,0,0,0):c}
def add(*aa):
 out={}
 for a in aa:
  for k,c in a.items():out[k]=out.get(k,R.zero)+c
 return {k:c for k,c in out.items() if c}
def scale(a,c):
 c=R(c)
 return {k:v*c for k,v in a.items() if v*c}
def mul(a,b):
 out={}
 for ka,ca in a.items():
  for kb,cb in b.items():
   kk=tuple(x+y for x,y in zip(ka,kb))
   if kk[3]>EMAX or kk[0]+kk[1]>5:continue
   out[kk]=out.get(kk,R.zero)+ca*cb
 return {k:c for k,c in out.items() if c}
def powr(a,k):
 o=const(1)
 for _ in range(k):o=mul(o,a)
 return o
def deriv(a,axis):
 out={}
 for k,c in a.items():
  if axis in (0,1):
   if not k[axis]:continue
   kk=list(k);kk[axis]-=1;out[tuple(kk)]=c*k[axis]
  else:
   if k[2]:out[k]=c*R(sp.I*nmode*k[2])
 return out
u= {(1,0,0,0):R.one};v={(0,1,0,0):R.one};one=const(1);zero={}
q=add(powr(u,2),powr(v,2))
def T(a):return add(scale(mul(v,deriv(a,0)),-1),mul(u,deriv(a,1)))
def integ_v(a):return {(i,k+1,m,e):c*R(sp.Rational(1,k+1)) for (i,k,m,e),c in a.items()}
def degree(a,n):return {k:c for k,c in a.items() if k[0]+k[1]==n}
def uvcoeff(a,i,k):return {(0,0,m,e):c for (ii,kk,m,e),c in a.items() if ii==i and kk==k}
def trig(k,ep,sine=False):
 return {(0,0,k,ep):R(-sp.I/2 if sine else sp.Rational(1,2)),(0,0,-k,ep):R(sp.I/2 if sine else sp.Rational(1,2))}
def invunit(a):
 h=add(a,scale(one,-1));o=one
 for k in range(1,EMAX+1):o=add(o,scale(powr(h,k),(-1)**k))
 return o
def divq(a):
 out={};rem=dict(a)
 while any(k[0]>=2 for k in rem):
  key=max((k for k in rem if k[0]>=2),key=lambda k:k[0]);c=rem.pop(key);i,l,m,e=key
  kk=(i-2,l,m,e);out[kk]=out.get(kk,R.zero)+c
  rr=(i-2,l+2,m,e);rem[rr]=rem.get(rr,R.zero)-c
  if not rem[rr]:del rem[rr]
 assert not rem,('nondivisible',rem)
 return {k:c for k,c in out.items() if c}
def vecadd(*aa):return tuple(add(*(a[i] for a in aa)) for i in range(3))
def vecscale(a,s):return tuple(mul(c,s) for c in a)
def vecT(a):return tuple(T(c) for c in a)
def dot(a,b):return add(mul(a[0],b[0]),scale(mul(a[1],b[1]),iy),mul(a[2],b[2]))
def detdot(a,b):return add(*(mul(c,d) for c,d in zip(a,b)))
def cross(a,b):return (add(mul(a[1],b[2]),scale(mul(a[2],b[1]),-1)),add(mul(a[2],b[0]),scale(mul(a[0],b[2]),-1)),add(mul(a[0],b[1]),scale(mul(a[1],b[0]),-1)))
kappa=add(one,trig(1,1),scale(trig(2,2),k2)) if EMAX==2 else add(one,trig(1,1))
tau=add(scale(trig(1,1),R(nu)*w),scale(trig(2,2),R(nu)*T2)) if EMAX==2 else scale(trig(1,1),R(nu)*w)
invk=invunit(kappa);a=scale(invk,eta);d=scale(kappa,1/eta)
s1=2*R(nu)*(R(y)-1-w)/nmode
s2=(R(nu)*(3-7*R(y)+s1*s1)/2+2*R(nu)*w+2*R(nu*(y-1))*k2-2*R(nu)*T2)/(2*nmode)
sigma=add(scale(trig(1,1,True),s1),scale(trig(2,2,True),s2)) if EMAX==2 else scale(trig(1,1,True),s1)
b=mul(d,sigma)
I2=nu*(1+y)*iy/2
G2=-nu*I2-P/2
G4=-nu*I4-j*I2/2-P*(3*eta**2/2-2*b20-P/2)/4-P2/4
H2=-P/2;H4=G4+nu*I4+j*I2
bb={0:one,1:scale(u,eta),2:add(scale(q,b20),scale(add(powr(u,2),scale(powr(v,2),-1)),b2c)),3:add(scale(mul(u,q),b31),scale(add(powr(u,3),scale(mul(u,powr(v,2)),-3)),b33)),4:add(scale(powr(q,2),b40),scale(mul(add(powr(u,2),scale(powr(v,2),-1)),q),b42),scale(add(powr(u,4),scale(mul(powr(u,2),powr(v,2)),-6),powr(v,4)),b44))}
Q={0:one}
# inverse-square coefficients via the finite geometric/binomial sum.
Bminus=add(*(bb[k] for k in range(1,5)))
QQ=one
for k in range(1,5):QQ=add(QQ,scale(powr(Bminus,k),(-1)**k*(k+1)))
for k in range(1,5):Q[k]=degree(QQ,k)
S={k:add(Q[k],scale(mul(q,Q.get(k-2,zero)),H2),scale(mul(powr(q,2),Q.get(k-4,zero)),H4)) for k in range(5)}
GS={k:add(S[k],scale(mul(q,S.get(k-2,zero)),G2),scale(mul(powr(q,2),S.get(k-4,zero)),G4)) for k in range(5)}
IS={k:add(scale(mul(q,S.get(k-2,zero)),I2),scale(mul(powr(q,2),S.get(k-4,zero)),I4)) for k in range(6)}
beta={0:zero,1:scale(v,-2*P*eta*inu),2:scale(mul(u,v),2*P*inu*(3*eta**2/4-b2c))}
be3rhs=add(scale(S[3],P*inu),scale(mul(q,S[1]),P2*inu),scale(mul(q,T(beta[1])),-j*inu))
c30=uvcoeff(be3rhs,3,0);c12=uvcoeff(be3rhs,1,2)
beta[3]=add(mul(c30,mul(powr(u,2),v)),scale(mul(add(c12,scale(c30,2)),powr(v,3)),sp.Rational(1,3)))
assert T(beta[3])==be3rhs
BS={k:add(*(mul(beta[l],S[k-l]) for l in range(k+1))) for k in range(4)}
V={0:(zero,zero,zero),1:(mul(a,u),add(mul(b,u),mul(d,v)),zero)}
def F(w):return (add(deriv(w[0],2),scale(mul(tau,w[1]),-iy),mul(kappa,w[2])),add(deriv(w[1],2),mul(tau,w[0])),add(deriv(w[2],2),scale(mul(kappa,w[0]),-1)))
def D(k):
 out=vecadd(F(V[k]),vecscale(vecT(V[k]),const(nu)))
 if k>=3:out=vecadd(out,vecscale(vecT(V[k-2]),scale(q,j)))
 return out
def terminal(N):
 K=zero
 for A in range(1,N):
  B=N-A;da=D(A)
  K=add(K,scale(dot(da,vecT(V[B])),A),scale(dot(vecT(da),V[B]),-B))
 return add(scale(divq(K),sp.Rational(1,N)),scale(divq(IS[N]),-1),scale(T(BS[N-2]),sp.Rational(1,N)))
constraints=[];start=time.time()
for nn in range(2,ORDER_MAX+1):
 Z=scale(add(mul(q,BS[nn-2]),*(scale(dot(D(nn-k),V[k]),-k) for k in range(1,nn))),sp.Rational(1,nn))
 rhs=add(scale(deriv(Z,2),2),scale(T(Z),nu),*(dot(D(k),F(V[nn-k])) for k in range(1,nn)),scale(GS[nn],-1))
 if nn>=4:rhs=add(rhs,scale(mul(q,T(V[nn-2][2])),j))
 X=scale(mul(invk,rhs),sp.Rational(1,2))
 # Homogeneity: degree(det(d_u V_i,d_v V_j,F_k))=i+j+k-2.
 # Form only the needed nn-1 coefficient, avoiding large products which
 # would be discarded by the final homogeneous-degree projection.
 VU={i:tuple(deriv(c,0) for c in V[i]) for i in range(1,nn)}
 VV={i:tuple(deriv(c,1) for c in V[i]) for i in range(1,nn)}
 VF={0:(zero,zero,one),**{i:F(V[i]) for i in range(1,nn)}}
 Jlow=add(*(detdot(VU[i],cross(VV[jj],VF[kk]))
            for i in range(1,nn) for jj in range(1,nn)
            for kk in range(nn) if i+jj+kk==nn+1))
 H=add(S[nn-1],scale(Jlow,-1),scale(mul(d,deriv(X,0)),-1),mul(b,deriv(X,1)))
 Y=mul(d,integ_v(H))
 V[nn]=(X,Y,Z)
 RN=terminal(nn+1)
 c1=uvcoeff(RN,nn-2,1)
 fn=scale(mul(a,c1),sp.Rational(nn+1,nn*(nn-1))*y*inu)
 V[nn]=vecadd(V[nn],(zero,mul(fn,powr(u,nn)),zero))
 RN=terminal(nn+1)
 assert not uvcoeff(RN,nn-2,1)
 constraints.append((nn,RN))
 print('order',nn,'time',time.time()-start,'terms',[len(x) for x in V[nn]],'residual',len(RN),flush=True)
 for key,c in sorted(RN.items()):
  i,l,m,e=key
  if (e==0 and m==0) or (e==1 and m==1):
   expr=c.as_expr()
   txt=str(expr)
   print('equation',nn,key,txt if len(txt)<1000 else 'expression length '+str(len(txt)),flush=True)
 path='swarm/X30/runs/audit_laurent_mode%d_e%d_n%d'%(nmode,EMAX,nn)
 data={'y':y.as_expr(),'nu':nu.as_expr(),'p':P.as_expr(),
       'constraints':[(n,{k:c.as_expr() for k,c in rr.items()}) for n,rr in constraints]}
 blob=gzip.compress(pickle.dumps(data),mtime=0)
 assert len(blob)<2000000,('checkpoint exceeds protocol size',len(blob))
 with open(path+'.pkl.gz','wb') as fp:fp.write(blob)
 print('saved',path,'bytes',len(blob),flush=True)
 textdata={key:str(data[key]) for key in ('y','nu','p')}
 textdata['constraints']=[{'order':n,'rows':[{'key':list(k),'coefficient':str(c)} for k,c in sorted(rr.items())]} for n,rr in data['constraints']]
 encoded=gzip.compress(json.dumps(textdata,indent=2).encode(),mtime=0)
 assert len(encoded)<2000000,('JSON checkpoint exceeds protocol size',len(encoded))
 with open(path+'.json.gz','wb') as fp:fp.write(encoded)
