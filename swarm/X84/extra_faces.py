"""Exact row differences and their restrictions on the two degenerate conic directions."""
from functools import lru_cache
import sympy as sp
from fractions import Fraction as Fr
from super_faces import polys, group, NAMES, R
from jet_combinations import consequences
from irregular_jets import deriv,G,exact_rows
@lru_cache(None)
def extra():
    field,_=exact_rows(())
    raw=polys()
    D=lambda f:deriv(f,field)
    x=G['x']
    return {**consequences(),
            'H41D':2*raw['H41']-D(raw['W30'])-3*x*raw['W30'],
            'H42D':4*raw['H42']-D(raw['W31'])-3*x*raw['W31'],
            'H43sum':3*raw['H43']+raw['H41'],
            'H44sum':2*raw['H44']+raw['H42']}
@lru_cache(None)
def rawparts(key):return group(extra()[key])
c,d,u,X=sp.symbols('c d u X',nonzero=True)
@lru_cache(None)
def ev(polystr,corner):
    if corner=='exp':
        cj=[c*u**i for i in range(7)]
        dj=[d*(-u)**i for i in range(7)]
    elif corner=='aff':
        cj=[c]+[0]*6;dj=[d,u]+[0]*5
    ed={'s':c+d,'y':c-d,'x':X,'b':sp.Symbol('b')}
    for i in range(1,7):ed['s'+str(i)]=cj[i]+dj[i];ed['y'+str(i)]=cj[i]-dj[i]
    return sp.factor(sp.sympify(polystr.replace('^','**'),locals=ed))
def first(key,p,m,corner):
    ps=rawparts(key)
    w=min(i-a*m-j*p for i,a,j in ps)
    inds=[k for k in ps if k[0]-k[1]*m-k[2]*p==w]
    pol=sum((ps[k] for k in inds),R.constant(0))
    return inds,ev(str(pol),corner)
if __name__=='__main__':
    for k in extra():
        for p,m in ((Fr(3,2),0),(2,1),(2,Fr(3,2)),(3,1),(3,2),(3,Fr(8,3))):
            print(k,'p,m',p,m,'exp',first(k,p,m,'exp'),'aff',first(k,p,m,'aff')[1],flush=True)
    print('complete')
