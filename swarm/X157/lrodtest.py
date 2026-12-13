from lrodlead import *
def test():
    r=Reduced()
    J=scaled(r)
    F=scaled(r,mode=1)
    at={b:0,z:0}
    T=J.jacobian([u,b,z]).subs(at)
    for i in range(4):
        print('same shift',i,subst(F[i].subs(at)*T[0,0]-F[0].subs(at)*T[i,0])==0)
    a=s.symbols('a')
    Q=subst(T.extract((0,1,3),(0,1,2)).det(method='domain-ge'))
    pp=s.fraction(s.cancel(Q))[0]
    Q1=s.Poly(pp,u)
    assert all(int(m[0])%2==0 for m,c in Q1.terms())
    F1=sum(c*((1+L/4)*a)**(m[0]//2) for m,c in Q1.terms())
    F1=s.Poly(s.expand(F1),L)
    print('gcd',s.factor(s.gcd_list(F1.all_coeffs())))
    print('at a2',s.factor(F1.as_expr().subs(a,2)))
    for sy in [-1,1]:
        p={x:0,y:sy,u:sy*(2-L/4),b:0,z:0}
        print('stat',sy,s.factor(conj().subs(p)))
        print('J',N(J.subs(p)))
        print('linear',N(J.jacobian([x,u,b,z]).subs(p)),N(F.subs(p)))
if __name__=='__main__':test()
