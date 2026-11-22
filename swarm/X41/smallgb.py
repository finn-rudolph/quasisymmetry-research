# Last updated 2026-11-22 15:16 by X41 (Codex)
"""Singular on the structurally reduced 3-column system; all output is bounded."""
import sys,json,gzip,subprocess,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
L=int(sys.argv[1]); mode=sys.argv[2] if len(sys.argv)>2 else 'generic'
path=HERE/'runs'/'reduced_L11.json'
if path.exists():
    d=json.loads(path.read_text())
    with gzip.open(str(path)+'.gz','wt') as f:json.dump(d,f)
    path.unlink()
else:
    with gzip.open(str(path)+'.gz','rt') as f:d=json.load(f)
av=d['par'][2:]; av=av[:L-5]
# L9: a2..a5, L10: a2..a6, L11: a2..a7 (free last tail omitted).
allvars=['vs1','vr2','vr3']+av
params='(0,h0,g0)' if mode=='generic' else '0'
polys=[]
for r in d['residual']:
    if r['st']>L:continue
    p=' + '.join('('+f+')'+('' if v=='s0' else '*'+{'s1v':'vs1','nr2':'vr2','nr3':'vr3'}[v]) for v,f in r['r'].items())
    polys.append(p)
if mode!='generic':
    h,g=map(int,mode.split(','))
    polys=[p.replace('h0',f'({h})').replace('g0',f'({g})') for p in polys]
tag=f'gb{L}_{mode.replace(",","_")}'
out=HERE/'runs'/f'{tag}.basis.txt'
script='option(redSB);\nring R='+params+',('+','.join(allvars)+'),(lp(3),dp);\nideal I='+',\n'.join(polys)+';\n'
script+='ideal G=std(I);\nprint("DIM "+string(dim(G))+" SIZE "+string(size(G))+" MULT "+string(mult(G)));\n'
script+=f'write("{out}",G);\nquit;\n'
sing=HERE/'runs'/f'{tag}.sing';sing.write_text(script)
print('input',sing,'bytes',len(script),flush=True)
t=time.time();run=subprocess.run(['Singular','-q',str(sing)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=480)
print(run.stdout);print('elapsed',time.time()-t,'exit',run.returncode,flush=True)
