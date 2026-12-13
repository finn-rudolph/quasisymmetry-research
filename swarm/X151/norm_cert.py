"""Ordinary case of Theorem M. Derive the faces from the exporter and
verify algebraic checks at p infinity followed by k infinity."""
from norm_faces import *
from pole7 import build
from math import factorial
m,b,L=sy.symbols("m b L")
def check(src):
    h,F=signed(*src)
    wt=dict(x=1,**{f'R{j}':1+j for j in range(9)},**{f'q{j}':-1+j for j in range(9)})
    H={}
    for name,deg in zip(('Q','C','M','N'),(2,3,4,5)):
        grouped=group(h,F[name],**wt)
        assert max(grouped)==deg
        H[name]=grouped[deg]
        if name in ('C','M'):
            for u in (1,2):
                wt2=dict(x=1,**{f'{v}{j}':u*j for v in ('R','q') for j in range(9)})
                assert max(group(h,F[name],**wt2))<=deg*u
    P=convert(h,H)
    P={j:sy.expand(val.subs({k:1,n:1})/(J if j=='C' else 1)) for j,val in P.items()}
    for name,f in P.items():
        print(name,'normalized',len(str(f)),flush=True)
        assert J not in f.atoms()
    r1,r2,r3,f1,f2,f3=sy.symbols("r1 r2 r3 f1 f2 f3")
    ee=1+2*a
    q1=(1-y)*a-g*w
    q2=(1-y)**2*b+(w-y**2)*a-2*w*q1-r2*g
    t=sy.expand(3*P['Q'].xreplace({r1:w,f1:q1,f2:q2}))
    assert sy.expand(t-(2*ee*w-8*a+4*b-(8*b-6*a+4*g-4*z+6)*y-(2*a-4*b-d)*y**2))==0,t
    print('Q',t,flush=True)
    # quadratic case: w=-L*y^2+..., normalized angular velocity
    # y has leading derivative L*y^3, coefficients differentiated at cost one y.
    r,q=sy.S.One,g
    env={}
    for j in range(1,4):
        r,q=sy.expand(L*y**3*r.diff(y)-j*L*y**2*r),sy.expand(L*y**3*q.diff(y)-(j-2)*L*y**2*q)
        env[sy.Symbol(f'r{j}')]=r
        env[sy.Symbol(f'f{j}')]=q
    assert sy.expand(P['C'].xreplace(env)).coeff(y,6)==-2*g*L**3
    print('C sixth',-2*g*L**3)
    # powers in y at a pole at k=infinity
    env={sy.Symbol(f'r{j}'):sy.rf(1+m,j)*y**j for j in range(1,5)}
    env.update({sy.Symbol(f'f{j}'):g*sy.rf(-a-1-m,j)*y**j for j in range(1,5)})
    pole=[sy.expand(P[j].xreplace(env)) for j in ('Q','C','M')]
    top=[]
    for j,f in enumerate(pole,2):
        v=sy.Poly(f.coeff(g),y)
        t=sy.Poly(f.subs(g,0),y)
        assert v.degree()==j and t.degree()==(j if j==2 else j-1)
        top.append(sy.factor(v.LC()))
        print('pole',j,'g',top[-1],'independent',sy.factor(t.LC()),flush=True)
    assert sy.expand(3*top[0]-2*a*(2*a-1))==0
    assert sy.expand(4*top[1]-(a-2)*(2*a-7)*(a+2*m+2))==0
    assert sy.expand(top[2].subs(a,2)+3*(m+1)*(m+3))==0
    u=sy.Symbol("u")
    for i in range(3):
        t=sy.cancel(pole[i].subs({a:2-m,d:0,g:u/y,z:0})/y**(1+i))
        pole[i]=sy.factor(sy.limit(t,y,sy.oo))
        print("balanced",i,pole[i],flush=True)
    d1,d2=[sy.factor(sy.resultant(pole[1],pole[i],u)) for i in (0,2)]
    print("balanced resultants",d1,d2,flush=True)
    assert sy.gcd(d1,d2).is_number
    # stationary case
    env={sy.Symbol(f'r{j}'):factorial(j)*w**j for j in range(1,6)}
    env.update({sy.Symbol(f'f{j}'):g*sy.prod((1-y)*a+(i-1)*w for i in range(j)) for j in range(1,6)})
    H0=[sy.expand(P[t].subs(z,0).xreplace(env)) for t in ('Q','C','M','N')]
    for iszero in (False,True):
        vals={y:0} if iszero else {w:y}
        var=w if iszero else y
        PP=[sy.expand(f.subs(vals)) for f in H0]
        pole=[h.coeff(g) for h in PP[:3]]
        v=sy.gcd_list([sy.resultant(pole[0],h,var) for h in pole[1:]],a)
        print("stationary",vals,"pole gcd",sy.factor(v),flush=True)
        assert sy.Poly(v,a).monic().as_expr()==(a**3 if iszero else a-rat(2,3))
        finite=[sy.factor(h.subs(a,2)) for h in PP]
        if not iszero:
            finite=[sy.cancel(sy.resultant(finite[0],q,d)/y**2) for q in finite[1:]]
        v=sy.gcd_list([sy.resultant(finite[0],q,g) for q in finite[1:]],var)
        print("finite gcd",sy.factor(v),flush=True)
        assert sy.Poly(v,var).monic().as_expr()==sy.expand(w**2*(w+1)*(w+2) if iszero else y**2)
        if iszero:
            assert sy.expand(3*finite[0]-2*w*(4*g+1))==0
            assert sy.expand(finite[1].subs(w,0)+2*(4*g+1))==0
    print("ordinary checks passed",flush=True)
if __name__=='__main__':check(build())
