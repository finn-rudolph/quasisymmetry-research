"""One, two and three added rows at the second harmonic. Exact critical cases.
Substitute the linear first-order relation by a resultant. At each zero
of the irreducible extra factor, find the common root in its number field.
"""
from waves import disk, waves, Fr, equations, integer, single, minors, coeff, j, red, uni, strip, gcd, note, sp, combinations
from flint import fmpq_poly
x=sp.Symbol("x")

def realcount(poly):
    a=sp.Poly([int(t) for t in reversed(poly.coeffs())],x)
    return a.count_roots() if a.degree()>0 else 0

def trim(a):
    while a and not a[-1]:a.pop()
    return a

def vector(f,F):
    # f in Z[n, y], viewed as a polynomial in y over Q[n]/F.
    a=[fmpq_poly() for _ in range(sum(f.degrees()[1:])+1)]
    for (i,u,v),c in f.to_dict().items():
        a[u+v][i]=c
    return trim([b%F for b in a])

def inverse(a,F):
    one,b,c=a.xgcd(F)
    assert one==1 and (b*a)%F==1
    return b

def gcd_field(a,b,F):
    while b:
        m=inverse(b[-1],F)
        b=[c*m%F for c in b]
        a=a[:]
        while len(a)>=len(b):
            d=a[-1]
            for i in range(-1,-len(b)-1,-1):a[i]=(a[i]-d*b[i])%F
            trim(a)
        a,b=b,a
    return a

def check(wave,s):
    linear,sec,rem=equations(wave,0,s)
    assert len(linear)==1 and not rem
    L=integer(next(iter(linear.values())))
    elim='v' if s==1 else 'pp'
    y='pp' if s==1 else 'v'
    assert L.degrees()[1 if s==1 else 2]==1
    def reduced(f):return integer(single(f)).resultant(L,elim)
    minors3=[reduced(f) for f in minors(sec)[:3]]
    for f in minors3:
        power=sum(f.degrees()[1:])
        lead=f.context().from_dict({(a,0,0):c for (a,b,d),c in f.to_dict().items() if b+d==power})
        note(s,'degree in remaining variable',power,'leading coefficient factors',strip(uni(lead)).factor()[1],
             'nonzero real roots of leading coefficient',realcount(strip(uni(lead))))
    pair=[uni(a.resultant(b,y)) for a,b in combinations(minors3,2)]
    for f in pair:
        assert all(g.degree()>1 for g,m in strip(f).factor()[1])
    note(s,'no nonzero rational roots of any pair resultant')
    factors=strip(gcd(pair)).factor()[1]
    (large,)= [a for a,m in factors if a.degree()>4]
    note(s,'F degree',large.degree(),'real roots',realcount(large))
    F=fmpq_poly(large)
    # A nonzero leading multiplier in the eliminated relation ensures
    # that the resultant zeros specialize to genuine joint solutions.
    a,b,c=[vector(f,F) for f in minors3]
    div=gcd_field(gcd_field(a,b,F),c,F)
    assert len(div)==2
    root=(-div[0]*inverse(div[1],F))%F
    def value(f):
        ans=fmpq_poly()
        for q in reversed(vector(f,F)):ans=(ans*root+q)%F
        return ans
    assert all(not value(f) for f in minors3)
    assert value(L.derivative(elim))
    # Check all three 2-by-2 minors after eliminating B with C32.
    def row(f):
        z=red(f+2*j*f.derivative("B")*sec["C32"])
        assert not z.derivative('B')
        return [z.derivative("U"),z.derivative("S"),z.subs({'U':0,'S':0})]
    a,b=row(sec["Q2"]),row(sec["Q3"])
    for i,k in combinations(range(3),2):
        f=red(a[i]*b[k]-a[k]*b[i])
        assert not f or not value(reduced(f))
    assert any(value(reduced(q)) for q in a[:2] if q)
    note(s,'joint gcd linear, relation regular, rank(Q2,Q3)=1 modulo F')
w=dict(waves(disk.export(),Fr(1)))
for s in (0,1,-2):check(w,s)
