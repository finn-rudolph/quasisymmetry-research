# Last updated 2026-11-27 06:18 by X43
"""Check that the normalized thin Z2 rows have no t-t0 torsion."""
import argparse
from collections import defaultdict
import sys
from pathlib import Path

from qslib import msolve,singular
from inputs import digest

parser=argparse.ArgumentParser()
parser.add_argument('source',type=Path)
parser.add_argument('target',type=Path)
parser.add_argument('slope',type=int)
parser.add_argument('--threads',type=int,default=2)
parser.add_argument('--time',type=float,default=110)
parser.add_argument('--post-time',type=float,default=60)
parser.add_argument('--memory',type=float,default=2.5)
parser.add_argument('--prepare',action='store_true')
args=parser.parse_args()
source,target,slope=args.source,args.target,args.slope
p=65521
ip=msolve.parse_input(source.read_text())
assert ip.report.ok and ip.char==p and slope*(8*slope+6)%p
pos={v:i for i,v in enumerate(ip.variables)}
plane='g0' in ip.variables
filtered=[v for v in ip.variables if v not in ['T','zg','g0']]
variables=['t' if v=='h0' else v for v in filtered]
rows=[]
for row in ip.polys:
    # The guard is invertible near the slope. T=0 is the thin restriction.
    if any(ex[pos['zg']] for ex in row):
        continue
    coeffs=defaultdict(int)
    for ex,c in row.items():
        if ex[pos['T']]:
            continue
        k=tuple(ex[pos[v]] for v in filtered)
        factor=pow(6,ex[pos['g0']],p) if plane else 1
        coeffs[k]=(coeffs[k]+int(c)*factor)%p
    pol={e:c for e,c in coeffs.items() if c}
    if pol: rows.append(pol)
assert len(rows)==23
msolve.write_input(str(target),rows,p,variables)
print('INPUT',digest(source),digest(target),flush=True)
if args.prepare:
    sys.exit(0)
run=msolve.run_msolve(str(target),mode='g2',linalg=2,threads=args.threads,
                     timeout=args.time,max_rss_gb=args.memory)
print('THIN_INPUT',digest(source),digest(target),run.summary(),flush=True)
if not run.answer.ok:
    sys.exit(3)
code=f'ring r={p},({",".join(variables)}),dp;ideal I={",".join(run.answer.basis)};attrib(I,"isSB",1);'
code+=f'ideal J=quotient(I,ideal(t-{slope}));int regular=size(reduce(J,I))==0;print("REGULAR "+string(regular));'
code+=f'if(regular==0){{ideal B=std(quotient(I,J)+ideal(t-{slope},U,Y,R,{3*slope}*V+2));regular=reduce(1,B)==0;}}'
code+='print("LOCAL_REGULAR "+string(regular));'
r=singular.run(code,timeout=args.post_time,max_rss_gb=args.memory)
print('SLOPE',slope,r.ok,r.reason,round(r.seconds,2),
      [x for x in r.output.splitlines() if x.startswith(('REGULAR ','LOCAL_REGULAR '))],flush=True)
if not r.ok:
    print(r.output[-350:])
    sys.exit(3)
