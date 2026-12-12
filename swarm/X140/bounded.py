"""Compatibility on the high energy branch with bounded x."""
import sys
import sympy as s
J,m,x,b,al,c,d,g,h0=s.symbols("J m x b al c d g h0")
V=b*m-2*(J+s.Rational(1,4))*x
# D2 C/C -3Dx +4b al -9x^2 =0 where C^2=J
X=s.cancel(((b*al-2*V*x)/(2*J)-V**2/(4*J**2)+4*b*al-9*x**2)/(4+s.Rational(1,4)/J))
P=3*c*m-3*d*m**2/2-g*m**3/2
B=4*J*(J+1)*x-b*m*(2*J+s.Rational(7,8))-P
def D(q):
    return s.diff(q,J)*V+s.diff(q,m)*al+s.diff(q,x)*X
try:
    eq=s.factor(D(B)+3*b*(h0-6*b*m**2)/4)
    print('X',s.collect(X,x))
    print('eq',s.collect(eq,x))
    eq1=s.cancel(eq).as_numer_denom()[0]
    eq2=s.cancel(D(eq1)).as_numer_denom()[0]
    r=s.resultant(eq1,eq2,x)
    print('degree in m and J',s.Poly(r,m,J).degree_list())
    R=s.Poly(r,m)
    print('m leading',s.factor(R.LC()))
    for i in [0,1,2,-1]:
        print(i,s.factor(R.LC().subs(J,i)))
    print('Done.')
except Exception as exc:
    print('INCOMPLETE:',exc,file=sys.stderr)
    sys.exit(3)
