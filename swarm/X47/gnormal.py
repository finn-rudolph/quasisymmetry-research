# Last updated 2026-11-27 00:07 by X47
"""Taylor minors on the exact sheet g=z=w-h³s=0. Print exact factors and the restricted quadratic equations."""
from functools import reduce
from itertools import combinations
import sys
from edgeforms import build
from qslib import singular
from flint import fmpq
ns,ctx,fs=build(sys.argv[1]);x,z,w,h,s,g=ctx.gens()
repl=[x,ctx.constant(0),h**3*s,h,s,ctx.constant(0)]
def at(f):return f.compose(*repl)
assert all(not at(f) for f in fs)
idx=[1,2,5]
rows=[[at(f.derivative(j)) for j in idx] for f in fs]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def factors(f):
    return [(str(q) if len(q)<18 else (len(q),q.degrees()),e) for q,e in f.factor()[1]] if f else []
minors=[(det(rows[i],rows[j]),i,j) for i,j in combinations(range(len(fs)),2)]
nz=[m for m in minors if m[0]]
print('rank(zw) minors',len(nz),'gcd',factors(reduce(lambda a,b:a.gcd(b),(m for m,_,_ in nz))),flush=True)
best,i,j=min(nz,key=lambda m:len(m[0]))
print('smallest determinant rows',i,j,'factors',factors(best),'row contents')
for a in (i,j): print(a,[factors(e) for e in rows[a]],flush=True)
A=rows[i];B=rows[j]
v=[A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],best]
d=reduce(lambda a,b:a.gcd(b),v)
v=[q/d for q in v]
print('primitive normal kernel',[(str(q) if len(q)<18 else (len(q),q.degrees())) for q in v],flush=True)
lin=[sum((e*c for e,c in zip(row,v)),ctx.constant(0)) for row in rows]
print('nonzero linear contractions',[(k,len(q),factors(q)) for k,q in enumerate(lin) if q][:5],flush=True)
# A curve tangent to v has a second-order correction. Eliminate those corrections using the two same linear rows.
def quad(f):
    out=ctx.constant(0)
    for a in range(3):
        for b in range(a+1):
            coef=at(f.derivative(idx[a]).derivative(idx[b]))*(fmpq(1,2) if a==b else 1)
            out+=coef*v[a]*v[b]
    return out
qs=[quad(f) for f in fs]
conds=[best*q-det(row,B)*qs[i]-det(A,row)*qs[j] for row,q in zip(rows,qs)]
nd=[q for q in conds if q]
print('nonzero quadratic contractions',len(nd),'gcd',factors(reduce(lambda a,b:a.gcd(b),nd)),flush=True)
for k in sorted((k for k,q in enumerate(conds) if q),key=lambda k:len(conds[k]))[:2]:
    print('quadratic',k,factors(conds[k]),flush=True)
# GCD is only divisorial information. Test the ideal of all contractions over the open minor chart.
sc=[singular.ring(65521,['x','h','s','iv']),singular.ideal(lin+conds,char=65521),
    'ideal J=I,iv*h*s*('+singular.poly(best,char=65521)+')-1;','ideal BB=std(J);',
    singular.emit('dim','dim(BB)'),singular.emit('n','size(BB)')]
ans=singular.run('\n'.join(sc),timeout=90,max_rss_gb=2.6,cores='4-7')
print('residual inc x,h,s on minor chart',ans.summary(),ans.values if ans.ok else ans.reason)
if not ans.ok:raise SystemExit(3)
