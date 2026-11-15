import json
from pathlib import Path
import sympy as sp
t=sp.symbols('t');d=json.loads(Path('swarm/X25/runs/nonzero_elimination_D4.json').read_text());h=sp.Poly(sp.cancel(sp.sympify(d['gcd'])/t**4),t,domain=sp.QQ).primitive()[1].clear_denoms()[1];h=sp.Poly(h,t,domain=sp.ZZ)
print('Hdegree',h.degree(),'content',h.content(),flush=True)
rec=[]
for p in list(sp.primerange(2,200)):
 roots=[a for a in range(p) if int(h.eval(a))%p==0]
 square_roots=[n for n in range(p) if int(h.eval(-n*n))%p==0]
 if not roots or not square_roots:
  print('prime',p,'roots',roots,'negative_square_roots',square_roots,flush=True)
  rec.append({'prime':p,'roots':roots,'negative_square_roots':square_roots,'residues_negative_squares':[int(h.eval(-n*n))%p for n in range(p)]})
  break
Path('swarm/X25/runs/nonzero_spectral_roots.json').write_text(json.dumps({'H':str(h.as_expr()),'certificates':rec},indent=2))
