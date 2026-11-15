"""Exact common resultant factors; reports remaining divisors explicitly."""
import json,time
from pathlib import Path
import sympy as s
start=time.time();y=s.Symbol('y');g=None;paths=sorted(Path('swarm/X30/runs').glob('scope_torsion_resultant_x_0_*.json'));out=[]
for path in paths:
    d=json.loads(path.read_text());f=s.Poly(s.sympify(d['resultant']),y,domain=s.QQ)
    g=f if g is None else s.gcd(g,f)
    fac=s.factor(g.as_expr());print(path.name,'GCD',fac,flush=True)
    out.append({'path':str(path),'gcd':str(fac)})
Path('swarm/X30/runs/scope_torsion_resultant_gcd.json').write_text(json.dumps({'steps':out,'final_gcd':str(s.factor(g.as_expr())),'seconds':time.time()-start},indent=2))
print('elapsed',time.time()-start)
