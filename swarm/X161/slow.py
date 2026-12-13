"""Bounded logarithmic speed. Exact leading equations and clock limits."""
import sys,traceback
import sympy as s
sys.path.insert(0,'swarm/X152')
from rows import build
from transfer import group,delta,weights

# Symbols x,p below are X,U of slow.md. These are divided by j n.
x,p,h,z,g,n,Y=s.symbols('X U h z g n T')
i=s.I
u,v,w=s.symbols('Up Upp Uppp')
B,E,d,b,C,F,W,C12=s.symbols('B E d b C0 F W C12')
P=[p,u,v,w]+list(s.symbols('p4:10'))
H=[h]+list(s.symbols('h1:10'))
powers={'Q':2,'C':3,'M':2,'N':4}
divs={k:(i*n)**(3 if k=='N' else 2) for k in powers}

def dot(f,D):return s.expand(sum(s.diff(f,a)*b for a,b in D.items()))

def profiles():
    # B=j b11, C0=c30-c12, F=j c21. No profile is set to zero.
    # The algebra is equivariant under i -> -i.
    return dict(k=1,L=1,n=n,h=1/n,X=i*n*x,b11=-i*B,b20=b,b02=b+E,
                pp=2+2*E-2*b-d,c30=C+C12,c12=C12,c21=-i*F,I2=W/n)

def jets(T,order=6):
    D={H[j]:H[j+1] for j in range(order)}
    L=[s.Integer(1)]
    for j in range(order):L.append(s.expand(h*L[-1]+dot(L[-1],D)))
    env=profiles()
    for a in range(order+1):
        env['P'+str(a)]=(i*n)**(1+a)*P[a]
        env['T'+str(a)]=(i*n)**a*T*L[a]
    return env

def convert(r,f,env):
    return s.expand(sum(s.Rational(str(c))*s.prod(env[a]**int(j)
                       for a,j in zip(r.names,m) if j) for m,c in f.to_dict().items()))

def top(r,f,wt,cap):
    part=group(r,f,wt)
    assert max(part)==cap,(max(part),cap)
    return part[cap]

def head(r,rows,beta):
    """Weight of k is 2, of Y jets beta, of p jets and x zero."""
    wt=weights(0,beta,2)
    caps={k:2*a for k,a in powers.items()} if beta==2 else dict(Q=2*beta,C=3*beta,M=4*beta-4)
    env=jets(Y)
    ans={}
    for k,cap in caps.items():
        a=top(r,rows[k],wt,cap)
        assert not delta(r,a)
        f=convert(r,a,env)
        f=s.expand(f/divs[k])
        if beta>2:
            count={'Q':2,'C':3,'M':4}[k]
            f=s.expand(f/Y**count).subs(Y,-n*z)
        else:
            if k=='C': f=s.expand(f/Y)
            f=f.subs(Y**2,g)
        assert not f.has(Y,n,b,C12) and not s.denom(s.cancel(f)).free_symbols
        ans[k]=s.expand(f)
    return ans

def solve(eq,var):
    a=eq.diff(var)
    assert a and not a.has(var)
    return s.cancel(var-eq/a)

def first(r,rows):
    # If x grows, powers in k and x are bounded separately.
    f=rows['Q']
    capk=top(r,f,weights(0,2,1),4)
    wtx=dict(X=1)
    for m in range(10):
        wtx['P'+str(m)]=1
        wtx['T'+str(m)]=2
    top(r,f,wtx,6)
    both=top(r,capk,wtx,6)
    X,U,T=r.get('X P0 T0')
    assert 3*both==(-4*X*U-12*r.n*r.L**2*T)*T**2
    print('growing x, joint maximum 3Q:',3*both)

