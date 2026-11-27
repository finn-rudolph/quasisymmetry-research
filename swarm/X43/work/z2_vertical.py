# Last updated 2026-11-27 06:14 by X43
"""First-order lift of the extra Y-line in the Z2 annihilator, keeping t and Y symbolic."""
import sys
from pathlib import Path

from qslib import singular
from inputs import load_rows, spec, toric_setup, toric_transform, digest

source=Path(sys.argv[1])
char,rows=load_rows(source);assert char==0
variables,bd,A=toric_setup(spec('Z2'))
assert variables==['T','U','Y','V','R']
full=toric_transform(rows,variables,bd,A,2,['T'])
weights=(-6,6,0,-12,-6)
col_names=['U','Y','V','R','t']

def weight(ex,hg):
    return 12*sum(hg)+sum(e*w for e,w in zip(ex,weights))

def out_term(c,powers,rho=0):
    names=['U','Y','V','R','t','rho']
    return str(c)+''.join(f'*{x}^{k}' for x,k in zip(names,[*powers,rho]) if k)

values=[]
for row in full:
    top,={weight(ex,hg) for (hg,*ex) in row if not ex[0]}
    F=[]; d=[[] for _ in col_names]; G=[]
    for (hg,*ex),c in row.items():
        power_h,power_g=hg
        c*=6**power_g
        if not ex[0]:
            powers=[*ex[1:],power_h]
            if not powers[0] and not powers[3]:
                F.append(out_term(c,powers))
            for j,e in enumerate(powers):
                if not e:
                    continue
                v=powers.copy()
                v[j]-=1
                if not v[0] and not v[3]:
                    d[j].append(out_term(c*e,v))
        elif not ex[1] and not ex[4]:
            b=weight(ex,hg)-top;assert b in (-12,12)
            G.append(out_term(c,[*ex[1:],power_h],(b+12)//24))
    def poly(xs):
        return ('+'.join(xs) or '0').replace('+-','-')
    values.append((poly(F),[poly(xs) for xs in d],poly(G)))

for characteristic in [65521,0]:
    code=f'ring r=({characteristic},t,Y),(z),dp;'
    code+='poly V=-2/(3*t);poly rho=5/(42*t^2-108*t);'
    code+=f'ideal F={",".join(row[0] for row in values)};print("THIN "+string(size(F)==0));'
    code+='matrix J[23][5]='+','.join(v for row in values for v in row[1])+';'
    code+='matrix K[23][6]='+','.join(v for row in values for v in [*row[1],row[2]])+';'
    code+='print("RANK "+string(rank(J))+" "+string(rank(K)));'
    result=singular.run(code,timeout=65,max_rss_gb=1.0)
    print('VERTICAL',characteristic,digest(source),result.ok,result.reason,round(result.seconds,2),
          [z for z in result.output.splitlines() if z.startswith(('THIN','RANK'))],flush=True)
    if not result.ok:
        print(result.output[-350:])
        sys.exit(3)
