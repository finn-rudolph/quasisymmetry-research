# Last updated 2026-11-22 22:24 by X41 (Codex), independent assistant
"""Small independent Q[z] arithmetic using only Python integer operations.

The representation has one positive common denominator, unlike the source
FLINT implementation's individual rational coefficients. No source arithmetic
is imported. Exact normalized integer convolution and pseudo-remainders.
"""
from fractions import Fraction
from math import gcd,lcm
class QPoly:
    __slots__=('c','d')
    def __init__(self,c=(),d=1):
        c=list(c)
        while c and not c[-1]:c.pop()
        if not c:self.c=();self.d=1;return
        assert d
        if d<0:d=-d;c=[-v for v in c]
        g=d
        for v in c:
            g=gcd(g,v)
            if g==1:break
        self.c=tuple(v//g for v in c);self.d=d//g
    @classmethod
    def rational(cls,coeff):
        coeff=[Fraction(v) for v in coeff];d=1
        for q in coeff:d=lcm(d,q.denominator)
        return cls([q.numerator*(d//q.denominator) for q in coeff],d)
    @classmethod
    def scalar(cls,q):
        q=Fraction(q);return cls([q.numerator],q.denominator)
    def __bool__(self):return bool(self.c)
    def __eq__(self,other):return isinstance(other,QPoly) and self.c==other.c and self.d==other.d
    def __hash__(self):return hash((self.c,self.d))
    def __neg__(self):return QPoly([-v for v in self.c],self.d)
    def __add__(self,other):
        d=lcm(self.d,other.d);a=d//self.d;b=d//other.d;n=max(len(self.c),len(other.c));out=[0]*n
        for i,v in enumerate(self.c):out[i]+=a*v
        for i,v in enumerate(other.c):out[i]+=b*v
        return QPoly(out,d)
    def __sub__(self,other):return self+-other
    def __mul__(self,other):
        if not self or not other:return QPoly()
        out=[0]*(len(self.c)+len(other.c)-1)
        for i,a in enumerate(self.c):
            if a:
                for j,b in enumerate(other.c):
                    if b:out[i+j]+=a*b
        return QPoly(out,self.d*other.d)
    def scale(self,q):
        q=Fraction(q);return QPoly([v*q.numerator for v in self.c],self.d*q.denominator)
    def mod(self,w):
        assert w and w.c[-1]==w.d,'Only monic modulus supported'
        if len(self.c)<len(w.c):return self
        f=list(self.c);den=self.d;lead=w.d;n=len(w.c)-1
        while len(f)>n:
            top=f[-1];shift=len(f)-len(w.c)
            if top:
                if lead!=1:f=[lead*v for v in f];den*=lead
                for j,v in enumerate(w.c):f[shift+j]-=top*v
            while f and not f[-1]:f.pop()
        return QPoly(f,den)
    def degree(self):return len(self.c)-1
    def coeffs(self):return [str(Fraction(v,self.d)) for v in self.c]
    def derivative(self):return QPoly([i*v for i,v in enumerate(self.c) if i],self.d)
    def exact_quotient(self,b):
        assert b
        a=self;q=QPoly()
        while a and a.degree()>=b.degree():
            term=QPoly([0]*(a.degree()-b.degree())+[a.c[-1]*b.d],a.d*b.c[-1]);q=q+term;a=a-term*b
        assert not a;return q
ZERO=QPoly();ONE=QPoly([1]);Z=QPoly([0,1])
def powmod(f,k,w):
    out=ONE
    while k:
        if k&1:out=(out*f).mod(w)
        k//=2
        if k:f=(f*f).mod(w)
    return out
