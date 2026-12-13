"""Half-speed cubic P5 point. Exact polynomial identities and an isolating box."""
from conic_cert import data, normalized, expr, determinant, A, v, W, s
from flint import arb, ctx, fmpq

def sturm(p):
    # Count distinct real roots in A>1 without a numerical root finder.
    chain=p.sturm()
    def variations(seq):
        seq=[s.sign(u) for u in seq if u!=0]
        return sum(1 for i in range(len(seq)-1) if seq[i]!=seq[i+1])
    l=variations([y.eval(1) for y in chain])
    h=variations([y.LC() for y in chain])
    print('Sturm length, variations at 1 and +infinity',len(chain),l,h,flush=True)
    return l-h

def horner(f,alpha):
    u=arb(0)
    for h in f.all_coeffs():
        u=u*alpha+ball(h)
    return u

def ball(x):
    c=s.Rational(x)
    return arb(fmpq(int(c.p),int(c.q)))

def value(y,alpha,beta,w):
    """Ball evaluation of an expression Laurent in A,W and polynomial in v."""
    total=arb(0)
    for term in s.Add.make_args(y):
        powers=term.as_powers_dict()
        c,prod=term,arb(1)
        for x,z in [(A,alpha),(v,beta),(W,w)]:
            e=int(powers.get(x,0))
            c/=x**e
            prod*=z**e
        total+=prod*ball(c)
    return total

def complete():
    f,out=data(2,level6=False)
    F,G=out['F'],out['G']
    # All remaining constraints are multiples of the Q3 condition, or G itself.
    cnt=0
    for key,p in f.eqs.items():
        z=normalized(f,p)
        if not z:continue
        cnt+=1
        if key==('Q4',-2,0):
            assert z==G
            continue
        assert z.free_symbols <= {A,v},(key,z.free_symbols)
        assert s.rem(z,F,A,v,domain=s.QQ)==0,key
    print('nonzero constraints after Q2, all covered by F,G',cnt,flush=True)
    res=determinant(F,G)
    guard=s.Poly(A**7*(A**2-1)**4*(4*A**2+9),A,domain=s.QQ)
    P=res.exquo(guard).primitive()[1]
    if P.LC()<0:P=-P
    print('primitive root polynomial',P.as_expr(),flush=True)
    assert P.degree()==28 and P.gcd(P.diff()).degree()==0
    assert P.eval(1)!=0 and sturm(P)==1
    # The last nonconstant subresultant is linear in v. Verify the common root
    # by direct substitution in both polynomials in the quotient by P.
    seq=s.subresultants(F,G,v)
    q=s.Poly(seq[-2],v)
    assert q.degree()==1
    a,b=[s.Poly(y,A,domain=s.QQ) for y in q.all_coeffs()]
    u=a.invert(P)
    assert (u*a).rem(P).as_expr()==1
    h=(-b*u).rem(P)
    def subst(z):
        y=s.Poly(0,A,domain=s.QQ)
        for c in s.Poly(z,v).all_coeffs():
            y=(h*y+s.Poly(c,A,domain=s.QQ)).rem(P)
        return y
    assert subst(F).is_zero and subst(G).is_zero
    print('subresultant degrees in v',[s.degree(y,v) for y in seq],flush=True)
    print('verified a*v+b=0 with a invertible, F=G=0 modulo P',flush=True)
    # Refine by bisection using only exact rational signs.
    l,r=s.Rational(2051,1000),s.Rational(2052,1000)
    flip=s.sign(P.eval(l))
    assert flip and flip*s.sign(P.eval(r))==-1
    for _ in range(230):
        mid=(l+r)/2
        val=flip*P.eval(mid)
        if val>0:l=mid
        elif val<0:r=mid
        else:l=r=mid;break
    ctx.prec=280
    alpha=ball((l+r)/2)+arb(0,ball((r-l)/2))
    beta=-horner(b,alpha)/horner(a,alpha)
    assert ball("2.0514")<alpha<ball("2.0515")
    assert ball("1.1700")<beta<ball("1.1701")
    w=(alpha*(beta*beta+5)+6*beta)**(-1)
    w=w.sqrt()
    assert ball("0.2231")<w<ball("0.2232")
    # Input data for the spatial test. Laurent expressions in the profiles
    # are evaluated directly from the solved pivot table, retaining c03.
    print('A',alpha.str(28),'v',beta.str(28),'omega',w.str(28),flush=True)
    print('I2',((alpha+beta)*w).str(28),flush=True)
    return f,alpha,beta,w

def main():
    f,alpha,beta,w=complete()
    for name in ('pp','bC'):
        y=expr(f,f.sub[name])
        print(name,'free variables',sorted(map(str,y.free_symbols)),flush=True)
        for sign in (1,-1):
            total=value(y,alpha,beta,w*sign)
            print(name,'sign',sign,total.str(28),flush=True)
            if name=='pp':
                assert ball('0.1794')<total<ball('0.1795')
            else:
                assert ball('0.9005')<total*sign<ball('0.9006')
    print('PASS P5 SURVIVOR')
if __name__=='__main__':main()
