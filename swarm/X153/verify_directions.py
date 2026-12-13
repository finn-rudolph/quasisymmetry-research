"""Checks for the classification of poles of G over generic k."""
from directions import *
from angular import Angular
from isopoint import IsoPoint
from tpole import Pole
from hnormal import sp,expr
from itertools import combinations
from raw_fixed import fixed_test
def families():
    # Check the three families of X151/principal_check.py on the pulled-back quartic.
    ctx,names,R,D,field=quartic()
    x,p,t,a,b,s=sp.symbols('x p t a b s')
    env=dict(zip(names,[x,p,t,a,b,s]))
    fs=[sp.sympify(str(f),locals=env) for f in field]
    row=sp.sympify(str(R),locals=env)
    def lie(h):return sp.expand(sum(h.diff(z)*f for z,f in zip(env.values(),fs)))
    j=sp.I
    for mp,g,vs in [
        ({x:0,p:0,t:0},s**2+4*a**4,[s,a,b]),
        ({x:0,a:0,s:-2*p*b},(b+2*t)**2-2*(p*p+t*t),[b,p,t]),
        ({t:-j*p,b:j*(a+2*p),s:j*(fs[3]-4*p*p)},4*a*p+a*x+p*x,[x,p,a])]:
        for h in [row,lie(g)]+[lie(z-v) for z,v in mp.items()]:
            assert sp.reduced(sp.expand(h.subs(mp)),[g],*vs,extension=j)[1]==0
    print('three X151 families, tangency and quartic PASS',flush=True)
def rankbound():
    for prime in [65521,65519]:
        vals=degree(9,prime)
        assert vals['dim'].strip()=='1' and vals['mult'].strip()=='16'
        assert sum(map(int,vals['hilb'].strip().split(',')))==16

def fixed():
    ctx,names,R,D,field=quartic()
    x,p,t,a,b,s=ctx.gens()
    for case in [dict(p=1),dict(p=0,t=1),dict(p=0,t=0,x=1)]:
        rate=field[1] if case.get('p') else field[2] if case.get('t') else ctx.constant(1)
        forms=[R]+[h-(2 if i==5 else 1)*z*rate for i,(z,h) in enumerate(zip(ctx.gens(),field))]
        vs=[nm for nm in names if nm not in case]
        B=basis([h.subs(case) for h in forms],vs)['basis'].strip().split(',')
        if case.get('p'):
            assert {'2*b+s','x*s+2*a*s','a^2*s-a*s','t*s^2+2*a*s+4*s'}<=set(B)
        elif case.get('t'):assert set(B)=={'s','b','a^2','x*a','x^2'}
        else:assert set(B)=={'s','b','a'}
    for x0,a0 in [(0,fmpq(2,3)),(1,1)]:
        env=dict(x=x0,a=a0,p=1,b=0,s=0)
        q=R.subs(env)
        print('stationary',x0,a0,'quartic',q,flush=True)
        assert q==(q.subs(dict(t=0))*(1+117*t*t/145) if not x0 else q.derivative(2).derivative(2)*t*t/2)
        assert q
    assert R.subs(dict(x=0,a=0,p=1,b=0,s=0))==32*(t*t-1)

def vertical():
    q=Chart('a');g=q.g
    j,x,u,v,b,s,y,m,z,c=[g[k] for k in 'J x u v b s y m z c'.split()]
    sh=lambda f:q.map(f,s=s+2*j)
    F={k:sh(f) for k,f in q.field.items()}
    R=sh(q.R)
    ns='x u v s c z'.split()
    wt={k:1 for k in ns}
    for f in [R]+[F[k] for k in ns]:assert min(q.parts(f,wt),default=1)>=1
    assert F['b'].subs({k:0 for k in ns})==2*(b+j)
    assert F['u'].subs(dict(x=0,c=0,z=0,u=0,v=0))==0
    rows=[]
    for i in range(7):
        rows.append([expr(q,R.derivative(q.idx[k]).subs({h:0 for h in ns+['m','b']}),{'J':sp.I}) for k in ns[:4]])
        R=q.cut(q.D(R,F),1,wt)
    print('vertical rank',sp.Matrix(rows).rank(),flush=True)
    assert sp.Matrix(rows).rank()==4
    q=Chart('b');g=q.g
    zero=dict(u=0,v=0,c=0,z=0)
    wt={'x':1,'a':1,'s':1}
    for nm in ['x','a','s','y','m','R']:
        f=(q.R if nm=='R' else q.field[nm]).subs(zero)
        assert min(q.parts(f,wt),default=8)>=(1 if nm in ['y','m'] else 2)
    wt.update(u=1,v=1,c=1,z=1)
    for nm,f0 in [('u',-g['v']),('v',g['u']),('R',4*g['v'])]:
        h=q.R if nm=='R' else q.field[nm]
        assert q.cut(h.subs(dict(m=0,c=0,z=0)),1,wt)==f0
    print('vertical b=1 jets PASS',flush=True)

