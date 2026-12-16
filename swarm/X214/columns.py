"""X214 internal check of X250 for both choices of j and T directly
from the four integer jet polynomials. No generated Lean data.
Run at root with SW_MEM_GB=2 swarm/sw run X214 swarm/X214/columns.py.

Use rows Q,C,M,N divided by their integer factors and by (jn)^(2,2,2,3).
Use z for base values, dz for the first variation with rate s.
From left to right the ten entries of row are the limit, its variation,
the first pure H source, the opposite first mode, then for each growing
pair its initial value, variation and next explicit source.
"""
import re
import sympy as S
def readrow(f):
 t=open("lean-pressure/QS/Data/RowLiftJet"+f+".lean").read()
 if f=="Q2": t=t.split("def jet_Q2_1 : CPoly")[0]
 else: t=t.split("def jet_"+f+"_0 : CPoly")[0]
 for ty,c,i in re.findall(r"Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)",t):
  yield (-1-int(c) if ty=="negSucc" else int(c)),int(i).to_bytes(48,"little")
def cost(m):
 return (m[0]-m[1],m[4]+sum((i-4)*m[i] for i in range(5,12))+sum((i-12)*m[i] for i in range(12,19)),sum(m[12:19]))
T,n,d,B,F,w,b20,c12,X,A,V,s = S.symbols('T n d B F w b20 c12 X A V s')
def work(j,R):
 q=S.Rational
 p=T**2
 E=B+q(1,2)-R+(1-4*R)*p
 b30=-F+16*R**2*p**2+41*R**2*p/4+R**2-15*R*p**2/2-151*R*p/12-4*R/3+7*p**2/6+11*p/3+q(1,2)+c12
 z=list(S.symbols('z0:48'))
 z[:5]=[1,1,n,1/n,j*n]
 z[25:31]=[b20,-j*B,b20+E,b30,-j*F,c12]
 z[35]=w/n;z[37]=2+2*E-2*b20-d
 dz=[S.S.Zero]*48;dz[4]=j*n*X
 y=V
 for i in range(7):
  z[5+i]=0 if i else (1-R)*(j*n)
  dz[5+i]=A*(j*n)**(i+1)*s**i
  z[12+i]=(j*n)**i*T*(-R)**i
  dz[12+i]=(j*n)**i*y
  y=(s-R)*y+(A-X)*T*(-R)**i
 cols=[]
 for f,cap,mul in zip(['Q2','C','M','N'],[2,3,2,4],[3,24,12,360]):
  norm=mul*(j*n)**(3 if f=='N' else 2)
  row=[0]*10
  for coef,m in readrow(f):
   k,_,Y=cost(m)
   l=cap-k-Y
   assert l>=0
   osc=sum(m[19:25])
   if l>3:continue
   if osc:
    assert osc==1 and sum(m[23:25])==0
    k=next(i for i in range(19,23) if m[i])
    u=(k-19)//2+1
    assert l>=u
    if l>u+1:continue
   elif l>1:continue
   a,b=coef/norm,0
   for i,v in enumerate(m):
    if v and not 19<=i<25:
     for _ in range(v):
      a,b=a*z[i],b*z[i]+a*dz[i]
   if not osc:
    if l==0:row[0]+=a;row[1]+=b
    else:row[2]+=a
   else:
    val=(j if k%2 else -1)*n**u
    if l==u:
     row[3*u+1]+=val*a
     row[3*u+2]+=val*b
     if u==1:row[3]+=(j if k%2 else 1)*n**u*a
    else:row[3*u+3]+=val*a
  cols.append(row)
 M=S.Matrix(cols).applyfunc(S.expand)
 assert M[:,4]==M[:,7]==S.zeros(4,1)
 for i in (5,8):
  assert M[:,i].subs(X,0)==S.zeros(4,1)
 mat=M[:,1].jacobian((X,A,V))

 if R!=1:
  for i in (1,2):
   src=M[:,3*i+3]+2*T/(n*(2-R))*M[:,3*i+2].diff(X)
   m=mat.subs(s,(i+1)*R-i)[:,1:].row_join(src)[:3,:]
   if R==q(1,2):
    if i==2:continue
    k=q(3,8)
    e=S.Matrix([[-2,0,1],[0,-q(1,16),0],[4,0,-5]])
    g=0
   elif R==q(2,3):
    k=[q(9,32),q(3,8)][i-1]
    g=-1
    if i==1:
     e=S.Matrix([[q(16,3),32*T/9,q(8,9)],[27*T/2,-q(70,9),25*T/12],
                 [-359,-2066*T/9,-q(213,4)]])
    else:
     e=S.Matrix([[6,20*T/3,0],[57*T/4,-q(44,3),-q(1,2)],[-387,-2528*T/6,-12*T]])
   else:
    k=[q(81,200),q(243,472)][i-1]
    g=q(1,32)
    if i==1:
     e=S.Matrix([[-q(75,32),25*T/6,q(25,24)],[-129*T/32,q(61,256),137*T/64],
                 [q(4419,2048),2615*T/256,-q(201053,51200)]])
    else:
     e=S.Matrix([[-q(177,64),1003*T/96,0],[-651*T/128,q(803,2048),-q(1,2)],
                 [q(6273,4096),20281*T/2048,-12*T]])
   m[2,:]+=(k-q(9,8))*(d-3*B)*m[0,:]
   assert (m-e).applyfunc(lambda f:S.rem(S.expand(f),T**2-g if g else T,T))==S.zeros(3,3)
  print('verified',j,R)
  return
 assert M[:,0]==S.zeros(4,1)
 v=mat.subs(s,1)
 off=M[:,3]
 src0=(M[:,2]+2*T/n*v[:,0]).applyfunc(S.factor)
 src1=(M[:,6]+2*T/n*M[:,5].diff(X)).applyfunc(S.factor)
 src2=(M[:,9]+2*T/n*M[:,8].diff(X)).applyfunc(S.factor)
 L=S.eye(4);L[2,0]=(27*B-9*d)/8;L[3,0]=-(18*B-9*d+4*w)/30
 # Check the actual columns used in IndependentClockExclusionSource.
 W=L*v[:,1:].row_join(src0*n).row_join(src1).row_join(src2)
 W[3,:]=15*W[3,:]+4*W[2,:]
 r=d-3*B
 expected=S.Matrix([
   [-4*(4*p+1)/3,8*T/3,4*T*(19*p+2*r+1)/3,q(2,3),0],
   [-T*(29*p+8)/2,13*p/2,(286*p*p+24*p+(30*p+1)*r)/4,2*T,-q(1,2)],
   [-382*p*p-78*p+1,14*T*(13*p-1),W[2,2],(103*p-4)/2,-12*T],
   [-2*(1562*p*p+393*p-5)/3,4*T*(368*p-5)/3,
    T*(15208*p*p+852*p-10+(1598*p+7)*r)/3,(413*p-5)/3,-12*T]])
 assert (W-expected).applyfunc(S.expand)==S.zeros(4,5)
 def det(src,i):return S.factor(v[:,1:].row_join(src)[[0,1,i],:].det())
 m,h=det(src2,2),det(src2,3)
 assert S.expand(m+4*T*(2*p-1)*(3*p+2))==S.expand(15*h-32*T*(4*p**2+p-1))==0
 assert S.expand(det(src1,2)-3*p*(p+1)*(2*p-1))==0
 short=S.factor(-n*(4*det(src0,2)+15*det(src0,3))/(2*T))
 for g,want in [(q(1,2),-q(1,2)),(-1,3*d-26-9*B)]:
  assert S.expand(short.subs(p,g)-want)==0,(g,short)
 for t in (S.I,-S.I):
  p2=mat.subs({T:t,d:q(26,3)+3*B})
  a2=p2.subs(s,2)
  e=p2[:,1:].diff(s).subs(s,2)*S.Matrix([2*t/3,1])
  o=off.subs({T:t,d:q(26,3)+3*B})/n
  D2=a2[:,:2].row_join(e).row_join(o)
  D2[3,:]+=8*B*D2[0,:]/5
  assert (D2-S.Matrix([[-q(20,9),2,-8*t/3,0],[-13*t/2,33*t/4,q(37,4),0],
    [148,-180,219*t,2*t],[q(3152,135),-q(356,15),1298*t/45,-4*t/15]])).applyfunc(S.expand)==S.zeros(4,4)
  assert (a2[:,1:] * S.Matrix([2*t/3,1])).applyfunc(S.expand) == S.zeros(4,1)
  assert S.expand(D2.det()+448*t/45)==0
 print('verified',j)
for j in (S.I,-S.I):
 for R in (S.S.One,S.Rational(1,2),S.Rational(2,3),S.Rational(7,16)):
  work(j,R)
