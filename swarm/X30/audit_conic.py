"""Independent exact audit of the eta=-1 conic degree reduction."""
import sympy as s,json,time,hashlib
from pathlib import Path
start=time.time()
source=Path('swarm/X28/runs/circular_parametric_linear_reduced.sing')
oldtext=source.read_text().split('ideal I=',1)[1].split(';',1)[0]
old=[s.sympify(t.replace('^','**')) for t in oldtext.split(',')]
path=Path('swarm/X30/runs/cert_conic.json')
data=json.loads(path.read_text())
assert len(old)==7 and len(data['equations'])==8
g=[s.sympify(t.replace('^','**')) for t in data['equations']]
sat,s0,h,P,x,w,y,q=s.symbols('sat s0 h P x w y q')
assert s.expand(old[-1]-(sat*x*w*(w-1)-1))==0
assert s.expand(g[-2]-(y*y-x*q))==0
assert s.expand(g[-1]-(s0*y*(y-x)-1))==0
for i,(f,gi,k) in enumerate(zip(old[:-1],g[:-2],data['x_shifts'])):
    # Actual expression substitution, unlike producer's exponent dictionary.
    assert s.expand(gi.subs({y:x*w,q:x*w*w},simultaneous=True)-x**k*f)==0,i
assert s.cancel(g[-1].subs({s0:sat/x,y:x*w,q:x*w*w},simultaneous=True)-old[-1])==0
assert s.cancel(old[-1].subs({sat:s0*x,w:y/x},simultaneous=True)-g[-1])==0
print('PASS all six exact polynomial substitution identities and both saturation maps',flush=True)
result={'verified':True,'rows':6,'method':'independent SymPy substitution and exact expansion',
        'x_shifts':data['x_shifts'],'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'conic_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'seconds':time.time()-start}
Path('swarm/X30/runs/audit_conic.json').write_text(json.dumps(result,indent=2)+'\n')
print('COMPLETE seconds',result['seconds'],flush=True)
