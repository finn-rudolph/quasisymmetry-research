# Last updated 2026-11-27 00:15 by X43
"""Projective scalar fibres and Newton polygons of the e-characteristic polynomial."""
import sys
from collections import Counter
from pathlib import Path
from flint import nmod_mpoly_ctx, nmod_mpoly, nmod_poly
from qslib import singular
from inputs import digest

source=Path(sys.argv[1]); p=65521
C=nmod_mpoly_ctx.get(['x','b','y','m','h','g'],p)
F=nmod_mpoly(source.read_text(),ctx=C)
V=nmod_mpoly_ctx.get(['m','t','l'],p)
m,t,l=V.gens(); zero=V.constant(0)
print('F',digest(source))
for name,h,g in [('8h+g',t,-8*t+l),('g-2h',t,2*t+l),('h',l,t),('g',t,l)]:
    f=F.compose(zero,zero,zero,m,h,g,ctx=V)
    exponents=[min(e[-1] for e in f.to_dict() if e[0]==i) for i in range(21)]
    hull=[]
    for i,j in enumerate(exponents):
        while len(hull)>=2:
            a,b=hull[-2]; c,d=hull[-1]
            if (d-b)*(i-c)<(j-d)*(c-a):
                break
            hull.pop()
        hull.append((i,j))
    print('WALL',name,'orders',exponents,'hull',hull)
    for (a,b),(c,d) in zip(hull,hull[1:]):
        face=V.from_dict({(i-a,j,0):v for (i,j,k),v in f.to_dict().items()
                         if a<=i<=c and (k-b)*(c-a)==(i-a)*(d-b)})
        ge=face.gcd(face.derivative('m'))
        print('FACE',c-a,'gcd m degree',ge.degrees()[0], 'tail',str(ge)[:200])
        if name=='g':
            print('G0 FACTOR PROFILE',[(factor.degrees()[0], multiplicity)
                                        for factor,multiplicity in face.factor()[1]],flush=True)

R=nmod_mpoly_ctx.get(['m','t'],p)
m,t=R.gens(); z=R.constant(0)
f=F.compose(z,z,z,m,t,R.constant(6),ctx=R)
cf=[]
for i in range(21):
    coeff={b:v for (a,b),v in f.to_dict().items() if a==i}
    cf.append(nmod_poly([coeff.get(j,0) for j in range(max(coeff)+1)],p))
d=f.discriminant('m')
cd={b:v for (a,b),v in d.to_dict().items()}
dis=nmod_poly([cd.get(j,0) for j in range(max(cd)+1)],p)
fmt=lambda poly: str(poly).replace('x','t')
for fac,e in dis.factor()[1]:
    if fac.degree()>15:
        continue
    degree=fac.degree()
    var='m'
    if degree>1:
        head=f'ring R=({p},t),(m),dp;minpoly={fmt(fac)};'
        poly='+'.join(f'({fmt(c%fac)})*m^{i}' for i,c in enumerate(cf))
    else:
        root=-int(fac[0])*pow(int(fac[1]),-1,p)%p
        head=f'ring R={p},(m),dp;'
        poly='+'.join(f'{c(root)}*m^{i}' for i,c in enumerate(cf))
    code=head+'poly F='+poly+'; print("DEG "+string(deg(F))); print("GCD "+string(deg(gcd(F,diff(F,m)))));'
    r=singular.run(code,timeout=20)
    assert r.ok and 'DEG ' in r.output and 'GCD ' in r.output,r.output
    print('LINE',fmt(fac),'degree',degree,'mult',e,[x for x in r.output.splitlines() if x.startswith(('DEG','GCD'))],flush=True)
