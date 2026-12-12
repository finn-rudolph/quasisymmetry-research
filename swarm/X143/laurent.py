"""Exact jets of closed-line equilibria with the fixed dLS leading terms.

A key (d,n,m,h) denotes r^d exp(i*n*alpha+i*m*t). h=0 is ordinary,
h>0 tags independent first variations (products of two tags vanish).
Coefficients in Q suffice in the conventions below. No angular grid.
"""
from flint import fmpq as Q

one = {(0,0,0,0): Q(1)}
zero = {}


def term(d, n=0, m=0, c=1, h=0):
    return {(d,n,m,h): Q(c)} if c else {}


def filt(f, test):
    return {k:c for k,c in f.items() if test(*k)}


def exactdeg(f, D):
    return {k:c for k,c in f.items() if k[0] == D}


def cut(f, D):
    return {k:c for k,c in f.items() if k[0] <= D}


def mean(f):
    return {k:c for k,c in f.items() if k[2] == 0}


def dc(f):
    return {k:c for k,c in f.items() if k[1] == k[2] == 0}


def ax(f):
    return {k:c for k,c in f.items() if k[2] == 2*k[1]}


def acc(a, b):
    for k,c in b.items():
        if k in a:
            c += a[k]
        if c:
            a[k] = c
        else:
            a.pop(k, None)
    return a


def add(*fs):
    a = {}
    for f in fs:
        acc(a, f)
    return a


def sc(b, f):
    if not b:
        return {}
    return {k:b*c for k,c in f.items()}


def sub(f, *gs):
    return add(f, *(sc(-1,g) for g in gs))


def mul(f, g, D=None):
    if not f or not g:
        return {}
    a = {}
    for (d,n,m,h),c in f.items():
        for (e,l,j,i),b in g.items():
            if (D is not None and d+e > D) or (h and i):
                continue
            k = d+e,n+l,m+j,h+i
            x = c*b
            if k in a:
                x += a[k]
            a[k] = x
    return {k:c for k,c in a.items() if c}


def op(f, axis, shift=0):
    return {k:(k[axis]+shift)*c for k,c in f.items() if k[axis]+shift}


def L(f):                         # partial_alpha / i
    return op(f, 1)


def M(f):                         # partial_t / i
    return op(f, 2)


def prim(f):                      # (partial_t)^(-1) / i
    return {k:-c/k[2] for k,c in f.items() if k[2]}


def lap(f):
    return {(d+2,n,m,h):c/((d+2+n)*(d+2-n)) for (d,n,m,h),c in f.items()}


def dz(f, sign, rot=False):
    # sign +1 gives partial_z, -1 gives partial_zbar.
    # rot=True takes zeta or zetabar instead, including the t shift.
    return {(d-1,n-sign,m-(2*sign if rot else 0),h):c*((d+sign*n)//2)
            for (d,n,m,h),c in f.items() if d+sign*n}


def Dx(f):
    return add(dz(f,1,True), dz(f,-1,True))


def Dy(f):                        # partial_a2 / i
    return sub(dz(f,1,True), dz(f,-1,True))


# Frame components X=(u,i*v,i*w), B=partial_t X=(i*a,b,c),
# partial_tt X has the X convention again.
def magnetic(X):
    u,v,w = X
    return sub(M(u),v), sub(u,M(v)), sc(-1,M(w))


def acceleration(B):
    a,b,c = B
    return sc(-1,add(M(a),b)), add(a,M(b)), M(c)


def vdz(X, sign):
    return tuple(dz(f,sign) for f in X)


def vsum(Xs):
    return tuple(add(*fs) for fs in zip(*Xs))


def bx(B,X,D=None):               # B dot X / i
    return add(*(mul(f,g,D) for f,g in zip(B,X)))


def bb(B,T,D=None):
    return sub(bx(B[1:],T[1:],D), mul(B[0],T[0],D))


def xx(X,U,D=None):
    return sub(mul(X[0],U[0],D), bx(X[1:],U[1:],D))


def jac(Z,B,Y,D=None):
    # Z=partial_z X, Y=partial_zbar X. J = -2i det(Z,B,Y).
    u,v,w = Z
    a,b,c = B
    U,V,W = Y
    return sc(2,add(mul(u, sub(mul(b,W,D),mul(c,V,D)),D),
                    mul(a, sub(mul(v,W,D),mul(w,V,D)),D),
                    mul(U, sub(mul(v,c,D),mul(w,b,D)),D)))


def omega(Z,Y,Bz,By,D=None):
    return sc(2,sub(bx(By,Z,D), bx(Bz,Y,D)))


def solve(data, order):
    """data tuples (degree, sector, sign, coefficient, tag).
    A sign + gives H=(1,i)*c*zeta^degree*exp(i*sector*t),
    a sign - gives H=(1,-i)*c*zetabar^degree*exp(i*sector*t).
    Add conjugates to make the field real, unless taking complex derivatives.
    """
    pos,neg = term(1,1,2,Q(1,2)),term(1,-1,-2,Q(1,2))
    X = [(one,zero,zero), (add(pos,neg),sub(pos,neg),sub(neg,pos))]
    B = list(map(magnetic,X))
    Z,Y = [[vdz(x,s) for x in X] for s in (1,-1)]
    Bz,By = [[vdz(b,s) for b in B] for s in (1,-1)]
    p = {}
    for d in range(2,order+1):
        J,W,E = {},{},{}
        for j in range(1,d):
            k = d-j
            acc(E,sc(Q(k,d), sub(xx(acceleration(B[j]),X[k]), bb(B[j],B[k]))))
            if j>=2:
                acc(W, omega(Z[j],Y[j],Bz[k+1],By[k+1]))
            # j,l >= 1, k >= 0, j+k+l=d+1, all three indices < d.
            for l in range(1, min(d,d+2-j)):
                acc(J,jac(Z[j],B[d+1-j-l],Y[l]))
        C = prim(add(W,sc(4,J),Dx(E)))
        U = sub(Dy(lap(C)),Dx(lap(J)))
        V = sub(Dx(lap(C)),Dy(lap(J)))
        for N,k,s,c,h in data:
            if d == N:
                H = term(N,s*N,k+2*s*N,c,h)
                acc(U,H)
                acc(V,sc(s,H))
        P = sc(Q(2,3),mean(sub(E,sc(2,U))))
        acc(p,P)
        q = sc(Q(1,2),Dy(lap(P)))
        u,w = sub(U,Dy(q)),sub(V,Dx(q))
        f = sub(E,P,sc(2,u))
        assert not mean(f)
        X.append((u,prim(f),w))
        B.append(magnetic(X[d]))
        for z,bz,s in ((Z,Bz,1),(Y,By,-1)):
            z.append(vdz(X[d],s))
            bz.append(vdz(B[d],s))
    X,B = vsum(X),vsum(B)
    check(X,B,p,order)
    return X,B,p


def check(X,B,p,D):
    """Return to both original force equations in z,zbar and J=1."""
    assert all(d >= abs(n) and (d-n)%2 == 0 for f in (*X,p) for d,n,m,h in f)
    assert mean(p) == p
    assert jac(vdz(X,1),B,vdz(X,-1),D-1) == one
    for s in (1,-1):
        assert sub(xx(acceleration(B),vdz(X,s),D-1), bb(B,vdz(B,s),D-1)) == dz(p,s)
    assert mean(bb(B,B,D)) == sub(one,p)
