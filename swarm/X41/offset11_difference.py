# Last updated 2026-11-22 16:59 by X41 (Codex), structural assistant
"""Exact comparison of the new stage-11 linear relation with the old one."""
import gzip,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/offset11_linear_certificate.json.gz').read_bytes()))
old=json.loads(gzip.decompress((H/'runs/offset_linear_certificate.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
A,B=[[parse(s,c,names) for s in r] for r in d['linear_rows']]
ratio=B[0].leading_coefficient()/A[0].leading_coefficient()
diff=[b-ratio*a for a,b in zip(A,B)]
print('RATIO',ratio,'DIFFERENCE TERMS',[len(f) for f in diff],flush=True)
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'ratio':str(ratio),'difference':[str(f) for f in diff]}
for i,f in enumerate(diff):
    unit,fac=f.factor();check=c.constant(unit)
    for q,e in fac:check*=q**e
    assert check==f
    record['factor_'+str(i)]={'unit':str(unit),'factors':[[str(q),e] for q,e in fac]}
    print('DIFF',i,'factor shapes',[(len(q),int(e),q.degrees()) for q,e in fac],flush=True)
    if len(f)<30:print('EXACT',str(f),flush=True)
E=max((parse(s,c,names) for s,e in old['determinant_factors']),key=len)
K=max((parse(s,c,names) for s,e in d['determinant_factors']),key=len)
G=E.gcd(K);print('GCD OLD/NEW EXCEPTION',G,flush=True)
record['exception_gcd']=str(G)
payload=gzip.compress((json.dumps(record,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
(H/'runs/offset11_difference.json.gz').write_bytes(payload)
