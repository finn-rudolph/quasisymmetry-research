"""Small exact high-profile coefficient pivots before any branch division."""
import json,itertools,time
from pathlib import Path
import sympy as s
d=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text());start=time.time()
blocks={2:s.symbols('c20 c2c'),3:s.symbols('c31 c33 J K'),4:s.symbols('c40 c42 c44 Q')}
out={}
for n,v in blocks.items():
    rr=[s.sympify(r['equation'],locals={v:s.Symbol(v) for v in d['variables']}) for r in d['equations'] if r['order']==n]
    A,b=s.linear_eq_to_matrix(rr,v)
    records=[]
    for ids in itertools.combinations(range(len(rr)),len(v)):
        det=s.factor(A[list(ids),:].det(method='domain-ge'))
        records.append({'rows':list(ids),'det':str(det)})
        print(n,ids,det,flush=True)
    out[n]={'variables':[str(u) for u in v],'matrix':[[str(c) for c in row] for row in A.tolist()],
        'minors':records}
Path('swarm/X30/runs/normalized_pivots.json').write_text(json.dumps(out,indent=2))
print('COMPLETE seconds',time.time()-start,flush=True)
