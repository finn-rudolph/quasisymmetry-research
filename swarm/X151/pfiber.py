"""Leading conditions if P=P(k), T=T(k), x free."""
from jet import *

def derive(mmax=3):
    r=AxisRing('ki ni k nu x'.split()+[f'{s}{i}' for s in ('T','P') for i in range(10)])
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[s] for s in "k ki nu ni".split())
    x,T,p=(g[s] for s in ["x","T0","P0"])
    r.rules=[k*ki-1,n*ni-1]
    r.sigma=-x*ni
    r.tau=g["I2"]+T-n*ki**2
    r.derivatives.update(k=k*(p-x),ki=ki*(x-p),x=x*x+n*n*(1-ki**4)+2*n*T*ki**2)
    for s in ['T','P']:
        for j in range(9): r.derivatives[f'{s}{j}']=(p-x)*g[f'{s}{j+1}']
        r.last_jets.append(f'{s}9')
    field=Geometry(r,Sources(r))
    field.first()
    rows={}
    for m in range(2,mmax+1):
        rows.update(field.level(m))
    return r,rows
