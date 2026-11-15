"""Independent symbolic derivative audit of all-eta torsion-only extraction."""
import json,time
from pathlib import Path
import sympy as s
start=time.time();prefix='swarm/X30/runs/scope_torsion_all_eta'
out=json.loads(Path(prefix+'_system.json').read_text())
raw=json.loads(Path(out['source']).read_text())
loc={name:s.Symbol(name) for name in raw['variables']}
w,K2,T,x,y=[loc[v] for v in ['w','K2','T','x','y']]
newvars=[loc[v] for v in out['variables']]
assert len(raw['equations'])==len(out['equations'])
for old,new in zip(raw['equations'],out['equations']):
    c=s.sympify(old['equation'],locals=loc)
    ep=old['key'][3]
    if ep==0:expected=c
    elif ep==1:expected=s.diff(c,w).subs(w,0)
    else:
        zero={w:0,K2:0,T:0}
        expected=s.diff(c,w,2).subs(zero)/2+K2*s.diff(c,K2).subs(zero)+T*s.diff(c,T).subs(zero)
    actual=s.sympify(new['equation'].replace('^','**'),locals=loc)
    ex,ey=new['removed_xy_powers']
    actual*=new['integer_content']*x**ex*y**ey
    assert s.Poly(expected-actual,*newvars,domain=s.QQ).is_zero,(old['order'],old['key'])
print('all17 original torsion-only coefficients reconstructed by independent differentiation PASS',flush=True)
ms=Path(prefix+'_system.ms').read_text().splitlines()
assert ms[0]==','.join(out['variables']) and ms[1]=='0'
equations=[r['equation'] for r in out['equations']]+['sat*x*y-1']
assert '\n'.join(ms[2:])+'\n'==',\n'.join(equations)+'\n'
assert '(' not in ''.join(equations) and ')' not in ''.join(equations)
print('expanded solver input, only xyguard PASS',flush=True)
Path(prefix+'_audit.json').write_text(json.dumps({'passed':True,'method':'independent symbolic derivatives of original coefficient source',
    'seconds':time.time()-start},indent=2))
print('elapsed',time.time()-start,flush=True)
