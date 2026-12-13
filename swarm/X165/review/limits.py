"""Check the new indicial tests on a third set of disk equations.
Use the actual free jet recurrence and keep S variable until elimination.
"""
import traceback
import sympy as s
import jets as t
from jets import Q,one,zero,g,J,n,h,z,eps,S,R,T,d0,sub,red,pull,coeff
j=J*n
wt=dict(k=1,L=-1,**{f'T{i}':1 for i in range(6)})
def scaled(f,key,env,depth=0):
    return red((-J*h)**(3 if key=='N' else 2)*pull(f,wt,dict(Q=2,C=3,M=2,N=4)[key],env,depth))
def sym(f):
    return s.sympify(str(f),locals={k:s.Symbol(k) for k in t.names}|{'J':s.I})

def linear(rows):
    # A common e^2=0 variation including tilt. Profile differences from
    # constant Q and M. Higher jets are generated with the full Euler rule.
    t.rules[:]=[eps**2,z**3]
    dx,du,dv=t.X1,t.U1,t.v
    E=J*g['b11']+one/2-R+(1-4*R)*T**2
    C0=(-J*g['c21']+16*R**2*T**4+41*R**2*T**2/4+R**2-15*R*T**4/2-
        151*R*T**2/12-4*R/3+7*T**4/6+11*T**2/3+one/2)
    X=1+eps*dx
    U=1-R+eps*du
    V=T+eps*dv
    env=dict(X=j*X,k=one,L=one,b02=g['b20']+E,c30=g['c12']+C0,
             pp=2+2*E-2*g['b20']-d0)
    p=U
    for i in range(6):
        env['P'+str(i)]=red(j**(i+1)*p)
        env['T'+str(i)]=red(j**i*V)
        p=red(S*eps*p.derivative('eps'))
        V=red(S*eps*V.derivative('eps')+(U-X)*V)
    mat=[]
    pulse=[]
    source=[]
    for key in 'QCMN':
        y=scaled(rows[key],key,env,2)
        m=coeff(y,'z',0)
        if key in 'QM':assert not m.subs({'eps':0})
        mat.append([sym(m.derivative('eps').derivative(i)) for i in ('X1','U1','v')])
        f=coeff(y,'z',1).subs({'eps':0})
        source.append(sym(f.subs({'a':0,'b':0})))
        growing=red(j*y.derivative('a')-n*y.derivative('b'))
        first=coeff(growing,'z',1).derivative('eps')
        assert first==dx*first.derivative('X1')
        pulse.append(sym((2-R)*coeff(growing,'z',2).subs({'eps':0})+2*T*h*first.derivative('X1')))
        if key in 'MN':
            grow=red(j*f.derivative('a')-n*f.derivative('b'))
            opp=red(j*f.derivative('a')+n*f.derivative('b'))
            print(key,'leading first column (growing / opposite)',grow,opp)
            assert not grow
            assert sub(opp,R=one)==(2*T*n if key=='M' else -4*T*n/15)
    P=s.Matrix(mat)
    W=s.Matrix(source)
    r,b,l,d,nu,inv=s.symbols('R T S d0 n h')
    W=W.subs(inv,1/nu)
    P=P.subs(inv,1/nu)
    # Degree-two forcing from the two increments checked in poles.py.
    col=s.Matrix([0,-s.Rational(1,2),-12*b])
    det=s.factor(P[:3,1:].row_join(col).subs(l,3*r-2).det())
    def reduce_g(f,g0):
        p,q=s.cancel(f).as_numer_denom()
        q=s.rem(q,b**2-g0,b)
        assert not q.has(b) and q!=0
        return s.factor(s.rem(p,b*b-g0,b)/q)
    for r0,g0,want in [(s.Rational(2,3),-1,-58*b),(s.Rational(7,16),s.Rational(1,32),-3749745*b/131072)]:
        ans=reduce_g(det.subs(r,r0),g0)
        print('second determinant at',r0,ans)
        assert ans==want
    F=s.factor(det.subs(r,1))
    assert F==-4*b*(2*b*b-1)*(3*b*b+2)
    print('full speed second determinant',F)
    p=P.subs({r:1,'b11':0,'c21':0})
    w=W.subs({r:1,'b11':0,'c21':0})
    tg=p[:2,1:].subs(l,1)*s.Matrix([1,b])
    assert not s.expand(tg[1]-3*b*tg[0])
    for G in (-1,s.Rational(1,2),-s.Rational(2,3)):
        minor=reduce_g(p[:2,1:].det(),G)
        print('g',G,'QC determinant',minor)
        roots=s.ground_roots(minor,l)
        assert set(x for x in roots if x<2)==({s.Rational(3,5)} if G==-1 else set())
        fixed=p.subs(l,2)
        if G!=-1:
            pair=[reduce_g(fixed[[0,1,i],:].det(),G) for i in (2,3)]
            print('QCM, QCN at 2',pair)
            assert s.gcd(*pair)==1 and all(f.free_symbols=={d} for f in pair)
        if G==-1:
            # Eliminate delta U by a row operation with constant pivot.
            def at(y):return y.applyfunc(lambda f:reduce_g(f,G))
            H=at(fixed)
            assert H[0,1]==2
            C,M=[at(H[i,:]-H[0,:]*H[i,1]/2) for i in (1,2)]
            print('C,M after Q',C,M)
            assert (C-s.Matrix([[b*(54-5*d)/4,0,0]])).applyfunc(s.expand).is_zero_matrix
            assert (M-s.Matrix([[21*d-234,0,0]])).applyfunc(s.expand).is_zero_matrix
        if G!=-s.Rational(2,3):
            # Coefficient at tZ. Divide Q by its unit in delta U.
            U=s.Symbol('U')
            r1=p.subs(l,1)*s.Matrix([2*b/nu,U,b*U])+w
            q,c=[reduce_g(v,G) for v in r1[:2]]
            pivot=q.diff(U)
            assert pivot and not pivot.free_symbols
            post=reduce_g(c.subs(U,-q.subs(U,0)/pivot),G)
            print('tZ post Q',post)
            assert not s.cancel(post-((3*d-26)/(4*nu) if G==-1 else -1/(8*nu)))
    assert w[:3,:].subs(b,0)==s.Matrix([0,d/(4*nu),0])
    return P,s.Matrix(pulse).subs(inv,1/nu),col

