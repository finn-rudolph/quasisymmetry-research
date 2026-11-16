"""Read-only exact multiplication check of a cleared Q(u) certificate."""
import sys,json,gzip
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
stem=Path('swarm/X34/m22')/(sys.argv[1] if len(sys.argv)>1 else 'parameter')
meta=json.loads(stem.with_suffix('.certificate.json').read_text());D=json.loads(Path(meta['model']).read_text());C=fmpq_mpoly_ctx.get(D['active'],ordering='degrevlex');P=lambda x:fmpq_mpoly(x,C)
target=P(meta['target']);assert target and all(not d for d in target.degrees()[1:])
acc=C.constant(0)
for i,e in enumerate(D['equations'],1):
 h=P(gzip.decompress(Path(str(stem)+f'_h{i}.txt.gz').read_bytes()).decode());acc+=h*P(e)
assert acc==target
fac=C.constant(1)
for f,k in meta['denominator_factors']:fac*=P(f)**k
q,r=divmod(target,fac);assert not r and q and q.is_constant()
print('EXACT_PARAMETER_CERTIFICATE_PASS',meta['parameter'],'target degree',target.degrees()[0],'factors',meta['denominator_factors'],flush=True)
