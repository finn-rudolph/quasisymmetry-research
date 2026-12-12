"""Majorants for ordinary and regular-singular power series steps."""
from flint import arb, acb
from pole import check

def majorant(coefficients,X,U,e,h,N,mm):
    h=abs(h).upper()
    radius=(4*h).upper()
    pad=arb(0,radius)
    def bound(z,w,depth):
        square=acb(z.real+arb(0,w),z.imag+arb(0,w))
        m={ij:abs(v).upper() for ij,v in coefficients(square,U,e).items()}
        if all(v.is_finite() for v in m.values()) or depth==0:
            return m
        smaller=[bound(z+acb(i*w/2,j*w/2),w/2,depth-1) for i in (-1,1) for j in (-1,1)]
        for g in smaller:
            check(all(v.is_finite() for v in g.values()),"finite bound on sub-box")
        return {ij:max(g[ij] for g in smaller) for ij in m}
    M=bound(acb(X),radius,5)
    powers=[h**i for i in range(N+1)]
    T={}
    for ij,values in mm.items():
        q=abs(M[ij]).upper()
        check(q.is_finite(),("disk bound",X.str(5),radius.str(4),ij))
        b=[arb(0)]*(N+1)
        b[N]=q*arb(4)**(1-N)/3
        for i in reversed(range(N)):
            b[i]=(b[i+1]+powers[i]*abs(values[i])).upper()
        T[ij]=b
    return powers,T

def tail_bounds(data,Q0,Q1,N,out,endpoint):
    powers,T=data
    h=powers[1]
    K=[[arb(0)]*6 for i in range(6)]
    a=[[powers[i]*abs(out[j][i]).upper() for i in range(N)] for j in range(6)]
    zh=2*h
    if endpoint:
        diag=abs(Q1)-zh
        rhs=[zh*y[-1] for y in a]
        factor=arb(1)/N
        k=N
    else:
        u=abs(Q1)*h+zh*h
        diag=abs(Q0)-u
        rhs=[u*y[-1]+zh*h*y[-2] for y in a]
        factor=h/N
        k=N-1
    for (i,j),b in T.items():
        K[i][j]=factor*b[0]
        rhs[i]+=factor*sum(b[k-l]*a[j][l] for l in range(N))
    z=[]
    for j in (0,2,4):
        c,d=diag-K[j][j],diag-K[j+1][j+1]
        r,s=K[j][j+1],K[j+1][j]
        det=c*d-r*s
        check(c>0 and d>0 and det>0,("tail pivot",j,c,d,det))
        v=rhs[j]+sum(K[j][i]*z[i] for i in range(j))
        w=rhs[j+1]+sum(K[j+1][i]*z[i] for i in range(j))
        z.extend([((v*d+r*w)/det).upper(),((w*c+s*v)/det).upper()])
    return z
