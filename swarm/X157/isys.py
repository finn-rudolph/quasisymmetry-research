from lisot import *
from math import gcd
from functools import reduce
L=s.symbols('L')
def raw(z):
    a=s.cancel(z).as_numer_denom()[0]
    a=s.Poly(a,L,u,b,z0)
    return a.primitive()[1].as_expr()
z0=z
def system(full=False):
    r=Reduced(full=full)
    tab={}
    for k,p in [('B',r.B),*r.rel.items()]:
        h0=topiso(r,p)
        y0=s.expand(h0.subs({w:L,e:1,G:1})/(s.I if k in ('D','E') else 1))
        if k=='E':print('E',s.factor(y0));continue
        tab[k]=raw(y0)
    return tab
if __name__=='__main__':
    A=system()
    for k,v0 in A.items():
        print(k,s.factor(v0.coeff(b)),s.factor(v0.coeff(b,2)))
    print('C-5b',s.factor(A['C']-5*A['b']))
    print('D-b',s.factor(A['D']-A['b']))
    for k,x0 in enumerate([s.Integer(2),s.Integer(1),L]):
        h=[v0.subs(L,x0) for v0 in A.values()]
        print('L',x0)
        gb=s.groebner(h,u,b,z,order='grevlex')
        print('GB',len(gb))
        for r0 in gb:
            print(s.factor(r0))