def square(rows):
    # The spin has normalized rate S, X and U vary at 2S.
    t.rules[:]=[eps**3]
    X=1+eps**2*t.X2
    U=1-R+eps**2*t.U2
    V=eps*t.v
    E=one/2-R
    env=dict(X=j*X,k=one,L=one,b11=zero,c21=zero,b02=g['b20']+E,
             c30=g['c12']+R**2-4*R/3+one/2,pp=2+2*E-2*g['b20']-d0)
    p=U
    for i in range(6):
        env['P'+str(i)]=red(j**(i+1)*p)
        env['T'+str(i)]=red(j**i*V)
        p=red(S*eps*p.derivative('eps'))
        V=red(S*eps*V.derivative('eps')+(U-X)*V)
    Q0,C,M=[scaled(rows[key],key,env) for key in 'QCM']
    assert not any(coeff(f,'eps',i) for f in (Q0,M) for i in (0,1))
    for r0,rate in [(1,0),(Q(1,2),Q(-1,2)),(1,1)]:
        def at(f):return sub(f,R=one*r0,S=one*rate)
        q,m=map(at,[coeff(f,'eps',2) for f in (Q0,M)])
        pivot=q.derivative('U2')
        assert pivot and pivot.is_constant()
        U2=red(t.U2-q/pivot)
        residual=sub(m,U2=U2)
        c1=at(coeff(C,'eps',1))
        if rate!=1:
            U2,residual=[sub(f,X2=zero) for f in (U2,residual)]
        print('R,S',r0,rate,'C linear',c1,'U2',U2,'M post Q',residual)
        B,Z=t.B,t.z
        if rate==0:assert U2==3*t.v**2 and residual==-8*t.v**2
        if rate<0:
            assert c1==-t.v/4 and U2==3*t.v**2
            assert sub(residual,v=-2*B)+22*B**2==30*B**2
        if rate==1:
            assert U2==d0*t.X2-t.v**2
            L=d0*h*Z-2*B*Z**3
            top=sub(residual-2*n*B*Z*Z*t.X2,X2=-Z*L*h,v=L)
            print('full speed log squared',top)
            assert coeff(top,'z',6)==-20*B*B

if __name__=='__main__':
    try:
        rows=t.build()
        linear(rows)
        square(rows)
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
