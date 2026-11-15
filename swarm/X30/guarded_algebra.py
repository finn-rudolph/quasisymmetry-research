"""Sparse exact rational arithmetic with explicitly invertible factors.

All denominators are products of a short, recorded list of factors.
This avoids repeated general polynomial gcds during large substitutions.
"""
import math
import sympy as s
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq

class Algebra:
 def __init__(self,names,guards):
  self.names=tuple(names);self.symbols=s.symbols(' '.join(names))
  self.ctx=fmpq_mpoly_ctx.get(self.names,ordering='degrevlex')
  self.guard_expr=[s.sympify(g,locals=dict(zip(names,self.symbols))) for g in guards]
  self.guards=[self.poly(g) for g in self.guard_expr]
  self.powers={};self.n=len(guards)
 def poly(self,expr):
  return fmpq_mpoly(str(s.expand(expr)).replace('**','^'),self.ctx)
 def power(self,i,n):
  n=int(n)
  key=(i,n)
  if key not in self.powers:self.powers[key]=self.guards[i]**n
  return self.powers[key]
 def denominator(self,expr):
  expr=s.factor(expr);content,ff=s.factor_list(expr)
  exps=[0]*self.n
  for fac,m in ff:
   matched=False
   for i,g in enumerate(self.guard_expr):
    ratio=s.cancel(fac/g)
    if ratio.is_number and ratio!=0:
     content*=ratio**m;exps[i]+=int(m);matched=True;break
   if not matched:raise ValueError('unrecorded denominator '+str(fac))
  return fmpq(str(content)),tuple(exps)
 def from_expr(self,expr):
  nn,dd=s.fraction(s.together(expr))
  content,exps=self.denominator(dd)
  return Rational(self,self.poly(nn)/content,exps)
 def constant(self,c):return Rational(self,self.ctx.constant(c),(0,)*self.n)
 def evaluate(self,expr,variables,sub):
  """Evaluate a polynomial by one common denominator, then normalize."""
  po=s.Poly(expr,*variables,domain=s.QQ)
  terms=po.terms();powers={}
  def pw(v,e):
   key=(v,e)
   if key not in powers:powers[key]=sub[v]**e
   return powers[key]
  den=[0]*self.n;termdata=[]
  for mon,c in terms:
   term=self.constant(fmpq(int(c.p),int(c.q)))
   for v,e in zip(variables,mon):
    if e:term=term*pw(v,e)
   termdata.append(term)
   den=[max(a,b) for a,b in zip(den,term.den)]
  numerator=self.ctx.constant(0)
  for term in termdata:
   p=term.num
   for i,(a,b) in enumerate(zip(den,term.den)):
    if a>b:p*=self.power(i,a-b)
   numerator+=p
  return Rational(self,numerator,tuple(den)).normalize()

class Rational:
 def __init__(self,A,num,den):self.A=A;self.num=num;self.den=tuple(den)
 def __add__(self,o):
  assert self.A is o.A;A=self.A
  den=tuple(max(a,b) for a,b in zip(self.den,o.den));n=self.num;m=o.num
  for i,(d,a,b) in enumerate(zip(den,self.den,o.den)):
   if d>a:n*=A.power(i,d-a)
   if d>b:m*=A.power(i,d-b)
  return Rational(A,n+m,den)
 def __neg__(self):return Rational(self.A,-self.num,self.den)
 def __sub__(self,o):return self+(-o)
 def __mul__(self,o):
  assert self.A is o.A
  return Rational(self.A,self.num*o.num,tuple(a+b for a,b in zip(self.den,o.den)))
 def __pow__(self,n):
  assert n>=0
  return Rational(self.A,self.num**n,tuple(n*a for a in self.den))
 def normalize(self):
  if not self.num:return self.A.constant(0)
  den=list(self.den);num=self.num
  for i,e in enumerate(den):
   for _ in range(e):
    q,r=divmod(num,self.A.guards[i])
    if r:break
    num=q;den[i]-=1
  self.num=num;self.den=tuple(den);return self
 def expression(self):
  nn=s.sympify(str(self.num).replace('^','**'),locals=dict(zip(self.A.names,self.A.symbols)))
  dd=s.prod(g**e for g,e in zip(self.A.guard_expr,self.den))
  return nn/dd
 def integer_numerator(self):
  if not self.num:return self.num
  lcm=math.lcm(*(int(c.q) for c in self.num.coeffs()))
  p=self.num*lcm;content=math.gcd(*(abs(int(c.p)) for c in p.coeffs()))
  return p/content
