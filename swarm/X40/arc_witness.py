# Last updated 2026-11-21 20:27 by X40
"""Convert actual M25 truncated arcs into Cartesian low witness jets.
Python only through swarm/sw run X40. Finite-field truncated-series arithmetic.
"""
import sys
sys.dont_write_bytecode=True
import json
from pathlib import Path
from math import comb
from fractions import Fraction
from datetime import datetime
P=65521
ORDER=max(json.loads(Path('swarm/X40/work/full_jet_arcs.json').read_text())['records'][0]['verified_orders'])

class S:
    def __init__(self,x=0):
        if isinstance(x,S): self.c=x.c; return
        if isinstance(x,(tuple,list)):
            self.c=tuple((int(x[i]) if i<len(x) else 0)%P for i in range(ORDER+1));return
        if isinstance(x,Fraction): x=x.numerator*pow(x.denominator,-1,P)
        self.c=(int(x)%P,)+(0,)*ORDER
    def __bool__(self):return any(self.c)
    def __add__(self,o):
        o=S(o);return S([(a+b)%P for a,b in zip(self.c,o.c)])
    __radd__=__add__
    def __neg__(self):return S([-a for a in self.c])
    def __sub__(self,o):return self+-S(o)
    def __rsub__(self,o):return S(o)+-self
    def __mul__(self,o):
        o=S(o)
        return S([sum(self.c[i]*o.c[j-i] for i in range(j+1))%P for j in range(ORDER+1)])
    __rmul__=__mul__
    def inv(self):
        assert self.c[0], 'nonunit series inverse'
        b=[pow(self.c[0],-1,P)]
        for n in range(1,ORDER+1):b.append(-b[0]*sum(self.c[j]*b[n-j] for j in range(1,n+1))%P)
        return S(b)
    def __truediv__(self,o):return self*S(o).inv()
    def __rtruediv__(self,o):return S(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        out=S(1)
        for _ in range(n):out=out*self
        return out
    def __repr__(self):return repr(self.c)
    def val(self):return next((i for i,c in enumerate(self.c) if c),ORDER+1)
    def shift(self,n):
        if n>=0:return S((0,)*n+self.c)
        assert not any(self.c[:-n]);return S(self.c[-n:])

ns={'__name__':'x40_cartesian_sparse_defs'}
src=Path('swarm/X39/independent_admissible.py').read_text()
exec(compile(src.split('constant=(Z,')[0],'independent_admissible definitions','exec'),ns)
ns['Q']=S
E=type('Sparse',(),ns)

def clip(p,n):return {m:S(c) for m,c in p.items() if sum(m)<=n and c}
def mul(p,q,n):return clip(E.mul(p,q),n)
def cross(p,q):
    return [E.add(E.mul(p[(i+1)%3],q[(i+2)%3]),E.scale(-1,E.mul(p[(i+2)%3],q[(i+1)%3]))) for i in range(3)]
def serial(poly):return [[list(m),list(S(c).c)] for m,c in sorted(poly.items()) if c]
def unserial(poly):return {tuple(m):S(c) for m,c in poly}
def log(*a):print(datetime.now().strftime('%Y-%m-%d %H:%M:%S'),*a,flush=True)

def convert(record):
    sys.path.insert(0,str(Path('swarm/M25').resolve()))
    from pjet import Eng
    class Small(Eng):
        def trunc(self,f):return self.ctx.from_dict({m:c for m,c in f.to_dict().items() if sum(m)<=ORDER})
        def xs_mul(self,a,b,n):
            return [self.trunc(sum((a[i]*b[d-i] for i in range(d+1) if i<len(a) and d-i<len(b)),self.zero)) for d in range(n+1)]
    eng=Small(P,9,{},[])
    t=eng.gen['a0']
    for n in eng.names:eng.val[n]=sum((eng.c(c)*t**j for j,c in enumerate(record['coefficients'][n])),eng.zero)
    raw=eng.chi(6)[0]
    chi={}
    for (i,p,q),f in raw.items():
        co=[0]*(ORDER+1)
        for mon,c in f.to_dict().items():
            assert sum(mon)==mon[eng.ix['a0']]
            if sum(mon)<=ORDER:co[sum(mon)]=int(c)
        co=S(co)
        for j in range(p+1):
            for k in range(q+1):
                m=(i,j+k,p+q-j-k)
                c=co*(comb(p,j)*comb(q,k)*pow(-eng.I,j,P)*pow(eng.I,k,P))
                chi[m]=chi.get(m,S())+c
    chi=clip(chi,6)
    B=E.grad(chi)
    F=clip(E.dot(B,B),5)
    G=clip(E.dot(B,E.grad(F)),4)
    N=[clip(p,3) for p in cross(E.grad(F),E.grad(G))]
    W=clip(E.dot(N,B),3)
    w0=W[(0,0,0)]
    assert w0.c==(10,)+(0,)*ORDER,w0
    delta=E.scale(-1/w0,E.add(W,{(0,0,0):-w0}))
    invw={(0,0,0):1/w0};term=dict(invw)
    for _ in range(3):term=mul(term,delta,3);invw=E.add(invw,term)
    u=[mul(p,invw,3) for p in N]
    bg=(clip(chi,4),u)
    assert all(not E.rows(E.nonlinear(bg),[n]) for n in range(1,5))
    assert all(S(p.get((0,0,0),0)).c==expected for p,expected in zip(u,[(0,)*(ORDER+1),(0,1)+(0,)*(ORDER-1),(1,)+(0,)*ORDER]))
    assert S(bg[0][(1,1,0)]).c==(3,)+(0,)*ORDER
    assert S(bg[0][(1,0,1)]).c==(1,)+(0,)*ORDER
    log('ACTUAL LOW4 WITNESS VERIFIED','top',record['top'],'a-order',ORDER,'W0',w0)
    return {'top':record['top'],'chi':serial(bg[0]),'u':[serial(p) for p in u]}

if __name__=='__main__':
    records=json.loads(Path('swarm/X40/work/full_jet_arcs.json').read_text())['records']
    data={'updated':datetime.now().strftime('%Y-%m-%d %H:%M')+' by X40','prime':P,'order':ORDER,'records':[convert(r) for r in records]}
    out=Path('swarm/X40/work/arc_low4_witness.json')
    out.write_text(json.dumps(data,indent=2)+'\n')
    log('OUTPUT',out)
