"""Euler limits on the B-nonzero moving-angle curve."""
from first_p import sp,expr
from shift import load


def setup():
    q=load()
    a,b,l,t,y,c,m,H=sp.symbols("a b l t y c m H")
    # b=bt, l=st, c=(-F/B)/t, x=1/t^2
    x=sp.Symbol("x")
    S={}
    for nm,scale,p in [('a',1,q.FF['a']),('l',t,q.FF['s']),('R',1/t**2,q.R0),('N',1/t**2,q.N0)]:
        z=sp.cancel(expr(q,p,dict(v=t,b=b/t,s=l/t,u=0,z=0,c=-m*t*c))*scale)
        z=sp.expand(z).subs(t**2,1/x)
        assert not z.has(t)
        if nm=='l':z=sp.expand(z*x)
        S[nm]=z
    return S,(a,b,l,t,y,c,m,H,x)


def check():
    S,V=setup()
    a,b,l,t,y,c,m,H,x=V
    e=sp.Symbol('e')
    big={a:1,b:3,l:-15,y:-8,m:-8,c:-2,x:0}
    print('large',[(k,sp.factor(h.subs(big))) for k,h in S.items()])
    assert sp.expand(S['R'].subs(big)-16*(4*H-1))==0
    assert sp.expand(S['N'].subs(big)+128*(4*H-1)/15)==0
    for k,h in S.items():
        print('m=2/3',k,sp.factor(h.subs({a:sp.Rational(2,3),b:0,l:0,m:0,y:0})))
        cc=sp.Symbol('F')
        u=h.subs(c,-cc/m).expand()
        print('m=2/3 with F/t',k,sp.factor(u.subs({a:sp.Rational(2,3),b:0,l:0,m:0,y:0})))
        if k=='N':
            assert not sp.expand(u.subs({a:sp.Rational(2,3),b:0,l:0,m:0,y:0})+4096*x/243)
        if k=='a':continue
        print(k,'W0',sp.collect(sp.expand(h.subs(m,2*y+8*a)),y))
        # y(v+2)=e; hence q=a+2-e/y
        z=sp.expand(h.subs({m:2*y+8*a,b:a+2-e/y}))
        if k=='R':
            assert not sp.expand(z.coeff(y,2)+(4*H-7)*(x-1)/2)
        for i in [3,2,1,0]:
            p=z.coeff(y,i)
            if p:print('power',i,sp.factor(p))
    print('done',flush=True)


if __name__=='__main__':check()
