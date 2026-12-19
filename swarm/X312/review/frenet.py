"""Referee calculation. Rebuild 19 in (N/k,kL,T), with no scalar curl reduction.
Use the lane's code only as the target after solving the original equations.
Run from root with PYTHONPATH=$PWD/swarm/X312 SW_MEM_GB=2 SW_ULIMIT=1 swarm/sw run X312 swarm/X312/review/frenet.py
"""
from flint import fmpq_mpoly_ctx
from math import comb
from itertools import permutations

def run(a):
    names="B K Ki A Ai om omi u v b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 g50 g41 g32 g23 g14 g05 pp pp2 j2 j4 I2 I4 I6 U V a2 b2 a4 b4".split()
    ring=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,ring.gens()))
    B,K,h,A,_,o,oi,u,v=ring.gens()[:9]
    zero,one=ring.constant(0),ring.constant(1)
    n=a*o
    sig=B*h
    d=o*sig
    tau=g['I2']+(1-a)*A*o-o*h
    q=u*u+v*v
    def red(f):
        for r in (B**2+1-2*A*K+K**2,K*h-1,o*oi-1):
            f=divmod(f,r)[1]
        return f
    def D(f):
        return red(2*o*((A-K)*f.derivative(0)+B*f.derivative(1)-B*h*h*f.derivative(2)))
    def du(f):return f.derivative(7)
    def dv(f):return f.derivative(8)
    def R(f):return u*dv(f)-v*du(f)
    assert not red(K*D(sig)+2*tau+n*(h+K*(1+sig*sig))-2*g['I2'])
    def proj(f,**powers):
        z={names.index(x):j for x,j in powers.items()}
        return ring.from_dict({tuple(e if i not in z else 0 for i,e in enumerate(m)):c
             for m,c in f.to_dict().items() if all(m[i]==j for i,j in z.items())})
    def mean(f,j):
        return q**(j//2)*sum((comb(2*k,k)*comb(j-2*k,j//2-k)*proj(f,u=j-2*k,v=2*k)
                   /comb(j//2,k) for k in range(j//2+1)),zero)/(2**j)
    def mul(p,r,j):
        return red(sum((p[i]*r[j-i] for i in p if j-i in r),zero))
    def sources():
        # Direct binomial expansion, subtract circular mean and solve the angular equation.
        b={1:u}
        for j,c in enumerate('bceg',2):
            b[j]=sum((g[f'{c}{j-i}{i}']*u**(j-i)*v**i for i in range(j+1)
                      if (j,i)!=(3,3)),zero)
        inv={0:one,**{j:zero for j in b}}
        powers={0:one}
        for l in range(1,6):
            powers={j:mul(powers,b,j) for j in b}
            for j in b:inv[j]+=(-1)**l*(l+1)*powers[j]
        P=g['pp']
        I=g['I2']
        H2=-P*q/2
        H4=q*(q*(2*g['j2']*I-g['pp2'])-P*mean(inv[2]+H2,2))/4
        S={j:mul(inv,{0:one,2:H2,4:H4},j) for j in inv}
        G={0:one,2:H2-n*I*q,4:H4-(n*g['I4']+I*g['j2'])*q**2}
        J={0:I,2:g['I4']*q,4:g['I6']*q*q}
        current={}
        for j in range(1,5):
            f=P*S[j]+(g['pp2']*q*S[j-2] if j>2 else zero)
            if j%2==0:f-=mean(f,j)
            mult=[i*i for i in range(j,0,-2)]
            ang=-R(f)/mult[0]
            if j>=3:ang-=R(f+R(R(f))/mult[0])/mult[1]
            assert R(ang)==f
            current[j]=ang
        beta={j:mul(current,{0:oi/a,2:-g['j2']*q*oi**2/a**2},j) for j in current}
        for j,m,cc,ss in [(a+1,3-a,'U','V'),(4,2,'a2','b2'),(4,4,'a4','b4')]:
            # coefficient of the real part of (cc+i ss) Z^(am/2) (u-iv)^m.
            def phase(t):return [g[cc],g[ss],-g[cc],-g[ss]][t%4]
            w=a*m//2
            wave=red(q**((j-m)//2)*sum((comb(m,i)*comb(w,k)*phase(i+k)*u**(m-i)*v**i*
                      (K-A)**(w-k)*B**k for i in range(m+1) for k in range(w+1)),zero))
            assert not red(D(wave)+n*R(wave))
            beta[j]+=wave
        return S,G,J,beta
    def solve(m,V,S,G,J,beta,omega):
        # Direct determinant and both slots of W.dV in Frenet columns.
        def F(z):
            x,y,t=z
            return tuple(map(red,(D(x)+K*(t-tau*y)-d*x,D(y)+d*y+h*tau*x,D(t)-x)))
        def dot(xx,yy):return red(sum((i*j*k for i,j,k in zip(xx,yy,(h,K,one))),zero))
        def det(x,y,t):
            return red(sum(((1 if (j-i)%3==1 else -1)*x[i]*y[j]*t[k]
                        for i,j,k in permutations(range(3))),zero))
        def W(j):
            return tuple(red(f+sum((c*R(V[j-i][l]) for i,c in omega.items() if i<j),zero))
                         for l,f in enumerate(F(V[j])))
        f={0:(zero,zero,one),**{i:F(z) for i,z in V.items()}}
        w={i:W(i) for i in V}
        t=red(q*mul(S,beta,m-2)-sum(((m-i)*dot(w[i],V[m-i]) for i in w),zero))/m
        V[m]=zero,zero,t
        x=red(W(m)[2]+D(t)+sum((dot(w[i],f[m-i]) for i in w),zero)-mul(S,G,m))/2
        V[m]=x,zero,t
        def deriv(key,j):return tuple(map(key,V[j]))
        def density():
            return red(sum((det(deriv(du,i),deriv(dv,j),f[m+1-i-j]) for i in V
                     for j in V if i+j<=m+1),zero)-S.get(m-1,zero))
        y=-density().integral(8)
        V[m]=x,y,t
        assert not density()
        def curl():
            w[m]=W(m)
            def slot(dr):
                return red(sum((dot(w[i],deriv(dr,m+1-i)) for i in w),zero))
            sb,sj=mul(S,beta,m-1),mul(S,J,m-1)
            return red(du(slot(dv)-v*sb-u*sj)-dv(slot(du)-u*sb+v*sj))/(m+1)
        pre=curl()
        coeff=proj(pre,u=m-2,v=1)
        y+=red((m+1)*coeff*oi*h/(a*m*(m-1)))*u**m
        V[m]=x,y,t
        c=curl()
        assert not proj(c,u=m-2,v=1)
        return [(m-1)*n*proj(c,u=m-1,v=0)]+[proj(c,u=m-1-i,v=i) for i in range(2,m)]
    S,G,J,beta=sources()
    V={1:(u,v+sig*u,zero)}
    rows={}
    for m in range(2,6):
        r=solve(m,V,S,G,J,beta,{0:n,2:g['j2']*q,4:g['j4']*q**2})
        rows[f'Q{m}']=red(r[0])
        for i,z in enumerate(r[1:],2):rows[f'C{m}{i}']=z
    def at(key,k,l=0):
        return proj(rows[key],K=max(k,0),Ki=max(-k,0),B=l)
    if a==1:
        proj5={'H':at('Q5',-2),'L':red(at('Q5',0)-2*o*at('C52',0)+4*A*o*at('C52',1)/3
              -4*A*o*at('C53',0,1)+8*(3*A*A+1)*o*at('C52',2)/3)}
    else:proj5={'B':red(at('C52',2)-(5*A*A+1)*at('C52',4))}
    print('Frenet speed',a,'ten rows',list(map(len,rows.values())),flush=True)
    if a==1:
        # Difference between two ordinary Frenet solves, with and without the pole.
        I=g['I2']
        x=((A-K)*I**2/2-one/4)*(u*u-v*v)+B*I**2*u*v
        y=B*I**2*(u*u-v*v)/2+((K-A)*I**2-one/2)*u*v
        for j in (3,4):
            def response(f):
                seed={1:V[1],2:(x,red(y+sig*x),zero),**{i:(zero,zero,zero) for i in range(3,j)},j:(zero,f*u**j,zero)}
                return solve(j+1,seed,{},{},{},{},{0:n})[0]
            U,T=g['U'],g['V']
            z=red(response((U+B*T)*h)-response(zero))
            claim=j*n**2*(4*I**2*(B*U-T)*h**2+((2*j*A*I**2-(j+2))*B*U+
                 ((j+2)-2*(j-2)*A*I**2)*T)*h)/(j+2)
            assert not (z-proj(z,Ki=0)-claim)
            print('polar response',j,'OK')
    # Only from here on use the lane implementation.
    from curl import Disk
    obj=Disk(a)
    assert obj.ctx==ring
    obj.prepare()
    for j in range(2,6):
        obj.step(j)
        if j<5:
            x,y,t=V[j]
            assert obj.V[j]==(x,red(y-sig*x),t)
    assert len(obj.data)==6 and all(rows[k]==v for k,v in obj.data.items())
    assert obj.projections()==proj5
    print('All shapes through 4, P5 rows and projections agree',[(k,len(v)) for k,v in proj5.items()])
    from conic import Branch
    from contextlib import redirect_stdout
    from io import StringIO
    other=Branch(a)
    with redirect_stdout(StringIO()):
        other.lower()
        other.add(5)
    target={k:zero for k in rows}
    for (key,j,l),f in other.raw.items():
        assert l in (0,1) and not (j-l)%2
        scale=(K if j>=l else h)**(abs(j-l)//2)*(o*B)**l
        lifted={}
        for powers,c in f.to_dict().items():
            tup=[0]*len(names)
            for name,power in zip(other.names,powers):
                if power:tup[names.index(name)]=power
            lifted[tuple(tup)]=c
        target[key]+=scale*ring.from_dict(lifted)
    assert len(rows)==10 and all(red(target[k]-v)==0 for k,v in rows.items())
    print("All ten unpivoted rows agree with conic.py, including the unused terms")
if __name__=='__main__':
    if not __debug__:raise SystemExit(3)
    run(1)
    run(2)
