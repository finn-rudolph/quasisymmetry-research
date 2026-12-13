"""Exact leading-row and boundary checks for algebraicity with algebraic G."""
from Gscaled import Face,build,signed,group,fmpq
from hnormal import sp,expr
from end_fast import Fast,End
from testhor import run
from polar import derive
def scalar(q,f):
    return sp.factor(expr(q,f,{'R0':sp.Symbol('h'),'R1':sp.Symbol('w')}))

def norm_equation(r,F):
    """Derive the two angular formulas directly from the exported Q2."""
    k,n,p,T,X,G,U,V,b,s=sp.symbols('k n p T X G U V beta s')
    d,I,B,H,x,b20,b02=sp.symbols('d I2 b11 H x b20 b02')
    a=U*(p-X)/(2*G)
    P1,T1=a*p-b*T,a*T+b*p
    DX=X**2+n**2*(1-k**-4)+2*n*T/k**2
    Da=((V/G-(U/G)**2)*(p-X)**2+U*(P1-DX)/G)/2
    env=dict(ki=1/k,nu=n,ni=1/n,x=X,pp=2-4*b20+2*b02-d,P0=p,T0=T,
             P1=P1,T1=T1,P2=(Da-b*b+a*a)*p-(s+2*a*b)*T,
             T2=(Da-b*b+a*a)*T+(s+2*a*b)*p)
    row=sp.rem(sp.expand(3*expr(r,F['Q'],env)),T*T+p*p-G,T)
    A=4*U+2*k*k
    gamma=4*V-2*U+d*k*k
    D=A*T+4*n*G/k**2
    num=sp.expand(row+D*b)
    assert not ({b,s}&num.free_symbols)
    assert sp.expand(num).coeff(X,2)==gamma and sp.degree(num,X)==2
    # Dp=(D*a*p-T*num)/D at T/p -> -j. Degrees at this step
    # are in p with X=x*p. The norm relation already eliminated T^2.
    j=sp.I
    N=sp.expand((D*a*p-T*num).subs({X:x*p,T:-j*p}))
    assert sp.degree(N,p)<=3
    K=I**2-3*j*B
    lim=8*U-4*V+(8*V-6*U+4*G-4*K+6*k*k)*x-gamma*x*x
    assert not sp.expand(N.coeff(p,3)+j*lim)
    value=sp.expand(num.subs({G:H-k*k/4,U:-k*k/2,V:-k*k}))
    h=sp.expand(value-(d-3)*k*k*X*X-(4*(I*I-H)*p+12*B*T+6*n*k*k*B)*X+
                12*n*B*p/k**2-4*n*((I**2-3*(H-k*k/4))/k**2-d)*T)
    assert not ({X,p,T}&h.free_symbols)
    print('norm equation, angular formulas (1) and (2) PASS',flush=True)

def bases(q):
    x,g,Z,d,h,w=sp.symbols('x g Z d h w')
    for i in [1,2,3]:
        F={k:scalar(q,f) for k,f in q.fixed(i,0).items()}
        if i==3:
            assert sp.expand(F['C']-g*(h-2)*(h+2*w)*(2*h-7)/4)==0
            assert sp.expand(F['M'].subs(h,2)+3*g*w*(w+2))==0
        for case in [0,1,2]:
            if case==0:
                if i==3:continue
                pol=[f.subs({Z:0,g:0}) for f in F.values()]
                names=[x,d] if i==1 else [w]
            elif case==1:
                pol=[f.subs({Z:0,h:2}) for f in F.values()]
                names=[x,d,g] if i==1 else [w,g] if i==2 else [w,d,g]
            else:
                pol=[f.diff(g) for f in F.values()]
                names=[x,h] if i==1 else [w,h]
            G=sp.groebner(pol,*names,order='grevlex',domain=sp.QQ)
            print('type',i,'case',case,'basis',list(map(sp.factor,G)),flush=True)
            goals={(1,0):[sp.S.One],(2,0):[sp.S.One],
                    (1,1):[(4*g+1)**2,x**2],(2,1):[(4*g+1)**2,(w*(w+1)*(w+2))**2],
                    (3,1):[g*w*(w+2)],(1,2):[3*h-2],(2,2):[h,w+2],(3,2):[h,w]}
            for p in goals[i,case]:assert not G.reduce(p)[1]
