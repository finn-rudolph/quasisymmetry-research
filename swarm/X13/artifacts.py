"""Read plain or losslessly compressed JSON model artifacts."""
import gzip,json
from pathlib import Path
def read_json(path):
    p=Path(path);data=p.read_bytes()
    if p.suffix=='.gz':data=gzip.decompress(data)
    return json.loads(data)
def equations(d):
    out=d.get('equations',[]).copy()
    for fn in d.get('equation_files',[]):out+=read_json(fn)
    for parts in d.get('long_equations',[]):out.append(''.join(read_json(fn) for fn in parts))
    return out
