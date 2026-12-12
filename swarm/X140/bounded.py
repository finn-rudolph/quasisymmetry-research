"""Compatibility on the high-energy branch with bounded x, including (43)."""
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

def check(q,label):
    if s.cancel(q)!=0:
        raise ValueError((label,s.cancel(q)))
    print("PASS",label)

def main():
    S_over_C=2*J+s.Rational(1,4)
    a_over_C=D(S_over_C)+(V/(2*J)+3*x)*S_over_C-3*b*m
    check(a_over_C-(V/(2*J)-3*x)/4,'leading a/C')
    check(D(a_over_C)+(V/(2*J)+3*x)*a_over_C+b*al,'leading a prime')
    check(4*J*(16*J+1)*X-(64*J**2*al*b+8*J*al*b-4*b*b*m*m+4*b*m*x-(128*J**2+1)*x*x),
          'equation (43)')
    H=-2*J**2+J+s.Rational(3,16)
    raw=D(H)+2*x*H-2*J*a_over_C-P+b*(-13*m/8+2*m*J)
    check(B-raw,'companion')
    eq=s.cancel(-8*(16*J+1)*(D(B)+3*b*(h0-6*b*m**2)/4))
    assert s.Poly(eq,x,J).degree(x)==2
    print('at J = 0',s.factor(eq.subs(J,0)))
    check(eq.subs(J,0)-(24*x*x-72*b*m*x+7*al*b+24*al*c-24*al*d*m-12*al*g*m*m
                          +84*b*b*m*m-6*b*h0),'regular quadratic at J=0')
    check(s.expand(eq.subs({J:0,x:2*b*m})).coeff(m,2)-12*(3*b*b-al*g),'obstruction')
    # Alternative: the quadratic and its derivative have a common root.
    # Therefore the polynomial resultant must vanish for generic m,J.
    second=s.cancel(D(eq)).as_numer_denom()[0]
    res=s.Poly(s.resultant(eq,second,x),m)
    assert res.degree()==6
    print('resultant, coefficient of m^6 at J=0:',s.factor(res.LC().subs(J,0)))
    check(res.LC().subs(J,0)-124416*(-2*al*g+5*b**2)*(-al*g+3*b**2)**2,
          'alternative resultant')
    print('at alpha*g=3b^2:',s.factor(res.LC().subs(g,3*b**2/al)))
    print('Done.')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
