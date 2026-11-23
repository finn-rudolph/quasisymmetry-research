# Last updated 2026-11-22 21:42 by X41 (Codex), structural assistant
"""Exact rational factors of the on-support parameter bound; retains every factor."""
import argparse,json,gzip,subprocess,time,resource
from pathlib import Path
from flint import fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',required=True);args=ap.parse_args();line=args.line;start=time.time()
d=json.loads(gzip.decompress((H/'runs'/('guard_explicit_'+line+'_core.json.gz')).read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);W=fmpq_poly([1]);x=fmpq_poly([0,1])
for row in d['parameter_factors']:
    f=parse(row['polynomial'],c,d['names']);q=[0]*(f.degrees()[-1]+1)
    for m,a in f.to_dict().items():assert not any(m[:-1]);q[m[-1]]=a
    v=fmpq_poly(q)
    while not v[0]:v,r=divmod(v,x);assert not r
    v/=v[v.degree()];v/=v.gcd(v.derivative());W*=v/W.gcd(v)
print('FACTORING degree',W.degree(),flush=True)
scalar,ff=W.factor();prod=fmpq_poly([scalar])
for f,e in ff:prod*=f**e
assert prod==W
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'degree':W.degree(),
     'scalar':str(scalar),'factors':[{'degree':f.degree(),'exponent':int(e),'coefficients':[str(q) for q in f.coeffs()]} for f,e in ff]}
packed=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(packed)<1900000
(H/'runs'/('guard_on_factor_'+line+'.json.gz')).write_bytes(packed)
print('FACTORS',[(f.degree(),int(e)) for f,e in ff],'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
