"""Elimination on angular faces, prior to any inference about a further lift."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
def main(engine,order):
    eq=angular(engine,order,order-3)
    print('rows',[(k,len(s.Poly(v).terms())) for k,v in eq.items()],flush=True)
    for key,pattern,vars in [
        ('F=A, p>2',{a:1,l:0,j:0},[f,w]),
        ('e=A^2, p>2',{a:1,l:0,f:0},[j,w]),
        ('dominant e',{j:1,a:0,l:0,f:0},[w]),
        ('dominant A',{a:1,l:0,f:0,j:0},[w]),
        ('F=L, p<2',{a:0,l:1,j:0},[f,w]),
        ('L-leading, e tie',{a:0,l:1,f:0},[j,w])]:
        vals=[s.factor(eq[k].subs(pattern)) for k in eq]
        print(key,list(zip(eq,vals)) if key=='F=L, p<2' else '',flush=True)
        gb=s.groebner(vals,*vars,order='lex')
        print([s.factor(v) for v in gb],flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1],int(sys.argv[2]))
