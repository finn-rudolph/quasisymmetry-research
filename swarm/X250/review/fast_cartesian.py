"""Independent X250 §2 calculation from X162's non-plateau Cartesian equations.
swarm/sw run X250 swarm/X250/review/fast_cartesian.py
"""
from flint import fmpq_mpoly_ctx, fmpq
from functools import lru_cache
import sys
sys.path.insert(0,'swarm/X162')
import cartesian as cart

names='w n ni A t R H Z d S i dx dv du b20 b11 b02 c30 c21 c12 c03 e31 e22 e13 e04 I2 I4 pp2 j2'.split()
ctx=fmpq_mpoly_ctx.get(names)
G=dict(zip(names,ctx.gens()))
w,n,ni,A,t,R,H,Z,d,S,i,dx,dv,du,B,C,E=ctx.gens()[:17]
zero,one=ctx.constant(0),ctx.constant(1)
def red(p):
    return p%(n*ni-1)
def L(p):
    return p.derivative('w')
def at(p,k):
    for j in range(1,k+1):
        p=L(p)/j
    return p.subs({'w':0})

def normalized():
    rows=cart.reduced(cart.raw(plateau=False),width=4)
    scalars=dict(G,nu=n,pp=2-4*B+2*E-d)
    out={}
    for key,D in zip('QCMN',[4,5,5,7]):
        acc={}
        for m,c in rows[key].to_dict().items():
            parts=dict((k,int(e)) for k,e in zip(cart.names,m) if e)
            K=parts.pop('k',0)-parts.pop('ki',0)
            assert K%2==0
            coeff=one*(c*fmpq(-4)**(K//2))
            deg=D-K
            jets=[]
            for var,power in parts.items():
                if var in scalars:
                    coeff*=scalars[var]**power
                else:
                    assert var=='x' or var[0] in 'PT'
                    jets.extend([var]*power)
                    deg-=power*(1 if var=='x' else int(var[1:])+1)
            h=(deg,tuple(jets))
            acc[h]=acc.get(h,zero)+coeff
        out[key]={h:red(p) for h,p in acc.items() if red(p)}
        assert min(u for u,j in out[key])>=0
        print(key,len(rows[key]),'terms,',len(out[key]),'normalized blocks')
    assert {j for deg,j in out['M'] if deg==0}=={('x','x','x')}
    return out

rows=normalized()

def get(X,V,U,keys,linear=False,top=False):
    r=len(X)-1
    # Direct coefficient recursion on z. For the two highest parts, keep
    # precisely terms of weights 0 and 1 in Q,C and 2 in M.
    D=lambda f,k: (i*f if linear and k else k*f+L(f))
    a={'x':X,'P0':[x+v for x,v in zip(X,V)],'T0':U}
    for ch in 'PT':
        for h in range(5):
            y=a[ch+str(h)]
            a[ch+str(h+1)]=[red(sum((V[m-j]*((1+h)*y[j]-D(y[j],j)) for j in range(m+1) if not top or j%3<=m%3),zero)) for m in range(r+1)]
    @lru_cache(None)
    def coefficient(jets,m):
        if not jets: return zero if m else one
        return red(sum((val*coefficient(jets[1:],m-j) for j,val in enumerate(a[jets[0]][:m+1]) if val and (not top or j%3<=min(1,m%3))),zero))
    def row(k):
        return red(sum((v*coefficient(js,r-l) for (l,js),v in rows[k].items()
                        if 0<=l<=r and (not top or l<=r%3)),zero))
    f=red(sum((V[r-j]*(X[j]-D(X[j],j))-X[r-j]*X[j] for j in range(r+1)),zero))
    if not top:
        if r==2:f-=n*n
        if r==4:f+=n*U[1]/2
    return (f,)+tuple(row(k) for k in keys)

def inverse(src,r,roots,free):
    # Solve prod(r-root + d/dw) f = src on polynomials, fixing f(0).
    y=src
    for a in roots:
        if a==r:continue
        z=zero
        while y:
            z+=y/(r-a)
            y=-L(y)/(r-a)
        y=z
    if r in roots:
        y=y.integral('w')+free
    return y

def check():
    assert not any(get([zero],[one],[zero],'QCMN'))
    f,q,c,m,j=get([zero,dx],[one,dv],[zero,du],'QCMN',linear=True)
    assert f==(1-i)*dx and 3*q==8*(i-1)*((i-2)*dv+(i-1)*dx)
    assert c==(i-1)*(i-3)*(i-4)*du
    assert j.subs({'i':1})==-32*dv
    print('indicial and N1 passed')
    X,V,U=[zero,A],[one,zero],[zero,t]
    low={}
    for r in (2,3,4):
        X.append(zero); V.append(zero); U.append(zero)
        f,q,c=get(X,V,U,'QC')
        X[r]=inverse(f,r,[1],zero)
        op=lambda p:(r-1)*p+L(p)
        V[r]=inverse(-3*q/8-op(op(X[r])),r,[1,2],Z)
        U[r]=inverse(-c,r,[1,3,4],R if r==3 else H)
        f,q,c,j=get(X,V,U,'QCN')
        assert not (f or q or c)
        low[r]=j
    P=n*n*(d/2+3*B-3*E-fmpq(3,4))+3*n*A*C+(d/2+2)*A*A
    assert X[2]==-n*n-A*A and not U[2] and V[2]==Z+w*P
    assert P==n*n+2*A*A+5*low[2]/32
    assert at(low[4],2)==128*P*P/5
    assert L(L(L(low[4])))==zero
    print('P, N2, log square passed')
    def spec(p):
        return red(p.compose(*[dict(G,A=n*S,b02=B+(d-7)/12+S*C)[k] for k in names]))%(2*S*S+1)
    assert not spec(P)
    slope=spec(at(low[4],1))
    assert slope.derivative('t').derivative('t')==32*n*n/5
    for p in [slope,spec(at(low[3],0))-32*n*S*Z/3]:
        assert all(not p.derivative(k) for k in 'A R H Z i dx dv du w'.split())
    for y,h in [(U[3],R),(U[4],H)]:
        y=spec(y)
        assert y==h+w*at(y,1)
        assert all(not at(y,1).derivative(k) for k in 'A R H Z i dx dv du w'.split())
    print('N3 and log slope of N4, derivatives of R,H passed')
    # Generate the high table forward, no use of the printed solution.
    X,V,U=[zero,A],[one,zero],[zero,t]
    for r in range(2,15):
        X.append(zero); V.append(zero); U.append(zero)
        if r%3==2:
            if r in (8,14):
                value=get(X,V,U,'M',top=True)[-1]
                print('M',r,value)
                assert value=={8:36*A*R**2-12*R*H,14:-34*A*R**4+14*R**3*H}[r]
            continue
        f,q,c=get(X,V,U,'QC',top=True)
        X[r]=f/(r-1)
        V[r]=(-3*q/8-(r-1)**2*X[r])/((r-1)*(r-2))
        if r<=4:
            assert not c
            U[r]=R if r==3 else H
        else:
            U[r]=-c/((r-1)*(r-3)*(r-4))
        assert not any(get(X,V,U,'QC',top=True))
        print(r,X[r],V[r],U[r])

if __name__=='__main__':
    check()
