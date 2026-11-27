# Last updated 2026-11-27 05:57 by X43
"""Derive the first-order corner product test from syzygies on the normalized line."""
import argparse
from collections import defaultdict
from functools import reduce
from math import gcd
from pathlib import Path

from qslib import msolve, singular
from inputs import digest

parser=argparse.ArgumentParser()
parser.add_argument('src',type=Path)
parser.add_argument('dest',type=Path)
parser.add_argument('unit',choices=['rtT','utT','Z2'])
parser.add_argument('--prepare',action='store_true')
parser.add_argument('--product',choices=['Y','UY'],default='Y',
                    help='second boundary at Z2, for the truncated product membership')
args=parser.parse_args()
p=65521
weights={
    'utT': {'T':-6,'U':6,'V':-12,'R':0,'Q':-6},
    'rtT': {'T':-6,'Z':6,'Up':0,'Vp':-12,'Q':-6},
    'Z2': {'T':-6,'U':6,'Y':0,'V':-12,'R':-6},
}
w=weights[args.unit]
data=msolve.parse_input(args.src.read_text()); assert data.report.ok and data.char==p
names=list(data.variables)
position={v:names.index(v) for v in names}
second={'rtT':['Z'],'utT':['U'],'Z2':list(args.product)}[args.unit]
U='*'.join(second)
U2='*'.join(v+'^2' for v in second)
jets=[v for v in names if v in w and v!='T']
assert len(jets)==4
parameters=jets+['t']
processed=[]
for row in data.polys:
    if len(row)==1 or any(e[position['zg']] for e in row):
        continue
    row_degrees={12*(e[-2]+e[-1])+sum(e[position[v]]*wi for v,wi in w.items())
                 for e in row if e[position['T']]==0}
    assert len(row_degrees)==1
    degree,=row_degrees
    thin=defaultdict(int)
    thick=defaultdict(int)
    for e,c in row.items():
        order=e[position['T']]
        assert order in (0,1)
        expo=tuple(e[position[v]] for v in jets)+(e[-2],)
        value=int(c)*pow(6,e[-1],p)
        if not order:
            thin[expo]=(thin[expo]+value)%p
        elif any(e[position[v]]<2 for v in second):
            shift=12*(e[-2]+e[-1])+sum(e[position[v]]*wi for v,wi in w.items())-degree
            thick[expo+(shift,)]=(thick[expo+(shift,)]+value)%p
    processed.append((thin,thick))
assert len(processed)==23
all_weights={e[-1] for _,row in processed for e in row}
min_weight=min(all_weights)
power=reduce(gcd,(e-min_weight for e in all_weights))
if power==0: power=1
line_names=','.join(parameters)
ambient=parameters+['b']
def format_poly(poly,variables):
    return '+'.join(str(c)+''.join(f'*{v}^{i}' for v,i in zip(variables,ex) if i)
                    for ex,c in poly.items() if c) or '0'
equations=[format_poly(thin,parameters) for thin,_ in processed]
shifts=[format_poly({e[:-1]+((e[-1]-min_weight)//power,):c for e,c in thick.items()},ambient)
        for _,thick in processed]
args.dest.mkdir(exist_ok=True,parents=True)
out=(args.dest/(args.unit+'_corner_syz.txt')).resolve()
code=f'ring r={p},({line_names}),dp;ideal F={",".join(equations)};matrix S=syz(F);print("SYZ "+string(nrows(S))+" "+string(ncols(S)));'
code+=f'ring ext={p},({",".join(ambient)}),dp;short=0;ideal F=imap(r,F);matrix L[1][23]={",".join(shifts)};matrix S=imap(r,S);matrix K=L*S;'
code+=f'ideal G=std(F+ideal({U2}));'
code+='print("IMAGE "+string(ncols(K)));'
code+=f'print("SHAPE "+string(size(G)));for(int i=1;i<=ncols(K);i++){{write("{out}",string(reduce(K[1,i],G)));}}'
cmd=(args.dest/(args.unit+'_corner_syz.sing')).resolve()
cmd.write_text(code)
print('SOURCE',digest(args.src),'SINGULAR',digest(cmd),'WEIGHTS',sorted(all_weights),min_weight,power,flush=True)
if args.prepare:
    raise SystemExit(0)
if out.exists():out.unlink()
r=singular.run(code,timeout=140,max_rss_gb=2.2)
print('SYZYGIES',r.ok,r.reason,round(r.seconds,2),r.peak_rss_kb,
      [x for x in r.output.splitlines() if x.startswith(('SYZ','IMAGE','SHAPE'))],flush=True)
if not r.ok:
    print(r.output[-450:])
    raise SystemExit(3)
rows=[msolve.parse_polynomial(line,ambient) for line in out.read_text().splitlines() if line and line!='0']
equations_native=[{e+(0,):int(c) for e,c in thin.items() if c}
                  for thin,_ in processed]
full=ambient+['zg']
def pack(row):return {e+(0,):c for e,c in row.items()}
target=args.dest/(args.unit+'_K1.ms')
guard=msolve.parse_polynomial('8*zg^4*b*t^2+6*zg^4*b*t-1',full)
allrows=[pack(row) for row in equations_native+rows]+[msolve.parse_polynomial(U2,full),guard]
msolve.write_input(str(target),allrows,p,full)
print('K1',digest(target),len(allrows),flush=True)
run=msolve.run_msolve(str(target),timeout=120,threads=2,mode='g2',linalg=2)
print(run.summary(),flush=True)
if not run.answer.ok: raise SystemExit(3)
code=f'ring ext={p},({",".join(full)}),dp; ideal G={",".join(run.answer.basis)};attrib(G,"isSB",1);'
code+=f'print("U_MEMBER "+string(reduce({U},G)==0));'
code+=f'ideal A=std(quotient(G,ideal({U})));ideal C=std(eliminate(A,{"*".join(jets+["zg"])}));print("EXC "+string(C));'
r=singular.run(code,timeout=80,max_rss_gb=2.0)
print('TEST',r.ok,r.reason,[x[:500] for x in r.output.splitlines() if x.startswith(('EXC','U_MEMBER'))],flush=True)
if not r.ok: raise SystemExit(3)
