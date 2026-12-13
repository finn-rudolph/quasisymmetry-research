"""Bilinear decomposition in K and angular momentum of a dominating tilt."""
from dominant import top
import sympy as s
from functools import cache

def transform(r,F):
    k,n,I,D,R,U=s.symbols('k n I D R U')
    p=s.symbols('p0:9'); t=s.symbols('t0:9')
    row={k:None for k in F}
    def jet(v,i):
        if i==0:return v[0]
        pol=s.Poly(s.prod(k+h for h in range(i)),k)
        return sum(pol.nth(j)*v[j] for j in range(i+1))
    mp={a+str(i):jet(v,i) for i in range(9) for a,v in [('P',p),('T',t)]}
    mp.update(k=k,L=1/k,b20=0,b02=0,pp=2-D,c=I*U,d=U,h=1/n)
    for key,f in F.items():
        row[key]=s.expand(sum(s.Rational(int(c.p),int(c.q))*s.prod(mp[a]**int(j) for a,j in zip(r.names,m) if j) for m,c in f.to_dict().items()))
        if key=='M':row[key]=s.expand(row[key]*k*k)
        print(key,'ordinary',row[key],flush=True)
    v=s.symbols('v')
    G,J=s.symbols('g J')
    P=26*v**4+277*v**3+1276*v**2+3782*v+5250
    expected={
        'Q': (2*v*(2*v+1)*G+D*k*k)/3,
        'M': (v+3)*(2*v+7)*J-15*v*(v+2)*G/2+2*k*k*U*(p[0]/n-I),
        'N': 2*(v+5)*(2*v+7)*(3*v+16)*J/15-v*P*G/180+
              11*D*k*k/12+4*k*k*U*p[1]/(15*n)}
    @cache
    def prod(i,j):
        if i>j:return prod(j,i)
        if i==j:return s.symbols('g J L Z')[i]
        if i==j-1:return v*prod(i,i)/2
        return v*prod(i,j-1)-prod(i+1,j-1)
    for key in ['Q','M','N']:
        f=s.Poly(row[key],*p,*t)
        out=0;rest=0
        for m,c in f.terms():
            if sum(m)!=2 or sum(m[9:]):continue
            ij=[j for j,h in enumerate(m[:9]) for _ in range(h)]
            i,j=ij
            out+=c*prod(i,j)
            rest+=c*(p[i]*p[j]+t[i]*t[j])
        out+=s.expand(row[key]-rest)
        assert not s.expand(out-expected[key])
        print(key,'reduced',s.collect(s.expand(out),s.symbols('g J L'),func=s.factor))
    W=p[0]*t[1]-p[1]*t[0]
    def der(f):return sum(s.diff(f,a[i])*a[i+1] for a in (p,t) for i in range(8))
    assert not s.expand(row['C']+U/2+7*W+11*der(W)/2+der(der(W)))
    print('skew factor PASS')
    # Euler operator left after eliminating the amplified term in the last two rows.
    h=s.expand((expected['N']-2*(v+5)*expected['M']/15).subs(U,0))
    coeff=2*(v+5)*(2*v+7)*(2*v+13)/15
    assert not s.expand(h.diff(J)-coeff)
    assert not h.diff(G).subs(v,0)
    assert not h.subs({v:-2,G:-D*k*k/12,J:0})
    assert h.subs({v:-s.S.Half,G:1,D:0,J:0})==s.Rational(27,4)
    assert not h.subs({v:-s.S.Half,G:1,D:0,J:-s.Rational(5,32)})
    print('Euler cancellation PASS')
if __name__=='__main__':
    try:transform(*top())
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

