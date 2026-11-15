"""Univariate elimination from certified D4 axis-value minors."""
import json,time
from pathlib import Path
import sympy as sp
s=time.time();c,la,t=sp.symbols('c la t');p=Path('swarm/X25/runs/nonzero_normal_D4.json');data=json.loads(p.read_text());polys=[]
for mm in data['minors']:
 f=sp.Poly(sp.cancel(sp.sympify(mm['polynomial'])/(la**2*(la**2+1)**2)),c,la,domain=sp.QQ)
 out=0
 for (i,j),a in f.terms():
  assert j%2==0;out+=a*c**i*t**(j//2)
 pp=sp.Poly(out,c,t,domain=sp.QQ).primitive()[1];polys.append(pp.as_expr())
 print('minor degrees',pp.degree(c),pp.degree(t),flush=True)
results=[];g=None
for i,j in [(0,1),(0,2),(1,2)]:
 res=sp.Poly(sp.resultant(polys[i],polys[j],c),t,domain=sp.QQ).primitive()[1]
 print('resultant',i,j,'deg',res.degree(),'factor',sp.factor(res.as_expr()),'seconds',time.time()-s,flush=True)
 results.append({'pair':[i,j],'polynomial':str(res.as_expr()),'factor':str(sp.factor(res.as_expr()))});g=res if g is None else sp.gcd(g,res)
print('GCD',sp.factor(g.as_expr()),'rational roots',sp.polys.polytools.ground_roots(g.as_expr(),t),'time',time.time()-s,flush=True)
# Verify predicted leading spectral coefficient of the older singleton certificate.
direct=json.loads(Path('swarm/X25/runs/nonzero_modes_D4_p-1.json').read_text());v=sp.sympify(direct['certificates'][0]['value_coefficients']['(0, 0, 0)']);v=sp.cancel(v/(la**2+1));poly=sp.Poly(v,la);leading=sp.factor(poly.coeff_monomial(la**12));next4=sp.factor(poly.coeff_monomial(la**10).subs(c,4));print('direct leading',leading,'next_at4',next4,flush=True)
Path('swarm/X25/runs/nonzero_elimination_D4.json').write_text(json.dumps({'minors':[str(v) for v in polys],'resultants':results,'gcd':str(g.as_expr()),'rational_roots':{str(k):v for k,v in sp.polys.polytools.ground_roots(g.as_expr(),t).items()},'direct_leading':str(leading),'direct_next_at4':str(next4),'elapsed':time.time()-s},indent=2))
