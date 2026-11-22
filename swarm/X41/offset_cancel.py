# Last updated 2026-11-22 16:44 by X41 (Codex), structural assistant
"""Authorized light cancellation of quadratic offset coefficients; no solver."""
import gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/offset_eliminate.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
zero=c.constant(0);start=time.time()
rows=[[parse(s,c,names) for s in r['coefficients']] for r in d['rows']]
records=[]
for i in range(len(rows)):
    for j in range(i+1,len(rows)):
        A=rows[i];B=rows[j]
        if A==B:continue
        k=next((k for k in range(2,5) if A[k] and B[k]),None)
        if k is None:continue
        if any(A[k]*B[l]!=B[k]*A[l] for l in range(2,5)):continue
        div=A[k].gcd(B[k]);ma=B[k]/div;mb=A[k]/div
        L=[ma*A[l]-mb*B[l] for l in range(2)]
        print('PROPORTIONAL',d['rows'][i]['index'],d['rows'][j]['index'],
              'multipliers',str(ma),str(mb),'linear terms',[len(x) for x in L],flush=True)
        common=L[0].gcd(L[1]) if any(L) else c.constant(0)
        rec={'pair':[d['rows'][i]['index'],d['rows'][j]['index']],
             'multipliers':[str(ma),str(mb)],'linear_coefficients':[str(x) for x in L],
             'common_factor':str(common),
             'primitive_linear_coefficients':[str(x/common) for x in L] if common else ['0','0']}
        if common:print('COMMON',str(common),'PRIMITIVE',[str(x/common) for x in L],flush=True)
        records.append(rec)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('soft memory bound')
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'chart_guard':d['chart_guard'],'base_guards':d['base_guards'],'linear_consequences':records,
     'scope':'Exact polynomial consequences; displayed common factors are NOT inverted.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000
(H/'runs/offset_cancel.json.gz').write_bytes(payload)
print('DONE seconds',time.time()-start,'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