def high(r,rows):
    f=head(r,rows,4)
    mid=head(r,rows,3)
    for key,g0 in f.items():
        assert g0.subs(z,0)==mid[key]
        print('high',key,g0)
    dh=solve(f['Q'],H[1])
    du=solve(f['M'].subs(H[1],dh),u)
    D={x:x*x-1+2*z,h:dh,p:du,z:(h-2*p+2*x)*z}
    obstruction=s.expand(-2*f['C'].subs(H[1],dh))
    assert obstruction==13*h*x+5*x*x+10*z-1
    print('field',D,'obstruction',obstruction)
    assert s.expand(5*D[x]-obstruction)==-13*x*h-4
    # A place over t=0 forces finite limits. The following are the
    # two possibilities at a fixed point, according as z is zero or not.
    fixed={h:-4/(13*x),z:(1-x*x)/2}
    at={k:s.cancel(value.subs(fixed)) for k,value in D.items()}
    for X0 in [1,-1]:
        u0=solve(at[h].subs(x,X0),p)
        rem=at[p].subs({x:X0,p:u0})
        print('z=0 X',X0,'U',u0,'Up',rem)
        assert u0==-s.Rational(21,26)*X0 and rem==s.Rational(3407,1352)
    u0=x+fixed[h]/2
    hs=s.cancel(-676*x*x*at[h].subs(p,u0))
    us=s.cancel(1352*x*x*at[p].subs(p,u0))
    print('z nonzero, h and U tests',hs,us,'combination',s.expand(9*hs+us))
    assert hs==169*x**4-104*x**2+64 and 9*hs+us==2106*x**2+1344
    # Additional unit ideal check does not require the endpoint argument.
    eq=[obstruction]
    for j in range(4):eq.append(dot(eq[-1],D))
    G=s.groebner(eq,p,h,z,x,order='grevlex',domain=s.QQ)
    print('through fourth derivative',list(map(lambda a:len(s.Add.make_args(a)),eq)),list(G))
    assert list(G)==[1]
    return f

def check_limit(raw,high_rows):
    # The top g powers of the low equations at g infinity.
    for name,j in zip('QCM',[1,1,2]):
        assert raw[name].coeff(g,j)==high_rows[name].subs(z,0)
        assert s.degree(raw[name],g)==j
    R,r=s.symbols('R r')
    # h = U + bounded, all positive Euler jets of U,h are O(U).
    large={q:p*q for q in P[1:]+H[1:]}
    large[h]=p+r
    for key in 'CM':
        expr=s.Poly(s.expand(raw[key].subs(large,simultaneous=True)),p)
        assert expr.degree()==2
        lc=s.factor(expr.LC())
        print('large normalized p, U^2 in',key,lc)
        if key=='C':assert lc==s.Rational(9,4)
        else:assert s.expand(lc-3*(g+1)*(16*g+1))==0
    assert raw['M'].subs(g,0).coeff(p,2)==3 and not raw['M'].subs(g,0).has(*P[1:],*H)
    assert all(not y.has(*P[3:],*H[3:]) for y in raw.values())
    assert not any(raw[k].subs(g,0).has(*H) for k in 'QMN')
    # x -> 1, U -> 1-R, finite nonzero T or g=0 without the C test
    at0={x:1,p:1-R,u:0,v:0,H[1]:0,H[2]:0,h:-R}
    f={k:s.expand(y.subs(at0)) for k,y in raw.items()}
    E0=solve(f['Q'],E)
    C0=solve(f['M'].subs(E,E0),C)
    assert s.expand(E0-B+4*R*g+R-g-s.S.Half)==0
    assert s.expand(C0.subs(R,1)+F-(58*g*g+8*g+1)/6)==0
    assert f['Q'].diff(E)==2 and f['M'].diff(C)==-12
    print('E',E0,'C0',C0)
    c=s.factor(f['C'].subs(E,E0))
    a=s.factor(f['N'].subs(C,C0).subs(E,E0))
    print('C N',c,a)
    print('at g=0',s.factor(a.subs(g,0)))
    g0=solve(s.cancel(c/(1-R)),g)
    print('other line',g0,s.factor(a.subs(g,g0)))
    assert s.expand(c-(1-R)*(4-9*R-2*g)/4)==0
    assert s.expand(a.subs(g,0)-4*(1-R)**2*(1-2*R)/15)==0
    assert s.expand(a.subs(g,g0)+s.Rational(2,5)*(1-R)**2*(3*R-2)*(16*R-7))==0
    # For the zero eigenvalue argument at R=1,g=0, allow a moving h.
    t=s.symbols('t')
    at={x:1,p:p*t,h:-1+p*t+r*t,H[1]:0,u:0,E:B-s.S.Half,g:g*t}
    c,q=[s.expand(raw[k].subs(at)) for k in 'CQ']
    print('zero eigenvalue, Q and C-9Q/4:',q.coeff(t,1),s.expand(c-9*q/4).coeff(t,1))
    assert q.coeff(t,1)==-2*p+6*g and s.expand(c-9*q/4).coeff(t,1)==(-5*p+r)/4
    assert c.coeff(t,0)==q.coeff(t,0)==0

def verify(src):
    first(*src)
    high_rows=high(*src)
    raw=head(*src,2)
    for key,y in raw.items():
        print('slow',key,len(s.Add.make_args(y)),y if key in 'QC' else '')
    check_limit(raw,high_rows)
    print('PASS')
if __name__=='__main__':
    try:verify(build())
    except Exception:traceback.print_exc();raise SystemExit(3)
