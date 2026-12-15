"""Derive the homogeneous polar rows in the corrected V convention.
PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X226 swarm/X226/polar_rows.py
"""
from correct import identities
from pathlib import Path
from collections import Counter
import sympy as S
r,rows,_=identities()
def weight(n):
    if n=='X':return 1
    if n[0] in 'pt' and n[1:].isdigit():return 1+int(n[1:])
    return 0

def split(row):
    h=Counter()
    for m,c in row.terms():
        mon=[n for n,e in zip(r.names,m) for _ in range(e)]
        h[sum(map(weight,mon))]+=S.Rational(int(c.p),int(c.q))*S.prod(S.Symbol(n) for n in mon)
    return h

x,p,t,a,b,s,U,V,W,L,D,E,k=S.symbols("X p0 t0 a b s U V W L D E r")
p1,t1=p*a-t*b,p*b+t*a
G=p**2+t**2
a0=(x*p+x*a+4*p*a-4*a*a)/2
s0=(-8*a*s-5*b*x*x-5*s*x-5*t*x*x-20*a*b*p-13*a*t*x+4*b*b*t-4*s*p-12*a*b*x-9*b*p*x)/2
a1=S.expand(a0.diff(x)*x*x+a0.diff(p)*p1+a0.diff(a)*a0)
A2=U+a*a-b*b
B2=s+2*a*b
A3=V+3*a*U-3*b*s+a**3-3*a*b*b
B3=W+3*a*s+3*b*U+3*a*a*b-b**3
jets=[(p1,t1),(p*A2-t*B2,p*B2+t*A2),(p*A3-t*B3,p*B3+t*A3)]
jet={S.Symbol(c+str(i+1)):q for i,pair in enumerate(jets) for c,q in zip("pt",pair)}

# Compare the homogeneous parts to the defining polynomials used in Lean.
src=Path("lean-pressure/QS/Proofs/TransverseAlgQuartic.lean").read_text()
def form(name):
    z=src.split("def "+name+" ")[1].split(":=")[1].split("\n\n")[0]
    return S.sympify(" ".join(z.split()),locals=dict(x=x,u=p,t=t,a=a,b=b,s=s))
assert S.expand(form("rate")-2*s0)==0
quartic=form("quartic")

degrees={x:1,p:1,t:1,a:1,b:1,s:2,U:2,V:3,W:3,L:2,D:3,E:3}
def ht(f):
    return max(sum(int(e)*degrees.get(var,0) for var,e in z.as_powers_dict().items())
               for z in S.Add.make_args(S.expand(f)))

for name,d in [('C',3),('M',4)]:
    h=split(rows[name])
    assert max(h)==d+2
    print(name,"ordinary weights",{n:len(S.Add.make_args(z)) for n,z in sorted(h.items())})
    # Every term of weight at most d gets the small factor 1/G.
    # Also check that no third jet occurs in these terms.
    small=sum(f for n,f in h.items() if n<=d)
    assert not any(weight(str(v))>3 for v in small.free_symbols)
    for n in (d+1,d+2):
        raw=S.expand(h[n].subs(jet))
        g=S.cancel(raw/G)
        assert S.denom(g).is_Integer
        assert S.expand(g*G-raw)==0 and ht(g)<=n-2
        print(name,n,"after division by G",len(S.Add.make_args(S.expand(g))),"terms")
        if n==d+1:
            assert V not in g.free_symbols and W not in g.free_symbols
            continue
        test=S.expand(g.subs({U:a0+L,V:a1+D,W:s0+E}))
        principal=0 if name=="C" else k*quartic/2
        assert S.expand(test.subs({L:0,D:0,E:0})-principal)==0
        diff=S.expand(test-principal)
        assert ht(diff)<=d
        if name=="C":
            assert S.diff(diff,E)==-1 and D not in diff.free_symbols
        print(name,"correction",S.collect(diff,[D,E,L]))
print("PASS")

