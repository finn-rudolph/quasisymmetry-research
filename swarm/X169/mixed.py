"""Mixed positive-time compatibility formulae for the pressure polygon."""
import sympy as s
l,p,q,h,g,d,e=s.symbols('la p q h g d e')
def mp(p,h,d):
    r=h*p+d
    W=r+p*(p+2)*h
    a=r-h
    b=p*h-r/p
    c=b-l*W/p
    v=h+r/p
    return a,b,c,v,W
def forms(p,q):
    k=p+q
    A,B,C,V,W=mp(p,h,d)
    a,b,c,v,w=mp(q,g,e)
    D=2*A*a-B*c-C*b
    R=-2*(V*(a-c)+v*(A-C))
    S=2*(V*(b-a)+v*(B-A))
    T=s.expand(D-k*S/4)
    U=s.expand((D-(1+s.Rational(1,4)*k)*S-R)*k**2/4)
    return T,U
T,U=forms(p,q)
if __name__=="__main__":
    for i,j in ((1,1),(2,2),(3,3),(1,2),(1,3),(2,3)):
        pp={p:i,q:j,h:(s.Symbol('W')-d)/(i*(i+3)),g:(s.Symbol('V')-e)/(j*(j+3))}
        print('p q',i,j)
        print('T',s.factor(T.subs(pp)))
        print('U',s.factor(U.subs(pp)))
