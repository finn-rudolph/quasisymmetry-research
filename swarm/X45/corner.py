# Last updated 2026-11-26 22:40 by X45
"""Double corner: solve the extra level-seven family direction with s a unit, and measure its stage-ten footprint."""
from audit import load,parts,LAST,PIVOTS,FREE,P

names,ctx,rows,om=load()
v,F,kap,p3,p5,k0dg,k1d,cf=parts(names,ctx,rows,om)
zero=ctx.constant(0)
import sympy as sp
def at(f, hs=True):
    kill={names.index('ph')}
    if hs: kill.add(names.index('pg'))
    return ctx.from_dict({m:c for m,c in f.to_dict().items() if all(m[i]==0 for i in kill)})
cols=[n for n in names if n.startswith(('e7_','e8_')) and n not in FREE+('e7_1',)]
print('columns',cols)
D={(lab,n):at(f.derivative(names.index(n)),False) for lab,f in rows.items() if lab[0]<10 for n in cols}
q={'e7_5':v['ps']}
for lab,n in [((8,(1,3,0)),'e7_3'),((8,(3,1,0)),'e7_2'),((9,(2,2,1)),'e7_0'),
              ((9,(0,5,0)),'e8_1'),((9,(2,3,0)),'e8_4'),((9,(4,1,0)),'e8_3')]:
    val=sum(c*D[lab,k] for k,c in q.items())
    q[n],rem=divmod(-val,D[lab,n])
    assert not rem
gf=-sum(c*D[LAST,k] for k,c in q.items())
q71,rem=divmod(gf,30*v['pg'])
assert not rem
q['e7_1']=q71
q['e8_3']-=6*v['e3_3']*q71
print('extra direction e7_5 coefficient s; compensations:',{n:str(f) for n,f in q.items() if n.startswith('e7')})
def der(f): return sum(c*f.derivative(names.index(n)) for n,c in q.items())
assert all(not at(der(f),False) for k,f in rows.items() if k[0]<10)
print('Aq divisible by h as a polynomial vector before low substitutions.')
for i,f in enumerate(F):
    y=at(der(f))
    print('F',i+1,'derivative at h=g=0',y.factor() if y else 0)
