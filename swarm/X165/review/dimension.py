"""Recover the polar system from the exterior derivative on free jets.
Compute the extra H1 column and the four columns spanning it directly
on the homogeneous polynomial field, without tilt chart software.
"""
import sys, traceback
import sympy as s
sys.path[:0]=['swarm/X161/review','swarm/X152']
import disk, rates

def check():
    raw=disk.disk()
    rows=disk.combinations(raw)
    # Borrow the target coefficient ring only. Use C,M in place of C32,Q3.
    r,target=rates.build()
    Y,gi,G,p,x,A,B,H,n,k,L,I,a,b,c,d=r.get('Y Gi G p X A W W1 n k L I2 a b c d')
    red=r.red
    P=p-x
    flow=dict(p=A*p-B*Y,Y=A*Y+B*p,G=2*A*G,Gi=-2*A*gi,k=k*P,L=-L*P,
              X=x*x+n*n*(1-L**4)+2*n*Y*L**2,A=r.g['A1'],W=H,W1=r.g['W2'],
              a=-n*b,b=n*a,c=-2*n*d,d=2*n*c)
    def D(F):
        return red(sum((F.derivative(u)*v for u,v in flow.items()),r.z))
    def evaluate(F):
        env=dict(r.g)
        for sym,v in [('P',p),('T',Y)]:
            for i in range(4):
                env[sym+str(i)]=v
                if i<3:v=D(v)
        assert all(t in env or e<=0 for t,e in zip(disk.names,F.degrees()))
        return red(F.compose(*(env.get(t,r.z) for t in disk.names)))
    Q2=evaluate(rows['Q'])
    assert Q2.derivative('A1')==8*G/3
    flow['A']=red(-Q2.subs({'A1':0})*3*gi/8)
    C=evaluate(rows['C'])
    assert C.derivative('W2')==-G
    flow['W1']=red(C.subs({'W2':0})*gi)
    assert not evaluate(rows['Q']) and not evaluate(rows['C'])
    q=evaluate(rows['M'])
    assert (flow['A'],flow['W1'],q)==(r.d['A'],r.d['W1'],target)
    print('Q,C,M polar flow identical to raw reconstruction',len(flow['A']),len(flow['W1']),len(q))
    assert flow['W1'].derivative('d')==-gi/2
    # Check the algebraic G solve by applying D directly to 2AG=DG.
    U,V,J,Z,F=r.get('A1 A2 A3 A4 A5')
    val=red((P*U+J)*gi/2)
    derivative=V*P**2+2*P*Z+F+U*D(P)
    expr=red(4*(derivative-4*A*A*G-2*G*flow['A']))
    expr=r.sub(expr,A=val)
    b11=r.g['b11']
    K=k*k
    d0=2-4*r.g['b20']+2*r.g['b02']-r.g['pp']
    assert expr.derivative('W')==red(-(4*U+2*K)*Y-4*n*L**2*G)
    assert expr.derivative('X')==red(2*(4*V-2*U+d0*K)*x+
        (-8*V+6*U-4*G+4*I**2-6*K-(2*U+K)*U*gi)*p+12*b11*Y+6*n*K*b11-8*Z-2*J)
    assert expr.derivative('a')==2*p and expr.derivative('b')==2*n
    print('angular denominator, tilt and first oscillator coefficients agree')
    # Principal system, with G replaced by p^2+Y^2 only after normalization.
    R=red(q*k*k*gi)
    off=dict.fromkeys('abcd',0)
    principal={}
    for label,poly,deg in [('A',flow['A'],2),('W1',flow['W1'],3),('R',R,4)]:
        old=poly.subs(off)
        change=poly-old
        linear=r.z
        principal[label]=r.z
        for F,forced in [(old,False),(change,True)]:
            for m,t in F.to_dict().items():
                e=dict(zip(r.names,m))
                order=deg-sum(e[u] for u in ['X','p','Y','A','W'])-2*e['W1']-2*e['G']
                inv=e['Gi']
                kt=e['k']-e['L']
                assert kt%2==0 and order>=0
                term=r.R.term(t,m)
                if not forced:
                    if order==inv==0:
                        assert kt==0
                        principal[label]+=term
                    continue
                assert e['G']==0 and order+2*inv>=2
                if order==0:assert inv and e['X']+e['p']+e['Y']
                lag=inv-kt//2
                shift=max(-lag,0)
                assert order>=2*shift
                if order==2*shift and lag+shift==0:assert label=='R' and e['a']
                if order+inv-shift<=1:
                    assert label=='R' and order==shift==lag==0 and inv==1
                    linear+=term
        print(label,'changes',len(change),'linear in y before division by a*K/(nG)',linear)
        principal[label]=principal[label].compose(*(dict(G=p*p+Y*Y,X=r.one).get(key,r.g[key]) for key in r.names))
    # Directional derivative at u=1, including normalization. The factor
    # multiplying y is propagated in the same moving field as the old rows.
    dp=A*p-B*Y-p
    dy=A*Y+B*p-Y
    D0={'p':dp,'Y':dy,'A':principal['A']-A,'W':H-B,'W1':principal['W1']-2*H}
    def delta(P):
        return sum((P.derivative(t)*u for t,u in D0.items()),r.z)
    def symbolic(poly,env):
        return s.expand(sum(s.Rational(str(co))*s.prod(env[t]**j for t,j in zip(r.names,ex) if j)
                            for ex,co in poly.to_dict().items()))
    u=s.Symbol('u')
    alpha=-u/(1+4*u)
    chart=dict(p=u,Y=-s.I*u,A=alpha,W=s.I*(alpha+2*u),
               W1=s.I*(u/2+alpha/2+2*u*alpha-2*alpha**2-4*u**2))
    pt={t:z.subs(u,1) for t,z in chart.items()}
    F=principal['R']
    extra=linear.subs({'X':1,'k':1,'Gi':1,'h':1,'a':1})
    assert s.cancel(symbolic(extra,chart)-12*s.I*u**3)==0
    mat=[]
    for i in range(8):
        assert not symbolic(F,pt)
        mat.append([symbolic(F.derivative(name),pt)*sign for name,sign in
                    zip(['A','W','W1','Y'],[1,s.I,s.I,-s.I])]+[symbolic(extra,pt)])
        if i<7:
            F=delta(F)
            extra=delta(extra)+2*(p-1-A)*extra
    mat=s.Matrix(mat)
    sol=s.linsolve((mat[:,:4],mat[:,4]))
    print('H1 ranks',mat[:,:4].rank(),mat.rank(),'solution',sol)
    assert mat.rank()==mat[:,:4].rank()==4

if __name__=='__main__':
    try:
        check()
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
