"""Independent exact-rational verification of X30 Bezout multipliers.

The producer uses Singular (potentially modular arithmetic).  This checker
uses python-flint rational polynomial multiplication, reads the original
X28 source ideal afresh, and does not import producer code.

Run: swarm/sw run X30 swarm/X30/audit_certificate.py PREFIX
where PREFIX_m1.txt[.gz], ..., PREFIX_m7.txt[.gz] store multipliers.
"""
import argparse, gzip, hashlib, json, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq_mpoly

ap=argparse.ArgumentParser()
ap.add_argument('prefix')
ap.add_argument('--model',help='Optional exact-Q JSON model with variables/equations')
args=ap.parse_args()
start=time.time()
if args.model:
    source=Path(args.model)
    model=json.loads(source.read_text())
    assert model.get('prime',0)==0
    names=model['variables'];parts=model['equations']
    C=fmpq_mpoly_ctx.get(tuple(names),ordering='degrevlex')
    generators=[fmpq_mpoly(f,C) for f in parts]
else:
    source=Path('swarm/X28/runs/circular_parametric_linear_reduced.sing')
    text=source.read_text()
    assert text.startswith('ring r=0,(sat,h,P,x,w),dp;')
    parts=text.split('ideal I=',1)[1].split(';',1)[0].split(',')
    assert len(parts)==7
    C=fmpq_mpoly_ctx.get(('s0','h','P','x','w'),ordering='degrevlex')
    generators=[fmpq_mpoly(f.replace('sat','s0'),C) for f in parts]
    s0,h,P,x,w=C.gens()
    assert generators[-1]==s0*x*w*(w-1)-1
sum_product=C.constant(0)
records=[]
manifest_path=Path(args.prefix+'_multipliers.json')
manifest=json.loads(manifest_path.read_text()) if manifest_path.exists() else None
for i,f in enumerate(generators,1):
    path=Path(args.prefix+'_m%d.txt'%i)
    if manifest is not None:
        raw=b''.join(gzip.decompress(Path(p).read_bytes()) for p in manifest[str(i)])
        path=manifest_path
    elif path.exists():raw=path.read_bytes()
    else:
        path=Path(str(path)+'.gz')
        raw=gzip.decompress(path.read_bytes())
    multiplier=fmpq_mpoly(raw.decode().strip(),C)
    sum_product+=multiplier*f
    records.append({'file':str(path),'terms':len(multiplier),
                    'degree':multiplier.total_degree(),
                    'sha256_uncompressed':hashlib.sha256(raw).hexdigest()})
    print('multiplier',i,'terms',len(multiplier),'accumulated_terms',len(sum_product),flush=True)
assert sum_product==C.constant(1),'Exact polynomial sum is not 1'
out={'verified':True,'identity':'sum_i multiplier_i*input_generator_i=1',
     'arithmetic':'python-flint fmpq_mpoly, exact rational coefficients',
     'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'multipliers':records,'elapsed_seconds':time.time()-start}
path=Path('swarm/X30/runs/audit_certificate.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact rational Bezout identity; every generic-branch complex point excluded',flush=True)
print('elapsed_seconds',out['elapsed_seconds'],flush=True)
