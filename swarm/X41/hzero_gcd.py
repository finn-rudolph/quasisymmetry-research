# Last updated 2026-11-22 18:17 by X41 (Codex), structural assistant
"""Exact common-factor analysis of conditional h=0 stage11; no solver."""
import gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/guard_hzero.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);start=time.time()
R=parse(d['R'],c,names);NN=[parse(r['N'],c,names) for r in d['rows']]
HH=[parse(r['H'],c,names) for r in d['rows']]
common=R.gcd(NN[0]).gcd(NN[1]);assert common and common.degrees()[0]>0
records={}
for label,f in [('R',R),('common',common),('H1',HH[0]),('H2',HH[1])]:
    unit,factors=f.factor();check=c.constant(unit)
    for q,m in factors:check*=q**m
    assert check==f
    records[label]={'unit':str(unit),'factors':[[str(q),int(m)] for q,m in factors]}
    print('FACTORS',label,[(str(q),int(m)) for q,m in factors],flush=True)
ratio=HH[0].leading_coefficient()/HH[1].leading_coefficient()
print('H RATIO',ratio,'difference zero',HH[0]==ratio*HH[1],flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
     'common':str(common),'factorizations':records,'H_ratio':str(ratio),'H_proportional':HH[0]==ratio*HH[1],
     'scope':'Exact common factor before any original-J check; defines a generic conditional h=0 curve.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000
(H/'runs/hzero_gcd.json.gz').write_bytes(payload)
print('DONE',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
