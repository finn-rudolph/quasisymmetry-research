"""Real exclusion on the half-speed family using only C52 beyond level five."""
from ellipse_cert import build
import sympy as sy
A,r,w=sy.symbols("A r w")
def clean(z,guards):
    assert z
    q=sy.Poly(z,*([r,A] if z.has(r) else [A]),domain=sy.QQ)
    for h in guards:
        d=sy.Poly(h,*q.gens,domain=sy.QQ)
        while True:
            a,b=divmod(q,d)
            if b:break
            q=a
    return q.primitive()[1].as_expr()
def sylvester(p,q):
    if sy.degree(p,r)<sy.degree(q,r):p,q=q,p
    a,b=sy.degree(p,r),sy.degree(q,r)
    bound=b*sy.degree(p,A)+a*sy.degree(q,A)
    z=sy.resultant(p,q,r)
    assert z and sy.degree(z,A)<=bound
    for t in range(1,bound+2):
        def rows(f,d,n):
            u=sy.Poly(f.subs(A,t),r)
            v=[u.nth(i) for i in range(d,-1,-1)]
            return [[0]*i+v+[0]*(n-1-i) for i in range(n)]
        M=sy.Matrix(rows(p,a,b)+rows(q,b,a))
        assert M.det(method='domain-ge')==z.subs(A,t)
    f=clean(z,[A,A-1,A+1])
    print('determinant',a+b,'points',bound+1,'after guards',sy.degree(f,A),flush=True)
    return sy.Poly(f,A,domain=sy.QQ)
def substitute(a,p):
    assert all(d<=0 or k in ["A","Ai","I2","om","omi"] for k,d in zip(a.names,p.degrees()))
    env={"A":A,"Ai":1/A,"om":w,"omi":1/w,"I2":w*(A+r)}
    val=0
    for m,c in p.to_dict().items():
        val+=sy.Rational(int(c.p),int(c.q))*sy.prod(t**m[a.idx[k]] for k,t in env.items())
    return sy.cancel(val)
def tests(a):
    h=a.coefficient
    y=sy.factor(substitute(a,h("C52",4)))
    S=A*(r**2+13)-10*r
    print("C52[4]",y,flush=True)
    assert sy.expand(y+2*w**3*(w*w*S-2)/3)==0
    eq=[]
    for tag in [('Q3',0),('C42',0),('Q4',-2)]:
        q=substitute(a,h(*tag))
        p,b=sy.cancel(q).as_numer_denom()
        assert all(t in [A,w] for t,e in sy.factor_list(b)[1])
        o=sy.Poly(p,w)
        j=min(i for (i,),v in o.terms())
        assert all((i-j)%2==0 for (i,),v in o.terms())
        u=sy.cancel(sum(val*(2/S)**((i-j)//2) for (i,),val in o.terms()))
        z,d=sy.cancel(u).as_numer_denom()
        assert not sy.cancel(S**o.degree()/d).as_numer_denom()[1].free_symbols
        z=clean(z,[A,A-1,A+1,S])
        eq.append(z)
        print(tag,'order',j,'degree',sy.degree(z,A),sy.degree(z,r),'polynomial',z,flush=True)
    p,q=[sylvester(eq[0],z) for z in eq[1:]]
    f,g,d=p.gcdex(q)
    assert f*p+g*q==d and 36*d.as_expr()==36*A**2+25
    print('verified Bezout over Q',f.degree(),g.degree(),36*d.as_expr(),flush=True)
if __name__=='__main__':tests(build(2))
