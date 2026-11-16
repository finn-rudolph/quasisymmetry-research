"""Read-only support size estimate before allocating a dense Bezout matrix."""
import argparse,gzip,json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_mpoly_ctx,nmod_mpoly
ap=argparse.ArgumentParser();ap.add_argument('manifest');ap.add_argument('--prime',type=int,default=32003)
a=ap.parse_args();d=json.loads(Path(a.manifest).read_text());src=json.loads(Path(d['model']).read_text())
mod=json.loads(Path(a.manifest).with_suffix('').with_name(Path(a.manifest).stem+f'_p{a.prime}.json').read_text())
Q=fmpq_mpoly_ctx.get(d['names']);P=nmod_mpoly_ctx.get(d['names'],a.prime)
fs=[fmpq_mpoly(f,Q) for f in src['equations']]
assert len(fs)==len(mod['multipliers'])
rows={(0,)*len(d['names'])};cols=0
for f,chunks in zip(fs,mod['multipliers']):
    h=nmod_mpoly(''.join(gzip.decompress(Path(p).read_bytes()).decode() for p in chunks),P)
    supp=h.monoms();cols+=len(supp)
    for m in supp:
        for n in f.monoms():rows.add(tuple(x+y for x,y in zip(m,n)))
print(json.dumps(dict(rows=len(rows),columns=cols,dense_gb=8*len(rows)*cols/1024**3,
                      caveat='RREF/transpose/certification may need several dense copies.')))
