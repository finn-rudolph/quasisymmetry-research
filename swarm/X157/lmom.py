from disk import Disk
from flint import fmpq
r=Disk('L',3,'H A U g C lam m E')
r.run()
w,n,m,h,x,y,H,A,U,I,P,e,g,C,lam,E,f,a,p0,p1,p2,p3=r.get('K r m h p0 t0 H A U I P e g C lam E f2 a H31 H22 H13 H04')
r.der.update(m=h+2*n*y,H=A,A=U,p0=(2*y-H)*y-w/4,t0=(H-2*y)*x)
q=x*x+y*y
S=q*H+w*y/2
G=g-(H+lam)*S
E=q+w/4
def D(x):return r.D(x)
def red(v):return r.red(v)
def pull(f):
    env=dict(d=0,s=-m,e=0)
    for j in ['p','t']:
        F=r.g[f'{j}0']
        for i in range(1,6):
            F=env[f'{j}{i}']=D(F)
    return r.sub(f,**env)
Q=pull(r.rows[2,1])
assert not Q
R=pull(r.rows[3,1])
T=pull(r.rows[3,2])
Phi=w*(3*m*m*p3+3*m*p2/2+p1/2)+3*n*p3
Xi=w*(3*m**3*p3+9*m*m*p2/4+3*m*p1/2+3*p0/4)+3*n*(p3*m+p2/4)
assert D(S)==red(q*A)
assert not red(T+4*D(D(S))-4*Phi)
if __name__=='__main__':
    print('R',R)
    print('R/8-Xi',red(R/8-Xi))
    F=D(n*G-C*y)-2*n*y*D(S)
    print('subtract',red(R/8-Xi-F))
    print('add',red(R/8-Xi+F))
    print('f2',pull(r.der['f2']))
