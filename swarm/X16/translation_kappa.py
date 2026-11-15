"""Prepare a bounded exact fixed-kappa invariance-ideal experiment."""
from pathlib import Path
import sys
import sympy as s
out=Path('swarm/X16/runs')
raw_k=sys.argv[1] if len(sys.argv)>1 else '1'
generic=raw_k=='generic'
kval=None if generic else int(raw_k)
prime=int(sys.argv[2]) if len(sys.argv)>2 else 32003
guard_U=len(sys.argv)>3 and sys.argv[3]=='U'
p,a,b,v,k=s.symbols('p a b v k',real=True)
t,w=s.symbols('t w',real=True)
env={str(x):x for x in [p,a,b,v,k]}
def read(name):return s.sympify((out/f'translation_frame_{name}.txt').read_text(),locals=env)
def even(expr):
    sub={v:w/p}
    if not generic:sub[k]=kval
    expr=s.cancel(expr.subs(sub))
    n,d=s.fraction(expr)
    def conv(P):
        ans=0
        for (power,),co in s.Poly(P,p).terms():
            assert power%2==0
            ans+=co*t**(power//2)
        return ans
    return s.factor(conv(n)/conv(d))
R=1+p*p;c=-R-a
A=read('A');Nv=read('Nv');Tv=read('Tv')
D0=-2*p*a+(2*b*b+c*c-c*a)/p
N=list(map(even,[2*p*p*a,p*A,p*v,a*p*v+p*p*Nv]))
T=list(map(even,[2*p*p*b,p*v-R*b,p*(D0-A),b*p*v+p*p*Tv]))
P=s.Poly(s.fraction(even(p**3*read('bracket_factor')))[0],t,a,b,w).primitive()[1].as_expr()
den=s.lcm([s.fraction(q)[1] for q in N+T]);N=[s.cancel(q*den) for q in N];T=[s.cancel(q*den) for q in T]
kk=k if generic else kval
K=1+t+kk*b;D=K*K+kk*kk*a*a;h=t*a*K*D
if guard_U:h*=((t+1)**2+t*a)*((t+1)*w-a*b*(t-2))
fmt=lambda q:str(q).replace('**','^')
xs=[t,a,b,w]
dn='+'.join('diff(q,'+str(x)+')*('+fmt(f)+')' for x,f in zip(xs,N))
dt='+'.join('diff(q,'+str(x)+')*('+fmt(f)+')' for x,f in zip(xs,T))
ringvars='t,a,b,w,k,z' if generic else 't,a,b,w,z'
lines=[f'ring r={prime},({ringvars}),dp;','option(redSB);',
       f'poly P={fmt(P)};',f'poly h={fmt(h)};',
       f'proc dn(poly q){{return({dn});}}',f'proc dt(poly q){{return({dt});}}',
       'ideal I=P,dn(P),dt(P),dn(dn(P)),dt(dn(P)),dn(dt(P)),dt(dt(P)),h*z-1;',
       'print("starting second-derivative ideal");',
       'ideal G=std(I);print("basis size");print(size(G));print("dimension");print(dim(G));',
       'if(size(G)<50){print(G);}', 'quit;']
label='generic' if generic else str(kval)
suffix='_U' if guard_U else ''
(out/f'translation_k{label}_p{prime}{suffix}.sing').write_text('\n'.join(lines)+'\n')
print('prepared',label,prime,'U',guard_U,'P terms',len(s.Poly(P,t,a,b,w).terms()),'denominator',s.factor(den))