def iso():
    q=IsoPoint();q.init();q.series(9)
    P,Y,W=sp.symbols('x m z')
    L={i:expr(q,h) for i,h in q.rems.items()}
    assert L[5]==sp.Rational(7393,2484)*P*Y
    assert L[6].diff(W)==-sp.Rational(3,4)
    V=W+4*L[6]/3
    h8=L[8].subs(W,V).subs({P:0,Y:1})
    h9=L[9].subs(W,V).subs({P:1,Y:0})
    assert h8.is_Rational and h9.is_Rational and h8 and h9
    print('remaining singular isotropic obstructions',h8,h9,flush=True)
    M=q.M;U=q.L
    V=sp.Matrix.vstack(*[U*M**i for i in range(7)])
    assert V[:,[0,1,2,3,4,6]].rank()==4
    d=sp.Symbol('d')
    h=sp.Matrix([d/36+sp.Rational(1,48),d/36+sp.Rational(1,48),d/18+sp.Rational(5,48),sp.Rational(1,48)-d/18,d/18-sp.Rational(1,48),1,0])
    assert ((M+2*sp.eye(7))*h).applyfunc(sp.expand).is_zero_matrix
    assert sp.expand((U*h)[0])==(4*d+9)/4
    assert (M-sp.eye(7)).rank()==6 and (M+3*sp.eye(7)).rank()==6
    # With y=0 the only two tangents have rates 1 and -3.
    # Cutting further by U-V=0 retains exactly the positive one.
    zero_y=sp.eye(7)[5,:]
    equal=sp.eye(7)[0,:]-sp.eye(7)[1,:]
    K=V.col_join(zero_y)
    assert K.col_join(equal).rank()==6
    for rate in (1,-3):
        f=K.col_join(M-rate*sp.eye(7)).nullspace()
        assert len(f)==1 and ((equal*f[0])[0]==0)==(rate==1)
    assert sp.factor(M.charpoly().as_expr())==sp.sympify('(lambda1-1)*(lambda1+2)*(lambda1+3)*(lambda1+6)*(4*lambda1**3+12*lambda1**2-lambda1-12)/4',locals={'lambda1':M.charpoly().gen})

def torsion():
    q=Pole('v');q.make()
    g=q.g
    x,a,u,b,s,z,L,P,M=[g[k] for k in 'x a u b s z K H Pi'.split()]
    wt=q.wt
    R=q.parts(q.R);rho=q.parts(q.field['s'])
    assert min(R)==2 and 3 not in R and R[2].derivative(q.idx['b'])==8
    assert min(rho)==2 and 3 not in rho and rho[2]==-5*x*x/2-13*x*a/2-5*z
    B=b-R[2]/8
    assert B.derivative(q.idx['s'])==0
    for k,h in q.field.items():
        if k!='s':
            deg=q.parts(h)
            assert min(deg,default=99)>=wt.get(k,0)+1 and wt.get(k,0)+2 not in deg
    assert q.parts(q.field['b'])[3]==s-a*b
    F={k:q.map(q.parts(q.field[k])[wt[k]+1],b=B) for k in ('x','u','a','z')}
    print('first field',F,flush=True)
    f=rho[2];rows=[]
    for i in range(7):
        rows.append(f.subs({'x':1}));f=q.D(f,F)
    assert basis(rows,['u','a','z'])['basis'].strip()=='1'
    F0={k:h.subs(dict(x=0,z=0)) for k,h in F.items()}
    S=q.D(B,F0).subs(dict(x=0,z=0))+a*B.subs(dict(x=0))
    Q4=q.map(rho[4].subs(dict(x=0,z=0,c=0,m=0)),b=B.subs(dict(x=0)),s=S)-q.D(S,F0)
    print('pure degree four defect',Q4,flush=True)
    assert F['x']==x*x-x*a+2*z and F['a']==x*u/2+x*a/2+2*u*a-3*a*a+3*z/2
    assert F['z']==(2*x-2*u-a)*z
    FF={'u':F0['u'],'a':F0['a'],'K':-2*a*L,'H':(2*u-4*a)*P+2*a*z+u*L/2,'z':-(2*u+a)*z}
    f=-5*L/2-13*P/2-5*z+M*Q4
    h=[]
    for i in range(7):
        h.append(f);f=q.D(f,FF)
    for case in [dict(a=0,u=1),dict(a=1,K=0)]:
        cols=[j for j in ['K','H','z','Pi'] if j not in case]
        G=sp.Matrix([[expr(q,f.derivative(q.idx[j]).subs(case)) for j in cols] for f in h])
        if 'u' in case:
            det=G[:4,:].det()
            print('a=0 determinant',det,flush=True)
            assert det!=0
        else:
            minors=[G[[0,1,i],:].det() for i in range(2,7)]
            gcd=sp.gcd_list(minors)
            print('a!=0 gcd',gcd,flush=True)
            assert gcd.is_Rational and gcd
def main():
    families();fixed();fixed_test()
    q=Angular('u');q.first();q.test()
    vertical();iso();torsion();rankbound()
    print('DIRECTION TESTS PASS')
if __name__=='__main__':main()
