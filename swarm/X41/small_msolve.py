# Last updated 2026-11-22 15:34 by X41 (Codex)
"""Bounded calibration of the 3-normal reduced system, not a parameter campaign."""
import sys,gzip,json,time,subprocess
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq_mpoly, Ordering
from qslib import msolve
from bounded_inverse import parse_specialized
HERE=Path(__file__).resolve().parent
L=int(sys.argv[1]);p=int(sys.argv[2]);H=Fraction(sys.argv[3]) if len(sys.argv)>3 else Fraction(1);G=Fraction(sys.argv[4]) if len(sys.argv)>4 else Fraction(6)
with gzip.open(HERE/'runs'/'reduced_L11.json.gz','rt') as f:d=json.load(f)
av=d['par'][2:L-3];names=['vs1','vr2','vr3']+av
ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex);gen=ctx.gens();polys=[]
for s in d['guards']:assert parse_specialized(s,ctx,names,H,G)
for row in d['residual']:
    if row['st']>L:continue
    fs=[parse_specialized(row['r'].get(v,'0'),ctx,names,H,G) for v in ['s1v','nr2','nr3','s0']]
    f=fs[3]+sum((fs[i]*gen[i] for i in range(3)),ctx.constant(0))
    if f:polys.append(f)
tag=f'small_L{L}_p{p}_h{str(H).replace("/","o").replace("-","m")}_g{str(G).replace("/","o").replace("-","m")}'
base=HERE/'runs'/tag
info=msolve.write_input(str(base)+'.ms',polys,p,names)
print('input',info.sha256,'nvar',len(names),'nrows',len(polys),flush=True)
r=msolve.run_msolve(str(base)+'.ms',str(base)+'.answer.txt',timeout=120,mode='g2',threads=4)
a=r.answer
print('seconds',r.seconds,'rss',r.max_rss_kb,'ok',a.ok,'reason',a.reason,'unit',a.is_unit,'vdim',a.vdim() if a.ok else None,flush=True)
if a.ok and not a.is_unit:
    print('basis elements',len(a.basis),'max chars',max(map(len,a.basis)),flush=True)
    # Preserve exact solver output; a second solver can certify existence by
    # direct substitution of its triangular parametrisation in original rows.
    script='option(redSB); short=0;\nring R='+str(p)+',('+','.join(names)+'),dp;\nideal I='+',\n'.join(str(f) for f in polys)+';\nideal G='+',\n'.join(a.basis)+';\n'
    script+='print("input remainder "+string(reduce(I,G)));\nring S='+str(p)+',('+','.join(names)+'),lp;\nideal H=fglm(R,G);\n'
    script+=f'write("{base}.lex.txt",H);\nprint("LEX DIM "+string(dim(H))+" MULT "+string(mult(H)));\nquit;\n'
    Path(str(base)+'.sing').write_text(script)
    print('Singular verifier input written NOT RUN',str(base)+'.sing',flush=True)
