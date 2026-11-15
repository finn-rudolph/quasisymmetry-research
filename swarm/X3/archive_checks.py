"""Keep numerical source/endpoint coefficients in tracked JSON and audit saved endpoints."""
import sys,json
from pathlib import Path
import numpy as np
from reduced import SparseStage,LowMetrics
for tag in ['d27','b3','s0']:
    source=f'swarm/M16/runs/{tag}_L9.npy'
    with open(f'swarm/X3/runs/source_{tag}.json','w') as out:
        json.dump(dict(stage=9,source=source,coefficients=np.load(source).tolist()),out,indent=2)
for tag,L in [('cal9',9),('guard27',10)]:
    path=Path(f'swarm/X3/runs/{tag}.json')
    data=json.loads(path.read_text());data['coefficients']=np.load(f'swarm/X3/runs/{tag}_L{L}.npy').tolist()
    path.write_text(json.dumps(data,indent=2)+'\n')
Q=SparseStage(10);M=LowMetrics(Q)
for tag in ['guard27','free27','freeb3','frees0']:
    with open(f'swarm/X3/runs/{tag}.json') as f:data=json.load(f)
    X=np.array(data['coefficients']); F=Q.S.residual(X)
    print(tag,'saved-vs-raw max',np.max(np.abs(F)), 'saved weighted',data['weighted_residual'],
          'metrics',M.values(X/Q.cs),flush=True)
