# Last updated 2026-11-26 19:05 by X43
"""Family K1 with the strict-e trace. Test ((I+T²):TU)+B0 fibrewise for all factors."""
import os, sys
from pathlib import Path
from qslib import msolve,singular
from inputs import digest
factors=['t-6','5*t-27','t-19300','t^2+32747*t+32790','t^2+56723*t+64151','t-3']
p=65521
work=Path(sys.argv[1]); mode=sys.argv[2]
archive=Path(os.environ.get('M83_SCRATCH','swarm/M83/scratch'))
if mode=='fibres':
    src=archive/'tfam_g6_65521_Bs_k1.ms'
    pi=msolve.parse_input(src.read_text()); assert pi.report.ok
    V=list(pi.variables); x=[v for v in V if v not in ('n','zg','t')]
    fs=[]
    for d in pi.polys:
        if any(e[V.index('zg')] or e[V.index('n')] for e in d):continue
        fs.append('+'.join(str(c)+''.join('*%s^%d'%(v,k) for v,k in zip(V,e) if k) for e,c in d.items()))
    for f in factors:
        if 't^2' in f:
            head=f'ring r=({p},t),({",".join(x)}),dp;minpoly={f};'
        else:
            val={'t-6':6,'5*t-27':27*pow(5,-1,p)%p,'t-19300':19300,'t-3':3}[f]
            head=f'ring r={p},({",".join(x)}),dp; poly t={val};'
        r=singular.run(head+'ideal J='+','.join(fs)+';ideal G=std(J); print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));',timeout=100,max_rss_gb=1)
        keep=[l for l in r.output.splitlines() if l.startswith(('DIM','LENGTH'))]
        print('FIBRE',digest(src),f,r.ok,r.reason,keep,flush=True)
        if not r.ok or not any(z in keep for z in ('DIM 0','DIM -1')):sys.exit(3)
    sys.exit(0)
unit=mode; U={'utT':'U','vtT':'W','rtT':'Z'}[unit]
src=archive/f't1cert_g6_65521_{unit}_k1.ms'
inp=msolve.parse_input(src.read_text());assert inp.report.ok and inp.char==p
V=list(inp.variables); target=work/f'{unit}_Tsquare.ms'
tup=tuple(int(v in ('T',U)) for v in V)
pol=[d for d in inp.polys if d!={tup:1}]
assert len(pol)==len(inp.polys)-1
msolve.write_input(str(target),pol,p,V)
rr=msolve.run_msolve(str(target),mode='g2',threads=2,linalg=2,timeout=450)
print('Tsquare',unit,digest(target),rr.summary(),flush=True)
if not rr.answer.ok: sys.exit(3)
a=msolve.read_answer(str(src)+'.out','g2');assert a.ok
code=f'ring r={p},({",".join(V)}),dp;ideal G={",".join(rr.answer.basis)};ideal J={",".join(a.basis)};attrib(G,"isSB",1);attrib(J,"isSB",1);ideal B=quotient(J,ideal(T)); ideal E=quotient(G,ideal(T*{U}));'
for f in factors:
    code+=f'print("K1 {f} "+string(reduce(1,std(E+B+ideal({f})))==0));'
r=singular.run(code,timeout=320,max_rss_gb=2.5)
print('K1_CHECK',digest(src),r.ok,r.reason,[l for l in r.output.splitlines() if l.startswith('K1 ')],flush=True)
if not r.ok: print(r.output[-400:]);sys.exit(3)
