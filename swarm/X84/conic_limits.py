"""Project the lowest weighted compatibilities to their dimensionless symbols."""
import sympy as s
from conic_weight import Stationary,solve

c,d,V,P,A,L,F,T,e,o,k=s.symbols('c d V P A L F T e o k')
a,l,f,w,j=s.symbols('a l f w j')
def symbols(ch,expr):
    g={n:s.Symbol(n) for n in ch.r.names}
    for v in (c,d,V):g['i'+str(v)]=1/v
    g['kappa']=k
    return s.sympify(str(expr).replace('^','**'),locals=g)

def equations(engine):
    ch=Stationary(engine,4);r=ch.r
    z,rows=solve(ch,['W30','H30','H41','H40'])
    out={}
    # Variables with equal units P, cA, L, F/V, c^2 V e (weight two).
    for key,deg in [('H30',3),('W30',4),('H41',4),('H40',4)]:
        poly=symbols(ch,r.hom(rows[key],deg).subs({'T':0}))
        ans=s.factor(poly.subs({P:w,A:a/c,L:l,F:V*f,e:j/(c**2*V)}))
        print(key,'unit and primitive groups',flush=True)
        print(s.collect(s.expand(ans),[o,k]),flush=True)
        out[key]=s.factor(ans.subs({c:1,d:1,V:1}))
    return out

def main(engine):
    eq=equations(engine)
    for title,sub in [('speed',{a:0,f:0,l:1}),('inertia',{f:0,l:0,a:1}),('pureL',{a:0,f:0,l:1,j:0}),
                      ('pureF',{a:0,f:1,l:0,j:0}),('pureA',{a:1,f:0,l:0,j:0})]:
        vals=[s.factor(eq[key].subs(sub)) for key in eq];print(title,vals)
        unknown=sorted(set.union(*(v.free_symbols for v in vals)),key=str)
        if unknown:print(s.groebner(vals,unknown,order='lex'))
    print('complete',flush=True)

if __name__=='__main__':
    import sys
    main(sys.argv[1])
