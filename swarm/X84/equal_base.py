"""The double initial direction is the exact exponential crossing at A=t=0."""
import sympy as s
from stationary_chart import table
from tie_balance import PROFILE
def main(engine):
    c,d,k=s.symbols('c d k');U=s.Rational(1,8)+k*c;V=s.Rational(1,8)-k*d
    jets={i:s.Symbol(i) for i in PROFILE};jets['omF']=4
    for n in range(7):
        b=str(n) if n else ''
        a=c if not n else U*k**(n-1)
        e=d if not n else V*(-k)**(n-1)
        jets['c'+str(n)]=a;jets['d'+str(n)]=e
        jets['s'+b]=a+e;jets['y'+b]=a-e
    for key in ('C3','W11','W30','W31','H30','H31','H32','H33','H40','H41','H42','H43','H44'):
        z=0
        for h,l,a,fac,coef in table(engine,key):
            if h!=0 or a:continue
            z+=s.Rational(int(coef.p),int(coef.q))*s.prod(jets[n]**i for n,i in fac)
        z=s.factor(z)
        print(key,z,flush=True)
        assert not z
    assert s.expand((16*U-1)**2-1-256*c*k*U)==0
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
