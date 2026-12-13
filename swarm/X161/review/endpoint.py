"""Referee checks at the clock endpoint using the Cartesian pullback."""
from test_poles import (one,zero,g,n,h,E,J,S,R,G,A,A0,B,T,F,d0,z,eps,alpha,u,v,
                        X2,W1,W2,T2,build,sub,prod,red,jet,coeff,rules,pull,
                        get_profiles,solve,traceback,Q)
import sympy as sy

j = J*n
base = dict(k=1,L=-1,**{f'T{i}':1 for i in range(6)})
powers = dict(Q=2,C=3,M=2,N=4)
def inv_j(name):
    return (-J*h)**(3 if name=='N' else 2)

def matrix(rows):
    # z counts explicit H. eps is a variation in U and T. The auxiliary
    # direction v_X has been multiplied by (2-R) in the forced column.
    rules[:]=[eps**2,z**3]
    ep = J*g['b11']+one/2-R+(1-4*R)*T**2
    env = dict(k=one,L=one,X=j*(1+2*eps*T*h),a=j*A,b=-n*A,b02=g['b20']+ep)
    b,c = T,v
    for i in range(6):
        env[f'P{i}'] = red(j**(i+1)*((1-R if i==0 else zero)+eps*u*S**i))
        env[f'T{i}'] = red(j**i*(b+eps*c))
        b,c = -R*b,(S-R)*c+b*u
    eq = {s:red(pull(rows[s],base,powers[s],env,2)*inv_j(s)) for s in 'QCM'}
    r,t,s,gg = sy.symbols('R T S G')
    def convert(f):
        return sy.sympify(str(f).replace('^','**'),locals={'R':r,'T':t,'S':s,'J':sy.I})
    mat=[]
    for name,f in eq.items():
        low = coeff(f,'z',0).derivative('eps')
        a1 = coeff(f.derivative('A'),'z',1)
        a2 = coeff(f.derivative('A'),'z',2)
        assert not a1.subs({'eps':0}) and all(not a1.derivative(i) for i in ('u','v'))
        force = a1.derivative('eps')+(2-R)*a2.subs({'eps':0})
        mat.append(list(map(convert,(low.derivative('u'),low.derivative('v'),force))))
    M=sy.Matrix(mat)
    # Eliminate a common profile direction before specializing the rate.
    dets=[sy.factor(M[[0,i],[0,1]].det()) for i in (1,2)]
    forced=sy.factor(M.det().subs(s,2*r-1)/(2-r))
    assert all(y.free_symbols<={r,t,s} for y in dets+[forced])
    def even(f):
        poly=sy.Poly(sy.expand(f),t)
        assert all(a%2==0 for (a,),d in poly.terms())
        return sum(d*gg**(a//2) for (a,),d in poly.terms())
    minors=[even(dets[0]),even(t*dets[1])]
    forced=even(forced)
    print('QC at R=1',sy.factor(minors[0].subs(r,1)))
    fs=[f.subs(r,1) for f in minors]
    res=sy.factor(sy.resultant(*fs,gg))
    print('R=1 resultant',res)
    assert set(sy.ground_roots(res,s))=={0,1,2,3,4,sy.Rational(3,5),sy.Rational(3,2)}
    assert sy.monic(sy.gcd(*[y.subs(s,0) for y in fs]),gg)==gg
    rr=sy.Rational
    for a,b,d in [(rr(2,3),-1,rr(308,9)),(rr(7,16),rr(1,32),rr(3848229,8388608))]:
        at={r:a,gg:b}
        gcd=sy.monic(sy.gcd(*[y.subs(at) for y in minors]),s)
        print('R,g',a,b,'gcd',gcd,'forcing',forced.subs(at))
        assert gcd==s-3 and forced.subs(at)==d
    f=sy.factor(forced.subs(r,1))
    assert f==3*gg*(gg+1)*(2*gg-1)
    print('R=1 forcing',f)
    for a,b,d in [(rr(1,2),-(2*s-1)**2/16,6),(1,-s*(s-1)/4,2)]:
        m=M.subs({r:a,t:0})
        assert sy.simplify(m[:2,:2]-sy.diag(2*(s-3)/3,b))==sy.zeros(2)
        w=sy.factor(m[[0,2],[0,2]].det().subs(s,2*a-1)/(2-a))
        print('zero spin',a,'diagonal',m[0,0],sy.factor(m[1,1]),'forcing',w)
        assert w==d

def kernel(rows):
    # z is now the leading spin monomial in Z. The t-constant derivative
    # on z is -alpha*u*z^3. Work on the undivided spin equations.
    rules[:]=[z**4]
    env=dict(k=one,L=one,X=j,b02=g['b20']+J*g['b11']-one/2)
    dp,y=u*z*z,z
    def delta(f):
        return -alpha*u*z**2*jet(f)
    for i in range(6):
        env[f'P{i}']=red(j**(i+1)*dp)
        env[f'T{i}']=red(j**i*y)
        dp,y=red(delta(dp)),red(delta(y)+(u*z*z-1)*y)
    q,c=[red(pull(rows[s],base,powers[s],env,0)*inv_j(s)) for s in 'QC']
    print('undivided zero-spin Q,C',q,c)
    assert q==z*z*(6-2*u)
    assert red(c-9*z*q/4)==-(5+alpha)*u*z**3/4

def trajectory(rows,gg):
    # r = w0 t is z here. H/r=W, U=X-r H'/H. Solve the tilt
    # equation for rY before generating the free arclength jets.
    rules[:]=[z**3,T*T-gg]
    W=1+W1*z+W2*z*z
    inv=1-W1*z+(W1*W1-W2)*z*z
    assert red(inv*W)==1
    x=1+2*T*h*z+X2*z**2+T2*z**3
    dp=red(x-1-inv*jet(W))
    numerator=x*x-1-jet(x)+z**4*W**4
    y=red(n*inv**2*(numerator//z)/2)
    assert y.subs({'z':0})==T
    env=dict(k=inv,L=W,X=red(j*x),a=j*(A+A0*z*z),b=-n*(A-A0*z*z),
             c=j*n*B,d=-n*n*B,c3=j*n*n*F,d3=-n**3*F,
             b11=zero,c21=zero,c30=g['c12']+(58*gg**2+8*gg+1)/6,
             **{s:sub(y,E=one*(-Q(1,2)-3*gg)) for s,y in get_profiles().items()})
    for i in range(6):
        env[f'P{i}']=red(j**(i+1)*dp)
        env[f'T{i}']=red(j**i*y)
        dp,y=jet(dp),jet(y)-y
    wt=dict(**base,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
    eq={}
    for name,f in rows.items():
        v=red(pull(f,wt,powers[name],env,2)*inv_j(name))
        assert not coeff(v,'z',0)
        for i in (1,2):
            eq[name+str(i)]=coeff(v,'z',i)
    val=solve(eq,'Q1','W1')
    print('g',gg,'W1',val,'C1',eq['C1'])
    if gg>0:
        assert eq['C1']==-B/2-h/8
        return
    assert eq['C1']==-B/2+(3*d0/4-13*one/2)*h
    eq={s:sub(f,B=zero,d0=one*26/3) for s,f in eq.items()}
    assert eq['M1']==T*h*(3+18*g['b20'])
    eq={s:sub(f,b20=-one/6) for s,f in eq.items()}
    assert eq['N1']==-3*F/5
    eq={s:sub(f,F=zero) for s,f in eq.items()}
    # Evaluate directly in clock time, before using any order-two pivots.
    res=red(eq['N2']+(2*eq['M2']+127*eq['Q2']-56*T*eq['C2'])/15)
    print('clock order two',res)
    assert all(not res.derivative(k) for k in ('T2','X2','W2','W1','A0'))
    assert coeff(res,'A',2)==Q(31,30)
    assert coeff(res,'A',1)==red(T*h*(22*n*g['I2']/15+2*one/45))
    assert res.degrees()[list(g).index('A')]==2
if __name__=='__main__':
    try:
        rows=build()
        matrix(rows)
        kernel(rows)
        for gg in [Q(1,2),Q(-1)]:
            trajectory(rows,gg)
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
