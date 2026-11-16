"""Read msolve rational isolating boxes; report physical fourth-order candidates."""
import sympy as s,json
from pathlib import Path
OUT=Path('swarm/X31/runs')
data=s.sympify((OUT/'pressure_double_p0_solution.txt').read_text().strip().rstrip(':').replace('^','**'))
assert data[0]==0
rows=data[1][1]
out=[]
for i,row in enumerate(rows):
    assert len(row)==4
    mid=[(lo+hi)/2 for lo,hi in row]
    z,A,r,x=mid
    ok=row[1][0]>1 and row[3][0]>0
    print(i,'z,A,r,x',*[str(s.N(v,18)) for v in mid],'physical',ok,flush=True)
    if ok:
        record={'row':i,'center':{k:str(s.N(v,55)) for k,v in zip(['z','A','r','x'],mid)},
                'boxes':[[str(lo),str(hi)] for lo,hi in row]}
        out.append(record)
(OUT/'pressure_double_physical_candidates.json').write_text(json.dumps(out,indent=2))
