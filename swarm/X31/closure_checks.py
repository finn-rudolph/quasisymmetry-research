"""Short exact-ball checks at the certified closure boxes."""
import json
from flint import arb,ctx
ctx.dps=80
rows=[]
for ex in json.load(open('swarm/X31/runs/closure_mp.json')):
    a=arb(ex['a'], '1e-35');b=arb(ex['b'], '1e-35');rho=arb(ex['rho'])
    A=(a/b+b/a)/2;n=1/(a*b).sqrt();i=rho*n
    F=(A*A-1)*(12*A*i**4*n+4*A*i*i*n**3-8*i**3*n*n+8*i*i*n-2*n**3)-3*A*n+8*i
    assert A>1 and n>0 and not F.contains(0)
    print('rho',rho,'F4',F,flush=True)
    rows.append(dict(rho=ex['rho'],A=str(A),nu=str(n),F4=str(F)))
json.dump(rows,open('swarm/X31/runs/closure_checks.json','w'),indent=2)
print('ALL_THREE_FOURTH_ORDER_OBSTRUCTED_CERTIFIED')
