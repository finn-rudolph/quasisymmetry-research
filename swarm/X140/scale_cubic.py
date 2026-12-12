import sys
import sympy as s
try:
    v,h=s.symbols('v h')
    D=8/h-4*h
    P=-v**3+(4-h**2)*v**2-2*h*D*v-D**2
    print('discriminant',s.factor(s.discriminant(P,v)))
    print('P(Vcrit)',s.factor(P.subs(v,(4-h*h)/3)))
    print('Pprime(Vcrit)',s.factor(P.diff(v).subs(v,(4-h*h)/3)))
    print('Done.')
except Exception as exc:
    print('INCOMPLETE:',exc,file=sys.stderr)
    sys.exit(3)
