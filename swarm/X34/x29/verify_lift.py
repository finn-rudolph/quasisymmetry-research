"""Independent exact multiplication check; no Singular, CRT, or rank claim."""
import argparse,gzip,hashlib,json,sys,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx,nmod_mpoly,nmod_mpoly_ctx
sys.path.insert(0,'swarm/X13')
from artifacts import read_json,equations
ap=argparse.ArgumentParser();ap.add_argument('manifest');args=ap.parse_args();start=time.time()
p=Path(args.manifest);d=json.loads(p.read_text());model=read_json(d['model']);assert not model.get('prime',0)
raw=equations(model);assert hashlib.sha256(json.dumps(raw).encode()).hexdigest()==d['input_equations_sha256']
bs=b''.join(Path(x).read_bytes() for x in d['source_parts']);assert hashlib.sha256(bs).hexdigest()==d['source_sha256']
names=d['names'];assert sorted(names)==sorted(model['variables']) and len(names)==len(set(names))
perm=d['permutation'];assert sorted(perm)==list(range(len(raw)))
Q=fmpq_mpoly_ctx.get(names,ordering='degrevlex');fs=[fmpq_mpoly(s,Q) for s in raw];prime=d['prime']
if prime:
 C=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex');cls=nmod_mpoly
 fs=[C.from_dict({m:int(c.numerator)*pow(int(c.denominator),-1,prime)%prime for m,c in f.to_dict().items()}) for f in fs]
else:C=Q;cls=fmpq_mpoly
acc=C.constant(0);terms=0;stem=d['stem'];saved=[]
for pos,i in enumerate(perm,1):
 count=int(Path(f'{stem}_m{pos}_nparts.txt').read_text());chunks=[]
 for k in range(count):
  path=Path(f'{stem}_m{pos}_part{k}.txt');gz=Path(str(path)+'.gz')
  if path.exists():
   b=path.read_bytes();gz.write_bytes(gzip.compress(b,mtime=0));path.unlink()
  b=gzip.decompress(gz.read_bytes());assert len(b)<=1300001
  chunks.append(b.decode().removesuffix('\n'))
 saved.append([f'{stem}_m{pos}_part{k}.txt.gz' for k in range(count)])
 h=cls(''.join(chunks),C);acc+=h*fs[i];terms+=len(h)
assert acc.is_one(),f'Identity failed: residual has {len(acc-1)} terms'
result=dict(manifest=str(p),exact_identity='sum_i h_i*f_i=1',field='Q' if not prime else f'F_{prime}',
 source_equation_count=len(raw),multiplier_terms=terms,certificate_verified=True,seconds=time.time()-start,multiplier_chunks=saved)
Path(str(p).replace('.manifest.json','.verified.json')).write_text(json.dumps(result,indent=2))
print('EXACT_IDENTITY_VERIFIED',result['field'],len(raw),terms,'seconds',result['seconds'])
