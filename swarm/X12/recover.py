"""Archive last complete checkpoint after the initial NumPy-int JSON bug.
The solver endpoint was not archived; these are explicitly checkpoints.
"""
from newton import *
for tag in ['cert10','dense_cert10']:
    path=f'swarm/X12/runs/{tag}.checkpoint.json';data=json.loads(Path(path).read_text());E=Model(path);G=Guards(E,thresholds=data['thresholds'])
    y=E.retract(E.y0);out=record(E,G,y,dict(tag=tag,source=path,status='last saved checkpoint; final JSON serialization failed (fixed)',history=data['history']))
    Path(f'swarm/X12/runs/{tag}.json').write_text(json.dumps(out,indent=2));print(tag,'r',out['weighted_residual'],'metrics',out['metrics'],flush=True)
