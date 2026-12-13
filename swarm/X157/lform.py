from disk import Disk
r=Disk('L',4,'R M Z U q m J a0 B eta Xi V A')
r.run()
w,n,m,I,P,e,H,x,y,f,g,d3,C22,C13,C04,d,S1,a0,B,eta,Xi,V,A=r.get('K r m I P e R p0 t0 f2 f3 H31 H22 H13 H04 a M a0 B eta Xi V A')
def D(z,h=1):
    for _ in range(h):z=r.D(z)
    return z
def F(v):return r.red(v)
def eval0(z):return r.sub(z,h=1,d=0,s=-m)
r.der.update(m=1+2*n*y)
Q=eval0(r.rows[2,1]); C=eval0(r.rows[3,2]); R=eval0(r.rows[3,1])
r.der['f2']=eval0(r.der['f2'])
fd=r.der['f2']
p0,p1,p2,p3=3*d3/4,C22/2,3*C13/4,3*C04
Phi=w*(p1+2*p2*m+p3*m*m)+p3*n
Xx=w*(p0+3*p1*m+3*p2*m*m+p3*m**3)+n*(p2+p3*m)
t=x*x+y*y
E=t+w/4
c=-w*e*m/4
S=x*D(y)-y*D(x)+(E+t)*y
a=S1+3*e*(w*m*y-x)/2
ph=Phi+e*(2*w*y+w*(2*I+P/2-r.one/2)-I**2+t)/4
S2=F(ph-3*e*D(w*m*y-x)/2)
assert not F(C+4*(D(S,2)-S2)+2*I*D(Q)+(2*y*D(Q)-(2*x*y-D(y))*Q)/3)
G=2*E*E-2*I*I*E+w*w/16-(D(x)-2*y*y)**2-(D(y)+2*x*y)**2-2*I*S
T=F(R/8-Xx+D(n*G-(2*I-P)*y)-2*n*y*D(S)+n*D(Q,2)/6)
if __name__=='__main__':
    print('diff',len(T),T)
    print('f2',fd)
    print('Q',Q)
    for j in range(1,4):
        z=eval0(r.rows[4,j]);print(j,len(z))
diff=F(T-3*n*x*D(Q)/4-(n*(I*y-x*x)-P/8+11*r.one/48)*Q)
if __name__=='__main__':print('rest',diff)
