# Last updated 2026-11-27 06:03 by X43
"""Compute the cotangent of the first T-annihilator at the generic Z2 conic."""
from collections import defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
import sys

from qslib import msolve, singular
from inputs import digest

src=Path(sys.argv[1])
p=65521
pi=msolve.parse_input(src.read_text())
assert pi.report.ok and pi.char==p
positions={v:i for i,v in enumerate(pi.variables)}
assert set(positions)=={'T','U','Y','R','V','zg','h0','g0'}
weights={'T':-6,'U':6,'Y':0,'V':-12,'R':-6}
locals_=['v','R','U','Y','c']
names=['R','U','Y','V','t','rho']

def degree(ex):
    return 12*(ex[-2]+ex[-1])+sum(ex[positions[v]]*w for v,w in weights.items())

def fmt(d):
    return '+'.join(str(c)+''.join(f'*{v}^{i}' for v,i in zip(names,ex) if i)
                    for ex,c in d.items() if c) or '0'

rows=[]
for f in pi.polys:
    if len(f)==1 or any(ex[positions['zg']] for ex in f):
        continue
    shifts={degree(ex) for ex in f if not ex[positions['T']]}
    shift,=shifts
    F=[defaultdict(int),defaultdict(int)]
    for ex,c in f.items():
        order=ex[positions['T']]
        assert order in (0,1)
        power=degree(ex)-shift
        k=0
        if order:
            assert power in (-12,12)
            k=(power+12)//24
        idx=tuple(ex[positions[v]] for v in names[:4])+(ex[-2],k)
        F[order][idx]=(F[order][idx]+c*pow(6,ex[-1],p))%p
    rows.append(tuple(map(fmt,F)))
assert len(rows)==23

code=f'ring r=({p},t),(v,R,U,Y,c,T),ds;option(redSB);'
code+='poly V=(v-2)/(3*t);poly rho=(c-7800)/(t^2+6*28080*t);'
m2=[a+'*'+b for a,b in combinations_with_replacement(locals_,2)]
code+=f'ideal M=std(ideal({",".join(m2)}));'
code+='ideal J=T^2,'+','.join('T*'+z for z in m2)+';'
for i,(F,G) in enumerate(rows,1):
    code+=f'J[{i+16}]=({F})+T*reduce(({G}),M);'
code+='ideal G=std(J);poly A;'
for name in ['1',*locals_]:
    code+=f'A=reduce(T*{name},G);print("NF {name} "+string(A));'
code+='ideal B=std(G+ideal(T*Y));'
for name in ['1',*locals_]:
    code+=f'A=reduce(T*{name},B);print("PRODUCT_NF {name} "+string(A));'
r=singular.run(code,timeout=100,max_rss_gb=2.1)
print('Z2_LOCAL',digest(src),r.ok,r.reason,round(r.seconds,2),r.peak_rss_kb,flush=True)
print(*(z[:500] for z in r.output.splitlines() if z.startswith(("NF ","PRODUCT_NF "))),sep=chr(10))
if not r.ok:
    print(r.output[-500:])
    sys.exit(3)
