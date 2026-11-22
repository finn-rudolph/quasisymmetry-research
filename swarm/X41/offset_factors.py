# Last updated 2026-11-22 16:38 by X41 (Codex), structural assistant
"""Authorized light exact factor inspection; no solver, no branch discarded."""
import gzip,json,time,resource,subprocess,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;p=H/'runs'/'affine_offsets.json.gz'
d=json.loads(gzip.decompress(p.read_bytes()));c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
records=[];seen=set();start=time.time()
for row in d['rows']:
    if row['constant_terms'] or row['terms']>900 or row['polynomial'] in seen:continue
    seen.add(row['polynomial']);f=parse(row['polynomial'],c,d['names'])
    print('FACTOR START',row['index'],row['label'],'terms',len(f),flush=True)
    content,factors=f.factor()
    rec={'index':row['index'],'label':row['label'],'content':str(content),'factors':[]}
    rebuilt=c.constant(content)
    for z,m in factors:
        rebuilt*=z**m
        nd=max((sum(mon[2:5]) for mon in z.to_dict()),default=0)
        rec['factors'].append({'power':int(m),'offset_degree':int(nd),'terms':len(z),'polynomial':str(z)})
    assert rebuilt==f
    records.append(rec)
    print('FACTORED',row['index'],[(q['power'],q['offset_degree'],q['terms']) for q in rec['factors']],
          'elapsed',round(time.time()-start,3),'maxrss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:break
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'records':records}
(H/'runs'/'offset_factors.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE',round(time.time()-start,3),flush=True)
