"""Exact time-pole checks on the unsolved L rows of disk.py."""
import sympy as s
from disk import Disk
from math import factorial

def scaled(r,p,weights,d,n,env):
    # weighted coefficient d-n,...,d on arbitrary time jets, scaled by
    # (formal parameter)^d, so n additional orders have positive powers.
    T=s.Symbol('q')
    terms=[]
    used=set()
    for mon,a in r.sub(p,h=1,d=0).to_dict().items():
        m={k:int(j) for k,j in zip(r.names,mon) if j}
        degree=sum(weights.get(k,0)*j for k,j in m.items())
        assert degree<=d,(degree,d,m)
        if degree<d-n:continue
        if degree==d:used.update(m)
        term=s.Rational(str(a))*T**(d-degree)
        for k,j in m.items():
            term*=env.get(k,s.Symbol(k))**j
        terms.append(term)
    z=s.expand(sum(terms))
    return sum(z.coeff(T,j)*T**j for j in range(n+1)),used

def same(a,b):
    diff=s.cancel(a-b)
    assert diff==0,diff

def energy(r):
    w,n,h,I,P,e,x,y,H22,H13,v,m=r.get("K r h I P e p0 t0 H22 H13 H04 m")
    def raw(z):return r.sub(z,s=-m,h=1,d=0)
    D=r.D
    r.der['m']=1+2*n*y
    Q=raw(r.rows[2,1])
    R=raw(r.rows[3,2])
    G=x*x+y*y
    E=G+w/4
    S=x*D(y)-y*D(x)+(E+G)*y
    a=D(S)+3*e*(w*m*y-x)/2
    phi=w*(H22/2+3*H13*m/2+3*v*m*m)+3*v*n+e*(2*w*y+w*(2*I+P/2-r.one/2)-I**2+G)/4
    assert not r.red(Q-4*D(E)-2*w*e*m)
    assert not r.red(R+4*(D(a)-phi)+2*I*D(Q)+(2*y*D(Q)-(2*x*y-D(y))*Q)/3)
    print("free R21, R32 identities OK")

def main():
    r=Disk('L',4,'m')
    r.run()
    energy(r)
    q,c,W,Y,M,F,e,v,u=s.symbols('q c W Y M F e v u')
    # Time at infinity, w,y order 2, m order 1.
    wt=dict(K=2,r=-2,s=1,f2=3)
    env=dict(K=W,r=1/W,s=-M,f2=F,e=e,H04=v)
    for j in range(10):
        wt['p'+str(j)]=-1-j
        wt['t'+str(j)]=2-j
        env['p'+str(j)]=(-1)**j*factorial(j)
        env['t'+str(j)]=Y*(1 if j==0 else 2 if j<=2 else 0)
    fd=scaled(r,r.der['f2'],wt,2,0,env)[0]
    row=scaled(r,r.rows[3,1],wt,5,0,env)[0]
    same(fd,8*Y**3/W**2-3*e*M**2/2)
    same(row/8,-3*W*F*e/4+3*M**3*W*v+4*e*M*Y**2+36*Y**4/W)
    print("infinite time f' and R31",fd,row)
    v0=-e*(2*W*Y+Y**2)/(12*W*M**2)
    def ratios(p):
        return s.factor(p.subs(W,Y/u).subs(Y,-e*M/(8*u)).subs(M,1+2*u))
    z=ratios((row/8).subs(F,fd/3).subs(v,v0))
    same(ratios(v0),e**2*(u+2)/(96*u*(2*u+1)))
    same(z,-e**3*(2*u+1)**2*(38*u**2+19*u+2)/(256*u**3))
    print('v, R31/8 after substitution',ratios(v0),z)
    # Time at zero, w order 2, torsion bounded.
    wt=dict(K=2,r=-2)
    env=dict(K=-4*(1+c*q),r=-(1-c*q)/4,s=-M-q,e=e,f2=F,H04=v)
    for j in range(10):
        wt['p'+str(j)]=j+1
        wt['t'+str(j)]=j
        env['p'+str(j)]=-(-1)**j*factorial(j)+(c*q/2 if j==0 else 0)
        env['t'+str(j)]=Y if j==0 else 0
    residual={}
    for tag,p,d,n in [("f'",r.der['f2'],0,0),('R31',r.rows[3,1],3,1),('R43',r.rows[4,3],7,1)]:
        top,used=scaled(r,p,wt,d,n,env)
        print('at time zero',tag,top,sorted(used))
        if n:
            assert used <= {'K','r','P','p0','p1','p2','p3','p4','p5'}
            same(top.subs(q,0),0)
            residual[tag]=top.coeff(q,1)
    combo=residual['R43']+2*residual['R31']
    same(combo,32*(c-16*M*e)/3)
    same(combo.subs(c,M*e),-160*M*e)
    print('finite time test',combo,'OK')
if __name__=='__main__':main()
