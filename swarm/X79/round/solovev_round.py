"""Complete arbitrary-toroidal-strength round Solovev family, with polynomial rank specialization."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'solovev'))
from flint import fmpq, fmpq_poly as QP
import pencil
from reduce import eliminate

j=pencil.T
pencil.T=QP(4)
rows,cols=pencil.matrix(pencil.solovev(zc=fmpq(1,2),toroidal=j))
target=cols-23
r,guards=eliminate(rows,cols,target)
print('generic rank, target, guard count',r,target,len(guards),flush=True)
assert r==target
for coef in guards:
    f=QP([fmpq(v) for v in coef])
    r,_=eliminate(rows,cols,target,modulus=f)
    print('degree',f.degree(),'factor',f, 'rank',r,flush=True)
    if r!=target and f!=j:
        raise SystemExit(3)
print('All nonzero toroidal strengths pass.',flush=True)
