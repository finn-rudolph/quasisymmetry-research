from isoft import *
X,t0,y0,j=s.symbols('X t0 y0 j')
def getp(r,V,k,step=0,theta=1):
    # Homogeneous scaled row, Y/X=theta
    grp=r.group(V,m=1,H=1,A=2,p0=1,t0=1)
    return s.expand(convert(r,grp.get(k-step,r.zero),dict(env,m=4/(L*e),H=ii*u,A=ii*b*g,p0=X,t0=ii*X*theta,K=L*g,r=1/(L*g),G=g,iG=1/g)))
def PX(p,n):
    return s.expand(p).coeff(X,n)
def translated(A,sgn):
    p=s.expand(A['B'].subs(u,t0+sgn))
    base=-2*t0
    piv=p.diff(b).subs({b:base,X:0}).expand()
    print('pivot',piv)
    w0=base
    for d in range(1,4):
        q0=-PX(p.subs(b,w0),d)/piv
        v0=s.cancel(q0)
        print('b',d,s.factor(v0))
        w0+=v0*X**d
    W=s.Matrix([s.expand(s.expand(A[h].subs(u,t0+sgn)).subs(b,w0)) for h in ('C','D','b')])
    return W
if __name__=='__main__':
    r=Reduced()
    M=syms(r)
    A={h:getp(r,v,k) for h,(v,k) in M.items()}
    Q={h:getp(r,v,k,1).subs({X:0,b:0}) for h,(v,k) in M.items()}
    for sign in [1,-1]:
        print('sign',sign)
        W=translated(A,sign)
        for j0 in range(5):
            terms=[]
            for d in range(j0+1):
                terms.append(N(W.applyfunc(lambda p:p.coeff(X,d+1).coeff(t0,j0-d))))
            print('degree',j0,s.Matrix.hstack(*terms))
        print('pure delta',N(s.Matrix([Q[h].subs(u,sign) for h in ('C','D','b')])))
