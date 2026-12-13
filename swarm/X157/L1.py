from disk import Disk
r=Disk('L',3,'R M S U q')
r.run()
K,h,s,e,I,P,t,p,p1,t1,p2,t2,p3,t3,f2,a,b,c,d,w,u=r.get('K h s e I P t0 p0 p1 t1 p2 t2 p3 t3 f2 a H04 H13 H22 H31 r')
def D(x,m=1):
    for i in range(m):x=r.D(x)
    return x
def A(v):return r.sub(v,d=0)
G=p*p+t*t
E=G+K/4
Q=A(r.rows[2,1])
assert Q==4*D(E)-2*K*e*s
S=2*(t*p1-p*t1)-(4*E-K/2)*t
def red(v):
    return r.red(v)
def div(v,*rows):
    for a in rows:v=red(divmod(v,a)[1])
    return v
def view(v):
    return r.red(divmod(r.red(v),Q)[1])
R=A(r.rows[3,1]);C=A(r.rows[3,2])
a1=red(R+4*u*D(Q,2)/3)
b1=red(C-2*D(S,2)+2*I*D(Q))
print('1',a1)
print('2',b1)
b2=red(b1+(2*t*D(Q)-(2*p*t-t1)*Q)/3)
print('C',b2)
F=p1*p1+t1*t1
a2=red(K*a1/8-3*p*D(Q)/4+(3*t+I)*D(S)-D(F)-2*p*F)
print('R',a2)
Rr,M,Xx,U,q=r.get('R M S U q')
def off(v):return r.sub(v,e=0)
r.der.update(R=M,M=Xx)
def nh(v):
    d1=Rr*t-K/4
    z1=-Rr*p
    d2=M*t+Rr*z1-K*p/2
    z2=-M*p-Rr*d1
    return r.sub(v,p1=d1,t1=z1,p2=d2,t2=z2)
v=nh(off(a2+D(F)+2*p*F-(3*t+I)*D(S)))
print('e=0',v)
print('coefficient M',r.diff(v,'M'))
b3=red(v-K*u*G*(Rr-3*t-I)*(M+2*p*Rr)*2)
print('bal',b3)
