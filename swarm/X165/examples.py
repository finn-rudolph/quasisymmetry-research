"""A P4 first harmonic and the four-row specialization on a clock curve.

Use X152's direct recurrence in its real conic ring. Enable the
coefficient-by-coefficient Q5 comparison, then compare again with the
uncombined Cartesian polynomials of X162 after the explicit substitution.
"""
import sys
import traceback
import sympy as s
from flint import fmpq
sys.path[:0]=['swarm/X152','swarm/X162','.']
import check
import cartesian

A,z,v,w=s.symbols('A n v w')
q=s.Rational


def cartesian_on_curve(r):
    S,a,n,k,h,I,U,V,U3,V3,Ua,Va=r.get('S A n k L I2 U1 V1 U3 V3 Ua Va')
    K=k*k
    p,y=-3*n*S/2,3*n*(h*h-a)/2
    ax=K-a
    ay=K*S
    mp=dict(k=k,ki=h,nu=n,ni=r.h,x=-n*S,a=-V*ay,b=V*ax,
            a3=-Va*ay,b3=Va*ax)
    for k0 in ('c','d','c3','d3','c03','j2','j4'):
        mp[k0]=r.z
    for i in range(13):
        mp['P%d'%i]=p
        mp['T%d'%i]=y
        p,y=r.D(p),r.D(y)
    assert not r.red(r.D(mp['a'])+n*mp['b'])
    assert not r.red(r.D(mp['b'])-n*mp['a'])
    assert not r.red(r.D(k)-(mp['P0']-mp['x'])*k)
    assert not r.red(r.D(mp['x'])-mp['x']**2-n*n*(1-h**4)-2*n*h*h*mp['T0'])
    rows={}
    for name,f in cartesian.raw().items():
        values=[]
        for t,d in zip(cartesian.names,f.degrees()):
            if d>0:
                assert t in mp or t in r.p,t
            values.append(mp.get(t,r.g.get(t,r.z)))
        rows[name]=r.red(f.compose(*values))
    return check.coefficients(r,rows)


def joint():
    check.COMPARE=True
    r,c=check.conic(fmpq(-1,2),4,[(1,1,'U1 V1'),(2,2,'U V'),(3,1,'Ua Va'),(3,3,'U3 V3')])
    print('X152 and Q5 raw shapes and rows agree')
    profiles,rem,_=check.lower(r,c)
    assert profiles['U']==profiles['V']==r.z
    coeff=cartesian_on_curve(r)
    fixed=dict.fromkeys('U1 U V Ua U3 V3'.split(),r.z)
    assert coeff==check.sub(r,c,fixed)
    print('Cartesian raw comparison for all six rows with chosen phases passed')
    off=dict.fromkeys('e40 e31 e22 e13 e04 pp2'.split(),r.z)
    residual=check.sub(r,coeff,{k:r.sub(t,**fixed) for k,t in profiles.items()})
    src={'A':A,'Z':1/A,'n':z,'h':1/z,'I2':3*A*z/2,'U1':0,'V1':v*z,'Va':w*z**3}
    def val(f):
        return sum((s.Rational(str(c))*s.prod(src[k]**int(i) for k,i in zip(r.names,m) if i)
                    for m,c in f.to_dict().items()),s.S.Zero)
    def scaled(f,d=0):
        f=s.expand(z**(8-d)*val(f))
        assert not f.has(z) or all(i[0]%2==0 for i in f.as_poly(z).monoms())
        return s.factor(f.subs(z**2,56/(243*A))*(243*A/56)**4)

    vv=(117181*A**2-136864)/(243*(219*A**2+28))
    def sub(f):
        return s.factor(f.subs(v,vv))
    def specialize(f,a2):
        top,bot=s.cancel(f).as_numer_denom()
        den=s.rem(bot,A**2-a2,A)
        assert not den.has(A) and den!=0
        return s.cancel(s.rem(top,A**2-a2,A)/den)
    a2=q(112,85)
    b2=q(5308912,2419885)
    print('v =',vv)
    assert specialize(vv,a2)==q(1972,8649)
    assert specialize(vv,b2)==q(36,37)
    for k,y in profiles.items():
        if not y: continue
        f=sub(scaled(y,1 if k=='I4' else 0))
        den=s.factor(f.as_numer_denom()[1])
        assert all(h in [A,219*A**2+28] for h,_ in s.factor_list(den)[1])
        if k=='pp':
            assert s.cancel(f-28*(85*A**2-112)/(6561*A**2))==0
        if k=='I4':f=s.factor(f/A)
        print(k if k!='I4' else 'I4/(A*n)',f,'at zero pressure slope',specialize(f,a2))
    print('checking P4 residuals')
    assert {k for k in residual if k[0] in {"Q2","Q3","C32"}}=={("Q3",0,0),("C32",2,0)}
    assert s.cancel(val(residual["C32",2,0])/z-243*A*z**2/8+7)==0
    for key,y in residual.items():
        if key[0] in ('Q2','Q3','C32'):
            f=scaled(y,1 if key[0]=='C32' else 2)
            print(key,f)
            assert sub(f)==0

    c43={k:sub(scaled(r.sub(y,**off),3)) for k,y in residual.items() if k[0]=='C43'}
    c43={k:f for k,f in c43.items() if f!=0}
    print('C43/n^3 residuals at e=pp2=0',c43)
    assert set(c43)=={('C43',2,1),('C43',4,1)}
    assert s.cancel(c43['C43',4,1]-(36-37*vv)/30)==0
    # The coefficient at k^4 S is independent of the free quartics.
    assert not any(r.diff(residual['C43',4,1],name) for name in off)
    W=s.solve(c43['C43',2,1],w)[0]
    assert s.cancel(c43['C43',2,1].subs(w,W))==0
    assert specialize(c43['C43',4,1],b2)==0
    print('C43 lift at A^2',b2,'v',specialize(vv,b2),'Va/(A n^3)',specialize(W/A,b2))
    for name,order,want in [('C42',3,-(36-7*vv)/10),('Q4',4,(36+38*vv)/5)]:
        f=residual[name,4,0]
        assert not any(r.diff(f,k) for k in off)
        got=sub(scaled(f,order))
        print(name,'[4,0]/n^%d'%order,got,'at lift',specialize(got,b2))
        assert s.cancel(got-want)==0 and specialize(got,b2)!=0


if __name__=='__main__':
    try:
        joint()
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
