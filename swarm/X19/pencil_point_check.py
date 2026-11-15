import json
from pathlib import Path
from flint import fmpq,fmpq_mat
x=json.loads(Path('swarm/X19/runs/pencil_L11.json').read_text());B=[fmpq_mat([[fmpq(x) for x in row] for row in block]) for block in x['blocks']]
w=[fmpq(23,120),fmpq(1),fmpq(0)]
M=sum((B[i]*w[i] for i in range(3)),fmpq_mat(B[0].nrows(),B[0].ncols()))
print(json.dumps({'direction':list(map(str,w)),'mixed_rank':M.rref()[1]}),flush=True)
