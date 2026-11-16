"""Independent exact audit of saved singular-crossing elimination outputs.
Regenerate using vacuum_zero_eliminate.py 8 cross/flat first.
"""
import json,sympy as s
from pathlib import Path
ROOT=Path('swarm/X31/runs');t=s.Symbol('T2');c=s.Symbol('c12')
for branch in ('cross','flat'):
 data=json.loads((ROOT/f'vacuum_zero_{branch}_elimination.json').read_text())
 raw={k:s.sympify(v) for k,v in json.loads((ROOT/f'vacuum_zero_{branch}_equations.json').read_text()).items()}
 sol={s.Symbol(k):s.sympify(v) for k,v in data['solutions'].items()};conds=[s.Poly(s.sympify(f),t) for f in data['conditions']]
 # Every used affine equation must vanish after simultaneous closed-form substitution.
 for nm,orders in [('Q2',range(0,9,2)),('C3',range(0,7,2)),('Q3',(0,2))]:
  for j in orders:assert s.cancel(raw[f'{nm}_{j}'].subs(sol,simultaneous=True))==0,(branch,nm,j)
 for j,f in zip((4,6),conds):
  rem=s.cancel(raw[f'Q3_{j}'].subs(sol,simultaneous=True));num,den=s.fraction(rem)
  assert s.rem(s.Poly(num,t),f)==0
  assert not s.rem(f,s.Poly(num,t))
 if branch=='cross':
  assert s.gcd(*conds)==1
  pivot=[s.sympify(v) for key,var,a,v in data['pivots'] if var=='c12'][0]
  bad=s.cancel(pivot.subs(t,-s.Rational(41,80)))
  assert bad!=0 and not bad.free_symbols
  print('cross exceptional pivot value:',bad)
  ff,gg=conds
 else:
  assert s.gcd(*conds).monic().as_expr()==t*t
  ff,gg=[s.Poly(f.as_expr()/t**2,t) for f in conds]
  # The un-divided branch t=0 has the helix profiles, c12 remains free.
  zero={s.Symbol('T2'):0,s.Symbol('j2'):-s.Rational(1,4),s.Symbol('c30'):s.Rational(1,2)-c/3}
  zero.update({s.Symbol(f'P{i}'):0 for i in (3,5,7,9)})
  zero.update({s.Symbol(f'T{i}'):0 for i in (4,6,8)})
  for nm,orders in [('Q2',range(0,9,2)),('C3',range(0,7,2)),('Q3',range(0,7,2))]:
   for j in orders:assert s.cancel(raw[f'{nm}_{j}'].subs(zero,simultaneous=True))==0
 aa,bb,ggcd=s.gcdex(ff,gg);assert ggcd==1 and aa*ff+bb*gg==1
 cert={'first':str(ff.as_expr()),'second':str(gg.as_expr()),'bezout_first':str(aa.as_expr()),'bezout_second':str(bb.as_expr())}
 (ROOT/f'vacuum_zero_{branch}_bezout.json').write_text(json.dumps(cert,indent=2)+'\n')
 print(branch,'EXACT_Q_PASS; degrees',ff.degree(),gg.degree(),'Bezout verified')
print('VACUUM_SINGULAR_SLICE_CERTIFICATE_PASS')
