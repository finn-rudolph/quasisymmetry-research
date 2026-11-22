# Last updated 2026-11-22 16:46 by X41 (Codex), structural assistant
"""Factor recorded Gaussian contents, retaining all exceptional divisors."""
import gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/offset_rowrank.json.gz').read_bytes()))
old=json.loads(gzip.decompress((H/'runs/offset_eliminate.json.gz').read_bytes()))
names=old['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
sources=[('C3',old['chart_guard'])]
sources += [('content_'+str(i),s['removed_content']) for i,s in enumerate(d['steps'])]
sources += [('pivot_'+str(p['index']),p['coefficients'][p['column']]) for p in d['pivots']]
records=[];seen=set();start=time.time()
for label,s in sources:
    p=parse(s,c,names)
    if p.is_constant():continue
    p=p/p.leading_coefficient()
    if str(p) in seen:continue
    seen.add(str(p))
    print('START',label,'terms',len(p),'degrees',p.degrees(),flush=True)
    unit,fac=p.factor();check=c.constant(unit)
    for f,e in fac:check*=f**e
    assert check==p
    records.append({'label':label,'polynomial':str(p),'unit':str(unit),
                    'factors':[[str(f),e] for f,e in fac]})
    print('FACTORED',label,'factors',[(len(f),int(e),f.degrees()) for f,e in fac],
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:break
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'records':records,'scope':'Factorization check only; no listed divisor is implicitly inverted.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
assert len(payload)<2000000
(H/'runs/offset_rankfactors.json.gz').write_bytes(payload)
print('DONE',round(time.time()-start,3),flush=True)
