"""The large-Y limit with B / Y -> 2 on a moving-angle curve."""
from shift_angle import sp,setup


def check():
    S,V=setup()
    a,b,l,t,y,c,m,H,x=V
    e=sp.Symbol('e')
    L=sp.expand(S['l'].subs({m:2*y+8*a,b:a+2-e/y})).coeff(y,1)
    sol=sp.solve(L,e)[0]
    print('angular leading condition',sol)
    for k in ['R','N']:
        d=1 if k=='R' else 2
        h=sp.expand(S[k].subs({H:sp.Rational(7,4),m:2*y+8*a,b:a+2-e/y}))
        z=h.coeff(y,d)
        print(k,'coefficient',sp.factor(z))
        z=sp.collect(sp.expand(z.subs(e,sol)),c)
        print(k,'on L',z)
        print(k,'c coefficient',sp.factor(z.coeff(c)))
        print(k,'at limit',sp.factor(z.subs({l:-2*(a+2),x:1})))
        print(k,'finite t',sp.factor(z.subs({l:0,a:-2})))
        if k=='N':
            assert not sp.expand(z-(x-1)*(2*a**2+8*a+l+8)*(6*a*x+2*c+x-3)/30)
            print('after division',sp.factor(z/(x-1)))
            print('at x=c=1',sp.factor(sp.cancel(z/(x-1)).subs({x:1,c:1,l:-2*(a+2)})))


if __name__=='__main__':check()
