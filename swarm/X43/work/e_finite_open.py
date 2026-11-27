# Last updated 2026-11-27 00:16 by X43
"""Record the common low-degree complement and scalar fibres used in the finiteness argument."""
import sys
from pathlib import Path
from flint import nmod_mpoly, nmod_mpoly_ctx
from qslib import msolve
from inputs import digest

root=Path(sys.argv[1]); p=65521
B=nmod_mpoly_ctx.get(['h','g'],p); h,g=B.gens()
out=root/'bnnew.ms.out'; ans=msolve.read_answer(str(out),'g2')
assert ans.ok
names=['a2','a3','sig','zg','h0','g0']
base=[]
for row in ans.basis:
    d=msolve.parse_polynomial(row,names)
    if all(not any(e[:-2]) for e in d):
        base.append(B.from_dict({e[-2:]:int(c) for e,c in d.items()}))
assert len(base)==1
polys={'guard':h*g*(8*h+g),'slope':g-2*h,'equal slopes':g-h,
       'quadratic':12217*h*h-11108*h*g+g*g,
       'cubic':3642*h**3-20026*h*h*g+h*g*g+6370*h-9555*g,
       'double line':7279*h+g,'Z2':h*h+28080*h*g+7800,'Bn':base[0]}
print('Bn basis',digest(out))
for H in [63680,18233,9134,13]:
    values={name:int(f(H,6)) for name,f in polys.items()}
    print('AT',H,6,values,flush=True)
    assert all(values.values())
print('CRT factors on g=6')
for name,p in polys.items():
    if name not in ('guard','Bn'):
        print(name,p.subs({'g':6}).factor()[1])

prime=65521
plane=root/'q/Bs_bd_g1.ms'
line=Path('swarm/M83/scratch/tfam_g6_65521_Bs_k1.ms')
def thin_line_rows(path, substitute):
    data=msolve.parse_input(path.read_text()); assert data.report.ok
    variables=list(data.variables)
    params=['h0','g0'] if substitute else ['t']
    pos=[variables.index(v) for v in ['a2','a3','sig','m',params[0]]]
    rows=set()
    for row in data.polys:
        if any(e[variables.index('zg')] for e in row):
            continue
        coefficients={}
        for e,c in row.items():
            if e[variables.index('n')]:
                continue
            ex=tuple(e[j] for j in pos)
            value=int(c)*pow(6,e[variables.index('g0')],prime) if substitute else int(c)
            coefficients[ex]=(coefficients.get(ex,0)+value)%prime
        if any(coefficients.values()):
            lead=next(coefficients[ex] for ex in sorted(coefficients) if coefficients[ex])
            rows.add(tuple(sorted((k,c*pow(lead,-1,prime)%prime) for k,c in coefficients.items() if c)))
    return rows
match=thin_line_rows(plane,True)==thin_line_rows(line,False)
print('NATIVE LINE EQUALITY',digest(plane),digest(line),match)
assert match
