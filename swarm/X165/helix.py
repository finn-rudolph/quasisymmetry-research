"""Two open P4 families near the resonant helix. Verify all scalar pivots."""
import traceback
from examples import check,s,A,z,v,fmpq

r=s.symbols('r')
Z=s.symbols('Z')


def lower(first):
    check.COMPARE=True
    modes=[(1,1,'U1 V1'),(2,2,'U V')] if first else [(2,2,'U V')]
    ring,coeff=check.conic(fmpq(-1 if first else 2,2),3,modes)
    if first:
        p,rem,_=check.lower(ring,coeff)
        assert not p['U'] and not p['V']
        rem=check.sub(ring,rem,{'U1':ring.z})
        assert set(rem)=={('Q3',0,0),('C32',2,0)}
    else:
        # X164 matched_data, through level four only.
        sub,solve,combine=check.sub,check.solve,check.combine
        p=solve(ring,coeff,[('Q2',2,0),('Q2',2,1)],'b20 b11')
        p=combine(ring,p,solve(ring,sub(ring,coeff,p),[('Q3',-2,0),('Q2',0,0)],'b02 pp'))
        partial=sub(ring,coeff,p)
        p=combine(ring,p,solve(ring,partial,list(partial),'U V c30 c21 c12 I4'))
        assert not p['U'] and not sub(ring,coeff,p)
    loc={'A':A,'Z':1/A,'n':z,'h':1/z,'I2':r*z,'U1':0,'V1':v*z}
    def val(f):
        return s.expand(sum(s.Rational(str(c))*s.prod(loc[k]**int(i) for k,i in zip(ring.names,m) if i)
                            for m,c in f.to_dict().items()))
    pp=s.expand(val(p['pp'])/z**2)
    if not first:
        assert s.expand(pp-((A*A-1)*r**2*z**2+2*r-A/2))==0
        assert s.expand(val(p['V'])/z-(1-2*A*z**2*r**2)/4)==0
        print('matched pp/n^2',pp,'V/n',val(p['V'])/z)
        return
    C=s.expand(val(rem['C32',2,0])/z)
    Q=s.expand(val(rem['Q3',0,0])/z**2)
    assert all(all(i[0]%2==0 for i in f.as_poly(z).monoms()) for f in [C,Q,pp])
    C,Q,pp=[s.expand(f.subs(z**2,Z)) for f in [C,Q,pp]]
    D=7*A*(3*A-2*r)**2+81*A+108*r
    assert s.expand(C-(D*Z/8-7))==0
    Q=s.cancel(Q.subs(Z,56/D))
    assert s.degree(Q,v)==1 and not s.denom(Q).has(v)
    H=s.cancel(Q.subs(v,0))
    J=s.cancel(Q.diff(v))
    assert s.cancel(Q.subs(v,-H/J))==0
    pp=s.cancel(pp.subs(Z,56/D))
    assert s.cancel(pp.subs(A,1)-2*r+s.Rational(7,2))==0
    W=s.expand(D.subs(A,1)/56+(r-1)**2)
    root=21*r*r-22*r-6
    assert s.expand(W-4-root/14)==0
    print('first C/n',s.factor(C),'W^2 at A=1',W)
    print('pp/n^2 at A=1',s.cancel(pp.subs(A,1)))
    for name,f in [('Q at v=0',H),('v pivot',J),('D',D)]:
        rems=[s.rem(u,root,r) for u in s.cancel(f.subs(A,1)).as_numer_denom()]
        assert all(u!=0 for u in rems)
        print(name,'at A=1, numerator and denominator mod 21r^2-22r-6',rems)


def angle():
    # The second-order commutator in the half-cell frame rotation.
    t,u=s.symbols('t u',real=True)
    integrand=(s.sin(2*u)-s.sin(2*t))*s.cos(t)*s.cos(u)
    cross=s.integrate(s.integrate(integrand,(u,0,t)),(t,0,s.pi))
    print('ordered cross integral',cross)
    assert cross==-s.pi/2


if __name__=='__main__':
    try:
        lower(False)
        lower(True)
        angle()
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
