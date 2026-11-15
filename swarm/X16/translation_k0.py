"""Prepare the zero-transverse-flux invariance ideal, exact over Q."""
from pathlib import Path
import sympy as s
out=Path('swarm/X16/runs')
p,a,b,v,k=s.symbols('p a b v k',real=True)
t,w=s.symbols('t w',real=True)
old={str(x):x for x in [p,a,b,v,k]}
def read(name):return s.sympify((out/f'translation_frame_{name}.txt').read_text(),locals=old)
def even(expr):
    expr=s.cancel(expr.subs({k:0,v:w/p}))
    n,d=s.fraction(expr)
    def conv(P):
        answer=0
        for (power,),co in s.Poly(P,p).terms():
            assert power%2==0,(P,power)
            answer+=co*t**(power//2)
        return answer
    return s.factor(conv(n)/conv(d))
R=1+p*p; c=-R-a
A=read('A'); Nv=read('Nv'); Tv=read('Tv')
D0=-2*p*a+(2*b*b+c*c-c*a)/p
N=[2*p*p*a,p*A,p*v,a*p*v+p*p*Nv]
T=[2*p*p*b,p*v-R*b,p*(D0-A),b*p*v+p*p*Tv]
N=list(map(even,N));T=list(map(even,T));xs=[t,a,b,w]
P=s.fraction(even(p**3*read('bracket_factor')))[0]
P=s.Poly(P,*xs).primitive()[1].as_expr()
print('N=',N,flush=True);print('T=',T,flush=True)
print('P=',s.collect(s.expand(P),w),flush=True)
print('discriminant_w=',s.factor(s.discriminant(P,w)),flush=True)
for label,V in [('N',N),('T',T)]:
    den=s.lcm([s.fraction(z)[1] for z in V]); V=[s.cancel(z*den) for z in V]
    (out/f'translation_k0_{label}.txt').write_text(str(V)+'\n')
    print(label,'polynomial scaling=',den,flush=True)
    if label=='N': PN=V
    else:PT=V
(out/'translation_k0_P.txt').write_text(str(P)+'\n')
def fmt(P):return str(P).replace('**','^')
body=[]
for modulus in [32003]:
    lines=[f'ring r={modulus},(t,a,b,w,z),dp;','option(redSB);',
           f'poly h=t*a*(t+1);', f'poly P={fmt(P)};',
           'ideal I=P,h*z-1;', 'ideal G=std(I);',
           'int i; int j; ideal J; poly q;',
           'print("initial"); print(size(G)); print(dim(G));']
    for round in range(1,5):
        # Only differentiate polynomials free of localization variable. Initial
        # derivatives of P through word length round are generated explicitly.
        if round==1: seq=[P]
        new=[]
        for q in seq:
            for V in [PN,PT]:new.append(s.expand(sum(s.diff(q,x)*d for x,d in zip(xs,V))))
        seq=new
        lines.append('J='+','.join(fmt(q) for q in seq)+';')
        lines.extend(['G=std(G+J);',f'print("round {round}");','print(size(G)); print(dim(G));',
                      'if (size(G)==1 && G[1]==1) {print("UNIT IDEAL"); quit;}'])
    lines.extend(['print(G);','quit;'])
    (out/f'translation_k0_p{modulus}.sing').write_text('\n'.join(lines)+'\n')
print('prepared Singular',flush=True)
