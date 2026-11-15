"""Characteristic-zero audit of the kappa=0 Frobenius obstruction."""
from pathlib import Path
import sympy as s
out=Path('swarm/X16/runs');t,a,b,w,z=s.symbols('t a b w z',real=True)
env={str(x):x for x in [t,a,b,w]};xs=[t,a,b,w]
P=s.sympify((out/'translation_k0_P.txt').read_text(),locals=env)
N=s.sympify((out/'translation_k0_N.txt').read_text(),locals=env)
T=s.sympify((out/'translation_k0_T.txt').read_text(),locals=env)
def der(P,V):return s.expand(sum(s.diff(P,x)*v for x,v in zip(xs,V)))
first=[der(P,N),der(P,T)]
second=[der(q,V) for q in first for V in [N,T]]
polys=[P]+first+second
fmt=lambda q:str(q).replace('**','^')
lines=['ring r=0,(t,a,b,w,z),dp;', 'option(redSB);',
       'ideal I='+','.join(fmt(q) for q in polys)+',t*a*(t+1)*z-1;',
       'print("computing rational standard basis");',
       'ideal G=std(I);','print("basis size");print(size(G));print("dimension");print(dim(G));',
       'ideal targets=t*a+(t+1)^2,t^2*b^2+(t+1)^3;',
       'print("target remainders");print(reduce(targets,G));',
       'print("basis");print(G);',
       'print("computing lift");matrix C=lift(I,targets);',
       'print("lift residual");print(matrix(I)*C-matrix(targets));',
       'int i;int j; for (i=1;i<=nrows(C);i++){for(j=1;j<=ncols(C);j++){',
       'write("swarm/X16/runs/translation_k0_certificate_"+string(i)+"_"+string(j)+".txt",string(C[i,j]));',
       '}}','print("done");quit;']
(out/'translation_k0_Q.sing').write_text('\n'.join(lines)+'\n')
for i,q in enumerate(polys+[t*a*(t+1)*z-1]):
    (out/f'translation_k0_generator_{i+1}.txt').write_text(str(q)+'\n')
print('Q input prepared',len(polys)+1)
