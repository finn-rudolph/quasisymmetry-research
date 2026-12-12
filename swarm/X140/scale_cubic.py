import sys
import sympy as s
try:
    v,h=s.symbols('v h')
    D=8/h-4*h
    P=-v**3+(4-h**2)*v**2-2*h*D*v-D**2
    disc=s.factor(s.discriminant(P,v))
    value=s.factor(P.subs(v,(4-h*h)/3))
    slope=s.factor(P.diff(v).subs(v,(4-h*h)/3))
    print('discriminant',disc)
    print('P(Vcrit)',value)
    print('Pprime(Vcrit)',slope)
    assert s.cancel(disc-256*(h**2-2)**2*(3*h**4+52*h**2-108)/h**4)==0
    assert s.cancel(slope-(h**4+16*h**2-32)/3)==0
    assert s.gcd(s.together(value).as_numer_denom()[0],slope,h)==1
    print('Done.')
except Exception as exc:
    print('INCOMPLETE:',exc,file=sys.stderr)
    sys.exit(3)