def highest(q,raw,rows):
    for k,degree in [('Q',2),('C',3),('M',4),('N',5)]:
        tab=group(raw,rows[k],x=1,**{t+str(i):i for t in ['R','q'] for i in range(9)})
        assert max(tab)==degree
        assert max(group(q,q.F[k],**{'q'+str(i):1 for i in range(6)}))<=1
        assert not q.F[k].subs(dict(x=0)).derivative(q.idx['Z'])
    x,g,Z,d,h,w=q.ctx.gens()[:6]
    # large Dp/p compared to p, x bounded
    R=2*q.one;A=g/2;mp={}
    for i in range(6):
        mp['R'+str(i)]=R;mp['q'+str(i)]=A
        R=R*(1+i*h);A=A*(-1+i*h)
    t=group(q,q.F['C'],**{j:int(j[1]) for j in q.names[4:]})
    assert max(t)==3
    high=t[3].compose(*(mp.get(n,q.g[n]) for n in q.names))
    assert high==2*h*h*g
    print('large Dp/p coefficient',scalar(q,high),flush=True)
    # X/p large
    R=2*q.one;A=g/2;mp={}
    for i in range(6):
        mp['R'+str(i)]=R;mp['q'+str(i)]=A
        R=R*(w+i);A=A*(-h-w+i)
    H=[]
    for k,deg in [('Q',2),('C',3),('M',4),('N',5)]:
        tab=group(q,q.F[k].subs({'d':0}),x=1,**{j:int(j[1]) for j in q.names[4:]})
        assert not tab[deg].subs({j:0 for j in q.names if j.startswith('q')})
        assert not tab[deg].derivative(q.idx['Z'])
        def value(f):return f.compose(*(mp.get(n,q.g[n]) for n in q.names)).subs({'x':1})
        lead=value(tab[deg]);lo=value(tab[deg-1]).subs({'Z':0,'g':0})
        print('escaping',k,'high',scalar(q,lead),'low',scalar(q,lo),flush=True)
        H.append(scalar(q,lead+lo))
    assert list(sp.groebner(H,*sp.symbols('g h w'),order='lex'))==[1]

def check_polar():
    r,F=derive()
    g=r.g
    G,T,k,ki,n,x,a,b,s=(g[j] for j in 'G T k ki nu x a b b1'.split())
    tab=group(r,F['R'],x=1,a=1,b=2,b1=3)
    assert max(tab)==6
    d=2-4*g['b20']+2*g['b02']-g['pp']
    assert tab[6]==ki**2*G*(4*T*b**3-8*n*ki**2*b**3-7*x*x*b*b-16*x*a*b*b-4*x*b*s+4*s*s)+d*x*x*b*b/2
    print('weight-six identity for independent tilt PASS',flush=True)

def boundaries():
    q=End('u');q.extend()
    g=q.g
    j,v,x,b,a,s,y=[g[k] for k in 'J v x b a s y'.split()]
    mp=dict(x=q.zero,v=-j,c=q.zero,K=q.zero)
    for k,h in {**q.F,'R':q.Q}.items():
        if k in ['a','b','s','y','R']:
            assert not q.map(h-(q.R if k=='R' else q.field[k]),**mp)
    q.init()
    G=Fast(q,10);G.solve(False)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    K=[f.subs(dict(X=0,Y=1,V=0,W=0)) for f in G.red]
    res=run(K,['A','B'])
    basis=res['basis'].strip().split(',')
    assert '4096*A^3+768*A^2+48*A+1' in basis
    poly=sp.Symbol('B')
    assert sp.factor(2*poly**3-2304*sp.Rational(1,16)**2-4*poly+3*poly**2+15+5*poly-6)==poly*(poly+1)*(2*poly+1)
    assert '2*B^3-2304*A^2+64*A*B+3*B^2-240*A+5*B-6' in basis
    for i in [-1,0,1]:
        sub=dict(v=q.zero,x=q.zero,b=i*y/4,a=-y/4,K=q.zero)
        F=q.ff
        L=q.map(F['b']-i*F['y']/4,**sub)
        sub['s']=s-L
        for f in [q.R,q.D(L,F),F['a']+F['y']/4]:
            assert not q.map(f,**sub)
        y0=(1+i)*(-1)
        B0=sp.Rational(y0,2)
        assert G.C0.subs(dict(X=0,Y=1,V=0,B=fmpq(int(B0.p),int(B0.q)),A=fmpq(-1,16)))==G.one*fmpq(i,16)
        print('isotropic branch',i,'s shift',sub['s'],flush=True)
    q=End('x');q.extend()
    mp=dict(u=q.zero,v=q.zero,c=q.zero,K=q.zero)
    for k,h in {**q.F,'R':q.Q}.items():
        if k in ['a','b','s','y','R']:
            assert not q.map(h-(q.R if k=='R' else q.field[k]),**mp)
    # Algebraic p,T and independent X. At k=0 the two nonzero-angle
    # limits have a=-1/4,Y=0 or a=-1,dY=-12.
    a,b,s,d,y=[q.g[k] for k in 'a b s d y'.split()]
    F={k:q.map(h,**mp) for k,h in {**q.field,'R':q.R}.items()}
    assert F['b']==s-b
    assert F['s']==(-6*a+d*y/4-5*q.one/2)*b-(4*a+9*q.one/2)*s
    assert F['R'].subs(dict(a=fmpq(-1,4),y=0,b=0,s=0))!=q.zero
    assert not divmod(F['R'].subs(dict(a=-1))-(3+3*b*b-4*b*s+4*s*s),d*y+12)[1]
    print('algebraic components, independent tilt PASS',flush=True)
    print('boundary independence from ell PASS',flush=True)
if __name__=='__main__':
    # Run raw exporter once, assemble the compact rows once.
    r,F=build()
    norm_equation(r,F)
    raw,rows=signed(r,F)
    q=Face()
    q.load((raw,rows))
    bases(q);highest(q,raw,rows);check_polar();boundaries()
    print('G-ALGEBRAIC CASE PASS')
