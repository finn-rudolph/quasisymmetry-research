"""Initial coefficients in chart x large vs m, centered at y ~ i x."""
from isys import *
from functools import lru_cache
g=s.symbols('g')
ii=s.I
b0=[s.Integer(0),-L/2,-L/4]
bb=[s.Integer(0),s.Integer(0),-L**2/16]
def expiso(r,v0,wt,step,**ev):
    mul={k:ev.get(k,j) for k,j in dict(env,m=4*z/(L*e),H=ii*u,A=ii*b*g,p0=1,t0=ii,K=L*g,r=1/(L*g),G=g,iG=1/g).items()}
    mul.update(ev)
    grp=r.group(v0,m=1,H=1,A=2,p0=1,t0=1)
    q=convert(r,grp.get(wt-step,r.zero),mul)
    if step>=2:
        for i in range(1,1+step//2):
            c=s.binomial(s.Rational(1,2),i)*(-g)**i
            f=r.diff(grp.get(wt-step+2*i,r.zero),'t0')
            q+=ii*c*convert(r,f,mul)
    return s.expand(q)
def syms(r):
    return {'B':(r.B,4),'C':(r.rel['C'],5),'D':(r.rel['D'],5),'b':(r.rel['b'],5)}
def sys():
    r=Reduced()
    m=syms(r)
    J=s.Matrix([expiso(r,p,k,0) for p,k in m.values()])
    E=s.Matrix([expiso(r,p,k,1) for p,k in m.values()])
    return J,E
def N(P):
    return P.applyfunc(lambda x:s.factor(s.cancel(x)))
def proj(J,F):
    return N(F-J*J[:2,:].inv()*F[:2,:])
if __name__=='__main__':
    J,B=sys()
    e0=s.Symbol('ep')
    for i,base in enumerate(b0):
        subs={u:base,b:bb[i],z:0}
        T=J.jacobian([u,b,z]).subs(subs)
        print('base',base)
        if i==2:print('minor3',s.factor(T[:3,:].det()));continue
        V=N(T.nullspace()[0])
        print('minor',s.factor(T[:2,:2].det()),'kernel',V)
        W=T[:,:2]
        subs1={u:base+V[0]*e0,b:V[1]*e0,z:e0}
        val=J.subs(subs1).applyfunc(lambda x:s.expand(x).coeff(e0,2))
        print('v2',proj(W,val))
        print('eps',proj(W,B.subs(subs)))
        print('v2 solution',N(-W[:2,:].inv()*val[:2,:]))
        print('eps solution',N(-W[:2,:].inv()*B.subs(subs)[:2,:]))
