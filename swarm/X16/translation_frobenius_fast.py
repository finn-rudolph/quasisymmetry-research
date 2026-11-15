"""Polynomial common-denominator assembly avoids generic rational-expression swell."""
import time
from pathlib import Path
import sympy as s

start=time.monotonic(); out=Path('swarm/X16/runs')
p,a,b,v,k=s.symbols('p a b v k', real=True)
xs=(p,a,b,v); gens=xs+(k,)
env={str(x):x for x in gens}
R=1+p*p; K=R+k*b; D=K*K+k*k*a*a; c=-R-a
pol=lambda z:s.Poly(z,*gens,domain=s.QQ)
bases=[pol(p),pol(K),pol(D)]
zero=pol(0); one=pol(1)
def frac(expr,exps):
    n,d=s.fraction(expr)
    known=s.prod(q.as_expr()**e for q,e in zip(bases,exps))
    factor=s.cancel(known/d)
    return (pol(n*factor),tuple(exps))
def mul(A,B):
    return A[0]*B[0],tuple(x+y for x,y in zip(A[1],B[1]))
def deriv(A,x):
    n,ex=A
    result=[(n.diff(x),ex)]
    for i,e in enumerate(ex):
        if e:
            new=list(ex);new[i]+=1
            result.append((-e*n*bases[i].diff(x),tuple(new)))
    return result
def combine(terms):
    ex=tuple(max(e[i] for n,e in terms) for i in range(3))
    n=zero
    for num,e in terms:
        scale=one
        for base,power,old in zip(bases,ex,e): scale*=base**(power-old)
        n+=num*scale
    return n,ex
def read(name):return s.sympify((out/f'translation_frame_{name}.txt').read_text(),locals=env)
A=frac(read('A'),(1,1,0))
Nv=frac(read('Nv'),(2,1,1))
Tv=frac(read('Tv'),(2,2,1))
Ta=frac(v-R*b/p,(1,0,0))
D0=-2*p*a+(2*b*b+c*c-c*a)/p
Tb=frac(s.cancel(D0-read('A')),(1,1,0))
N=[frac(a,(0,0,0)),A,frac(v,(0,0,0)),Nv]
T=[frac(b,(0,0,0)),Ta,Tb,Tv]
terms=[]
for x,n,t in zip(xs,N,T):
    terms.extend(mul(dp,n) for dp in deriv(Tv,x))
    terms.extend((-z[0],z[1]) for z in (mul(dp,t) for dp in deriv(Nv,x)))
terms.append(mul(frac(b/p,(1,0,0)),Nv))
terms.append(mul(frac(c/p,(1,0,0)),Tv))
num,ex=combine(terms)
print('assembled',time.monotonic()-start,'terms',len(num.terms()),'den exponents',ex,flush=True)
ex=list(ex)
for i in range(3):
    while ex[i]>0:
        q,r=num.div(bases[i])
        if not r.is_zero:break
        num=q;ex[i]-=1
print('reduced',time.monotonic()-start,'terms',len(num.terms()),'den exponents',ex,flush=True)
fac=s.factor(num.as_expr())
den=s.prod(base.as_expr()**power for base,power in zip(bases,ex))
(out/'translation_frame_bracket_fast.txt').write_text(str(fac/den)+'\n')
old=read('bracket_factor')
on,od=s.fraction(old)
check=pol(on)*pol(den)-num*pol(od)
assert check.is_zero
print('independent common-denominator bracket audit: exact agreement',flush=True)
print('factors',s.factor_list(num.as_expr())[0],[(len(pol(f).terms()),e) for f,e in s.factor_list(num.as_expr())[1]],flush=True)
print('factorization=',fac,flush=True)
for kval in [0,1]:
    spec=s.factor((fac/den).subs(k,kval))
    print('k=',kval,'specialization=',spec,flush=True)
    (out/f'translation_frame_bracket_k{kval}.txt').write_text(str(spec)+'\n')
print('done',time.monotonic()-start,flush=True)
