# Last updated 2026-11-22 21:48 by X41 (Codex), structural assistant
"""Exact factor inspection of the universal cofactor quadratics on a guard support."""
import argparse,json,gzip,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',required=True);args=ap.parse_args();line=args.line;start=time.time()
d=json.loads(gzip.decompress((H/'runs'/('guard_on_finite_'+line+'_p65521.json.gz')).read_bytes()))
c=fmpq_mpoly_ctx.get(['B','z'],ordering=Ordering.lex)
rows=[[parse(s,c,['B','z']) for s in row['linear_quadratic']] for row in d['raw_cofactor_quadratics']]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'records':[]}
for label,f in [('Q0',rows[0][1]),('Q1',rows[1][1]),('quadratic_gcd',rows[0][1].gcd(rows[1][1]))]:
    a,ff=f.factor();prod=c.constant(a)
    for q,e in ff:prod*=q**e
    assert prod==f
    out['records'].append({'label':label,'polynomial':str(f),'scalar':str(a),'factors':[[str(q),int(e)] for q,e in ff]})
    print(label,'factors',[(len(q),q.degrees(),int(e)) for q,e in ff],'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
packed=gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0);assert len(packed)<1900000
(H/'runs'/('guard_cofactor_factors_'+line+'.json.gz')).write_bytes(packed)
