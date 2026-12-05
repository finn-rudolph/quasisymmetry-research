"""Next two independent transverse forcings at the four candidate ordinary rates."""
import sympy as s
from critical_actual import calculate
from contextlib import redirect_stdout
from io import StringIO

def sympy(y):
    ns={k:s.Symbol(k) for k in y.n.context().names()}
    def num(p): return s.sympify(str(p).replace('^','**'),locals=ns)
    return s.factor(num(y.n)/num(y.d))

def main(engine,level):
    with redirect_stdout(StringIO()):_,mixed=calculate(engine,3,False)
    rr,c,d,tau,e0,chi=s.symbols('r c d tau eta chi')
    b,og,lg,mgg,lff,hF=s.symbols('b omG lGG mGGG lFF hF')
    q4=9*rr**4-192*rr**3+806*rr**2-192*rr+9
    chiv=-(3204*rr**3-67029*rr**2+261916*rr-9111)/13200
    def collapse(p):
        # Except in the quartic direction the two leading profile combinations suffice.
        p=s.factor(p.subs(lff,e0-hF*(og**2+lg)))
        q=p.subs({b:1,og:0,lg:0,mgg:chi})
        assert not s.cancel(p-q.subs(chi,b*(og**3+3*og*lg+mgg)))
        return s.factor(q)
    H=collapse(sympy(mixed[2]['H30']))
    eta0=s.factor(-H.subs({tau:0,e0:0})/H.diff(e0).subs(tau,0))
    print('rate polynomial',s.factor(q4),'eta',eta0,flush=True)
    def mod(p):
        n,d0=s.cancel(p).as_numer_denom()
        return s.factor(s.rem(n*s.invert(d0,q4,rr),q4,rr))
    def at(p,c0,d0):
        return mod(p.subs({c:c0,d:d0,chi:chiv,e0:eta0}))
    bs={'H30':H}
    for k,y in mixed[3].items():
        if k not in ('H30','W30','W31') and y.n:bs[k]=collapse(sympy(y))
    # Evaluate positions only after extracting the minors. At a fixed algebraic rate they
    # are independent over C, so a nonzero evaluated minor is enough.
    for c0,d0 in [(2,3),(3,5)]:
        zero,drv,ta=[],[],[]
        for k,B in bs.items():
            zero.append(at(B.subs(tau,0),c0,d0));drv.append(at(B.diff(rr).subs(tau,0),c0,d0))
            ta.append(at(B.diff(tau).subs(tau,0),c0,d0))
        g=s.factor(s.gcd_list(zero+[q4]));print('zeroth gcd all rows',c0,d0,g,flush=True)
        scan=[mod(drv[i]*ta[j]-drv[j]*ta[i]) for i in range(len(bs)) for j in range(i)]
        print('mixed-direction rank-drop gcd',c0,d0,s.factor(s.gcd_list(scan+[q4])),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1],sys.argv[2])
