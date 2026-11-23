# Last updated 2026-11-22 22:15 by X41 (Codex), structural assistant
"""Explicit arithmetic and certificates over F_p[t]/W; nonunits require splitting."""
from fractions import Fraction
from flint import nmod_poly

class NonUnit(Exception):
    def __init__(self,element,factor):self.element=element;self.factor=factor

class FiniteResidue:
    def __init__(self,W,p):
        self.p=p;self.W=W;self.zero=nmod_poly([],p);self.one=nmod_poly([1],p);self.t=nmod_poly([0,1],p)
        self.units=[];self.traces=[];self.cache={};self.denominators=0
    def scalar(self,q):
        q=Fraction(str(q));assert q.denominator%self.p,'Nonunit rational input denominator';self.denominators+=1
        return q.numerator%self.p*pow(q.denominator%self.p,-1,self.p)%self.p
    def poly(self,q):return nmod_poly([self.scalar(a) for a in q],self.p)
    def red(self,q):return q%self.W
    @staticmethod
    def serial(q):return [int(a) for a in q.coeffs()]
    def pserial(self,v):return [self.serial(q) for q in v]
    def inv(self,q):
        q=self.red(q);key=tuple(self.serial(q))
        if key in self.cache:return self.cache[key]
        g,s,t=q.xgcd(self.W)
        if g!=1:raise NonUnit(q,g)
        assert q*s+self.W*t==1;quot,s=divmod(s,self.W);t+=quot*q;assert q*s+self.W*t==1
        self.units.append({'element':self.serial(q),'inverse':self.serial(s),'bezout_W':self.serial(t)});self.cache[key]=s;return s
    @staticmethod
    def trim(v):
        while v and not v[-1]:v.pop()
        return v
    def add(self,a,b):return self.trim([self.red((a[i] if i<len(a) else self.zero)+(b[i] if i<len(b) else self.zero)) for i in range(max(len(a),len(b)))])
    def mul(self,a,b):
        if not a or not b:return []
        out=[self.zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]+=x*y
        return self.trim([self.red(q) for q in out])
    def scale(self,a,q):return self.trim([self.red(x*q) for x in a])
    def divide(self,a,b):
        a=list(a);q=[];ib=self.inv(b[-1])
        while a and len(a)>=len(b):
            term=[self.zero]*(len(a)-len(b))+[self.red(a[-1]*ib)];q=self.add(q,term)
            a=self.add(a,[-v for v in self.mul(term,b)])
        return q,a
    def gcd(self,a,b,label):
        if not a:return self.scale(b,self.inv(b[-1]))
        init=[self.pserial(a),self.pserial(b)];qs=[];scales=[]
        while b:
            q,r=self.divide(a,b);assert self.add(self.mul(q,b),r)==a
            s=self.inv(r[-1]) if r else self.one;qs.append(self.pserial(q));scales.append(self.serial(s));a,b=b,self.scale(r,s)
        s=self.inv(a[-1]);g=self.scale(a,s)
        self.traces.append({'label':label,'initial':init,'quotients':qs,'remainder_scales':scales,'final_scale':self.serial(s),'gcd':self.pserial(g)})
        return g

