"""Exact cable construction through a finite power of epsilon.

A scalar key (d,j,k,n) means eps^d (y1+i y2)^j (y1-i y2)^k exp(i n tau/2).
In the frame of construction.md the real map is diag(1,i,i) X.
Time differentiation and d/dy2 have a removed i. No Fourier cutoff.
"""
from flint import fmpq as Q
from hashlib import sha256
import argparse

def acc(f, k, c):
    c += f.get(k, 0)
    if c:
        f[k] = c
    else:
        f.pop(k, None)

def atom(d=0, j=0, k=0, n=0, c=1):
    return {(d,j,k,n): Q(c)}

one = atom()

def plus(*fs):
    a = {}
    for f in fs:
        for k,c in f.items():
            acc(a,k,c)
    return a

def scale(c, f):
    return {k:c*v for k,v in f.items() if v and c}

def sub(f, *gs):
    return plus(f, *(scale(-1,g) for g in gs))

def mul(f, g, cap):
    a = {}
    for (d,j,k,n),c in f.items():
        for (e,u,v,m),h in g.items():
            if d+e <= cap:
                acc(a, (d+e,j+u,k+v,m+n), c*h)
    return a

def shift(f, d, cap):
    assert all(e+d >= 0 for e,j,k,n in f)
    return {(e+d,j,k,n):c for (e,j,k,n),c in f.items() if e+d<=cap}

def take(f,d):
    return {k:c for k,c in f.items() if k[0]==d}

def osc(f):
    return {k:c for k,c in f.items() if k[-1]}

def circle(f):
    a = {}
    for (d,j,k,n),c in f.items():
        acc(a,(d,max(j-k,0),max(k-j,0),n),c)
    return a

def deriv(f, sign):
    a = {}
    for (d,j,k,n),c in f.items():
        if j:
            acc(a,(d,j-1,k,n),j*c)
        if k:
            acc(a,(d,j,k-1,n),sign*k*c)
    return a

def dx(f):
    return deriv(f,1)

def dy(f):
    return deriv(f,-1)

def dt(f):
    return {k:c*k[-1]/2 for k,c in f.items() if k[-1]}

def primitive(f):
    return {k:c*2/k[-1] for k,c in f.items()}

def series(f, cap, log=False):
    assert take(f,0)==one
    p = sub(one,f)
    a = {} if log else one.copy()
    z = one
    for i in range(1,cap+1):
        z = mul(z,p,cap)
        a = plus(a,scale(Q(-1,i) if log else 1,z))
    return a

def start():
    x=plus(atom(1,1,c=Q(1,2)),atom(1,0,1,c=Q(1,2)))
    y=sub(atom(1,0,1,c=Q(1,2)),atom(1,1,c=Q(1,2)))
    c1=plus(atom(1,n=3,c=2),atom(1,n=-3,c=2))
    c2=plus(atom(1,n=-3,c=2),atom(1,n=3,c=-2),
            atom(1,n=-5,c=Q(1,2)),atom(1,n=5,c=Q(-1,2)))
    q=primitive(c1)
    p=sub(mul(dt(c2),y,2),mul(sub(dt(c1),q),x,2))
    return plus(one,x,c1), plus(y,c2), plus(q,p)

def dot(x,y,D):
    return sub(mul(x[0],y[0],D),mul(x[1],y[1],D),mul(x[2],y[2],D))

def fields(X,D):
    # All three label derivatives taken before truncating the outputs.
    a,b,c=X
    U=(sub(dt(a),c),dt(b),sub(dt(c),a))
    A=tuple(map(dx,X))
    B=tuple(map(dy,X))
    d=D+2
    jac=plus(*(mul(U[i],sub(mul(A[i-2],B[i-1],d),
                               mul(A[i-1],B[i-2],d)),d) for i in range(3)))
    J=shift(jac,-2,D)
    h=scale(-1,dot(U,U,D+1))
    ih=series(h,D)
    l1=mul(shift(dot(U,A,d),-2,D),ih,D)
    l2=scale(-1,mul(shift(dot(U,B,d),-2,D),ih,D))
    F=scale(Q(1,2),shift(series(h,D+1,True),-1,D))
    mu=sub(series(J,D,True),shift(series(h,D,True),0,D))
    return U,A,B,l1,l2,F,mu,J,h

def correct(X,j):
    U,A,B,b1,b2,F,mu,_,_=fields(X,j)
    f,g1,g2,k=[scale(-1,osc(take(h,j))) for h in (mu,b1,b2,circle(F))]
    src=sub(plus(dx(g1),dy(g2)),dt(f))
    p={(d,a+1,b+1,n):c/(4*(a+1)*(b+1)) for (d,a,b,n),c in src.items()}
    p=sub(p,circle(p))
    r=circle(sub(g1,dt(k),dx(p)))
    v=plus(p,{(d,a+int(b==0),b+int(b!=0),n):c/(a+b+1)
              for (d,a,b,n),c in r.items()})
    # Derivative of a constant boundary harmonic must use y1, not y1+i y2.
    for (d,a,b,n),c in r.items():
        if a==b==0:
            acc(v,(d,1,0,n),-c/2)
            acc(v,(d,0,1,n),c/2)
    e1=primitive(sub(g1,dx(v)))
    e2=scale(-1,primitive(plus(g2,dy(v))))
    assert sub(dx(e1),dy(e2))==f and circle(e1)==k
    assert plus(dx(v),dt(e1))==g1
    assert scale(-1,plus(dy(v),dt(e2)))==g2
    # Only leading frame columns are needed for this correction.
    # W1,W2 include their tangential terms of order eps^2.
    cap=j+2
    Y=tuple(plus(X[i],mul(A[i],e1,cap),scale(-1,mul(B[i],e2,cap)),
                 scale(-1,shift(mul(U[i],v,j),2,cap))) for i in range(3))
    return tuple(shift(y,0,cap) for y in Y)

def real_check(X):
    for l,f in enumerate(X):
        assert f=={(d,k,j,-n):c*(1 if l==0 else -1)
                   for (d,j,k,n),c in f.items()}

def main(D):
    X=start()
    real_check(X)
    assert fields(X,0)[5] == plus(atom(j=1,c=Q(1,2)),atom(k=1,c=Q(1,2)))
    for j in range(1,D+1):
        X=correct(X,j)
        real_check(X)
        U,A,B,b1,b2,F,mu,J,h=fields(X,j)
        assert not osc(b1) and not osc(b2) and not osc(mu)
        assert not osc(circle(F)) and not osc(circle(take(h,j+1)))
        # Original equations checked without logarithms.
        assert not osc(mul(J,series(h,j),j))
        assert dot(U,A,j+2)==shift(mul(b1,h,j),2,j+2)
        assert dot(U,B,j+2)==scale(-1,shift(mul(b2,h,j),2,j+2))
        print('order',j,'map terms',sum(map(len,X)),
              'strength-log trace terms',len(circle(F)),
              'max |time index|',max(abs(k[-1]) for p in X for k in p))
    current=mul(plus(dx(b2),dy(b1)),mul(h,series(J,D),D),D)
    print('current multiplier at core',
          [(d,str(c)) for (d,j,k,n),c in sorted(current.items()) if j==k==0])
    data=''.join(f'{i} {d} {j} {k} {n} {c}\n' for i,f in enumerate(X)
                 for (d,j,k,n),c in sorted(f.items()))
    print('map sha256',sha256(data.encode()).hexdigest())
    print('all finite checks passed')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('order',type=int,choices=range(1,16))
    main(parser.parse_args().order)
