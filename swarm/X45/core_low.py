# Last updated 2026-11-26 22:55 by X45
"""Recover all 14 low coordinates and their polar slopes on the five-coordinate EC9 chart."""
from pathlib import Path
import pickle
import sympy as sp
root=Path(__file__).resolve().parents[1]
with (root/'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    data=pickle.load(fp)
names=data['names']
z=dict(zip(names,sp.symbols(' '.join(names))))
bare='e5_1'
cache={n:z[n] for n in data['core_vars']+['ph','pg','ps',bare]}
elim={v:(num,pv) for v,num,pv in data['elim']}
def polynomial(d):
    return sum(c*sp.prod(value(n)**k for n,k in zip(names,m) if k) for m,c in d.items())
def value(n):
    if n not in cache:
        num,pv=elim[n]
        cache[n]=sp.cancel(polynomial(num)/polynomial(pv))
    return cache[n]
for n in names:
    if not n.startswith('e') or int(n[1]) not in (3,4,5):
        continue
    f=value(n)
    slope=sp.cancel(sp.diff(f,z[bare]))
    den=sp.fraction(f)[1]
    assert not den.has(z['pg']) and not slope.has(z[bare])
    print(n,'e5_1 slope',sp.factor(slope),'denominator',sp.factor(den))
num,pv=elim[bare]
p=sp.factor(polynomial(pv))
assert sp.cancel(p/(z['ph']**2*z['ps']**2*z['pg']))==-768
N=sp.cancel(polynomial(num))
assert not N.has(z[bare]) and not sp.fraction(N)[1].has(z['pg'])
print('e5_1 pivot',p,'cleared numerator has',len(sp.Add.make_args(N.expand())),'terms after the other substitutions')
# Bounds by induction, with no assumptions about cancellation, for the other two I83 coordinates.
orders={n:0 for n in data['core_vars']+['ph','ps']}
free={'e7_4','e8_0','e8_2','e8_5','e8_6'}
fi=[names.index(n) for n in free]
orders['pg']=1
for n,num,pv in reversed(data['elim']):
    def wt(m):
        return sum(i*orders[a] for a,i in zip(names,m) if i)
    (m,_),=pv.items()
    orders[n]=min((wt(e) for e in num if all(not e[i] for i in fi)),default=float("inf"))-wt(m)
    if n in ('e6_2','e7_1'):
        print(n,'pole-order bound',-orders[n],'pivot g exponent',m[names.index('pg')])
