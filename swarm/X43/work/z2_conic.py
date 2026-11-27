# Last updated 2026-11-27 06:11 by X43
"""Compute the cotangent of the first T-annihilator at the generic Z2 conic."""
from collections import defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
import sys

from qslib import msolve, singular
from inputs import digest

src=Path(sys.argv[1])
slope=int(sys.argv[2]) if len(sys.argv)>2 else None
out=Path(sys.argv[3]) if len(sys.argv)>3 else None
maximal_order=int(sys.argv[4]) if len(sys.argv)>4 else 2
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

if slope is None:
    code=f'ring r=({p},t),(v,R,U,Y,c,T),ds;option(redSB);'
else:
    assert slope*(slope+6*28080)%p
    order='dp' if out else 'ds'
    code=f'ring r={p},(v,R,U,Y,c,T),{order};option(redSB);short=0;poly t={slope};'
code+='poly V=(v-2)/(3*t);poly rho=(c-7800)/(t^2+6*28080*t);'
m2=['*'.join(values) for values in combinations_with_replacement(locals_,maximal_order)]
code+=f'ideal M=std(ideal({",".join(m2)}));'
code+='ideal J=T^2,'+','.join('T*'+z for z in m2)+';'
for i,(F,G) in enumerate(rows,1):
    code+=f'J[{i+len(m2)+1}]=({F})+T*reduce(({G}),M);'
if out:
    count=len(m2)+len(rows)+1
    program=code+f'int i;for(i=1;i<={count};i++){{print("ROW "+string(J[i]));}}'
    result=singular.run(program,timeout=40,max_rss_gb=1)
    assert result.ok,result.output[-300:]
    variables=[*locals_,'T']
    polynomials=[msolve.parse_polynomial(s[4:],variables)
                 for s in result.output.splitlines() if s.startswith('ROW ')]
    assert len(polynomials)==count
    msolve.write_input(str(out),[p for p in polynomials if p],p,variables)
    run=msolve.run_msolve(str(out),timeout=90,max_rss_gb=2.4,threads=2,mode='g2',linalg=2)
    print('CONTROL_INPUT',digest(out),run.summary(),flush=True)
    if not run.answer.ok:
        sys.exit(3)
    code=f'ring r={p},(v,R,U,Y,c,T),dp;ideal G={",".join(run.answer.basis)};attrib(G,"isSB",1);'
else:
    code+='ideal G=std(J);'
code+='poly A;'
for name in ['1',*locals_,'U*Y','Y^2']:
    code+=f'A=reduce(T*{name},G);print("NF {name} "+string(A));'
code+='ideal B=std(G+ideal(T*Y));'
for name in ['1',*locals_]:
    code+=f'A=reduce(T*{name},B);print("PRODUCT_NF {name} "+string(A));'
code+='ideal N=std(quotient(G,ideal(T)));print("ANN_LENGTH "+string(vdim(N)));'
r=singular.run(code,timeout=100,max_rss_gb=2.1)
print('Z2_LOCAL',digest(src),'slope',slope,r.ok,r.reason,round(r.seconds,2),r.peak_rss_kb,flush=True)
print(*(z[:500] for z in r.output.splitlines() if z.startswith(("NF ","PRODUCT_NF ","ANN_LENGTH "))),sep=chr(10))
if not r.ok:
    print(r.output[-500:])
    sys.exit(3)
