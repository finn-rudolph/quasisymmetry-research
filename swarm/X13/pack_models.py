"""Package large own-directory models losslessly; run only after solvers end."""
import gzip,json,hashlib
from pathlib import Path
from artifacts import read_json,equations
root=Path('swarm/X13/runs');manifest=[];used=set()
for meta in sorted(root.glob('full2*.json')):
    if not meta.exists():continue
    d=read_json(meta)
    if not isinstance(d,dict) or not ('equation_files' in d or 'long_equations' in d):continue
    before=hashlib.sha256('\n'.join(equations(d)).encode()).hexdigest()
    def pack(fn):
        p=Path(fn)
        if p.suffix=='.gz':used.add(str(p));return str(p)
        gz=Path(str(p)+'.gz');data=p.read_bytes();blob=gzip.compress(data,mtime=0)
        assert gzip.decompress(blob)==data and len(blob)<2000000
        gz.write_bytes(blob);used.add(str(gz));p.unlink();return str(gz)
    d['equation_files']=[pack(fn) for fn in d.get('equation_files',[])]
    d['long_equations']=[[pack(fn) for fn in parts] for parts in d.get('long_equations',[])]
    after=hashlib.sha256('\n'.join(equations(d)).encode()).hexdigest();assert before==after
    meta.write_text(json.dumps(d,indent=2));manifest.append(dict(model=str(meta),sha256_equations=after,equations=len(equations(d))))
# Only obsolete generated chunks from failed exports, never scripts/logs.
removed=[]
for pattern in ['full2*.equations_*.json','full2*.long_*.json','full2*.eq_*.json']:
    for p in root.glob(pattern):
        if str(p) not in used:removed.append(str(p));p.unlink()
Path(root/'packed_manifest.json').write_text(json.dumps(dict(models=manifest,removed_obsolete_chunks=removed),indent=2))
print('LOSSLESS PACK VERIFIED',len(manifest),'models;',len(removed),'obsolete chunks removed')
