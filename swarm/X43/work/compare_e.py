# Last updated 2026-11-26 19:00 by X43
"""Compare the leading coefficient with the computed chart contractions, up to base-field units."""
import sys
from pathlib import Path
from flint import nmod_mpoly, nmod_mpoly_ctx
from qslib import msolve
from inputs import digest

root=Path(sys.argv[1]); p=65521
fp=root/'proj/e20.txt'; C=nmod_mpoly_ctx.get(['x','b','y','m','h','g'],p)
B=nmod_mpoly_ctx.get(['h','g'],p); h,g=B.gens(); F=nmod_mpoly(fp.read_text(),ctx=C)
coeff=[B.from_dict({e[-2:]:v for e,v in F.to_dict().items() if e[3]==i}) for i in range(21)]
print('F total degree',F.total_degree(),'coefficient degrees', [s.total_degree() for s in coeff])
assert F.total_degree()==66
names=['a2','a3','sig','zg','h0','g0']
basis=msolve.read_answer(str(root/'bnnew.ms.out'),'g2')
assert basis.ok
base=[]
for poly in basis.basis:
    d=msolve.parse_polynomial(poly,names)
    if all(not any(e[:-2]) for e in d):
        base.append(B.from_dict({e[-2:]:int(c) for e,c in d.items()}))
assert len(base)==1
tests={'Bn mp=0':base[0],'Z2/T':h**2+28080*h*g+7800,
       'crt/T cubic':3642*h**3-20026*h**2*g+h*g**2+6370*h-9555*g}
for name,fac in tests.items():
    print('LC GCD',name,fac.total_degree(),coeff[-1].gcd(fac).total_degree())
print('SHA',digest(fp),digest(root/'bnnew.ms.out'))
