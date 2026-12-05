"""Exact finite normal equations at p=2, m=1 with o=4 and vanishing H30 Laurent term."""
import sympy as s
from conic_limits import a,l,f,w,j,o,k,equations
import sys
def main(engine):
    eq=equations(engine)
    vals=[s.factor(eq[y].subs({f:0,o:4,k:0,l:1})) for y in ('H30','W30','H41')]
    t=s.symbols('inv')
    print('balanced o=4',flush=True)
    for v in vals:print(s.expand(v),flush=True)
    gb=s.groebner([*vals,t*j*a-1],t,a,j,w,order='grevlex')
    print('basis length',len(gb.polys),'zero-dimensional',gb.is_zero_dimensional,flush=True)
    if list(gb)==[1]:print('unit')
    elif gb.is_zero_dimensional:
        lex=gb.fglm('lex')
        for v in lex:print(s.factor(v) if len(str(v))<6000 else (s.LT(v),len(str(v))),flush=True)
    else:print([p.LM() for p in gb.polys],flush=True)
    print('complete',flush=True)
if __name__=='__main__':main(sys.argv[1])
