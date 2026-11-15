"""Describe modular projection factors without claiming a Q lifting."""
import argparse,json,time
from pathlib import Path
from flint import fmpz_mod_mpoly_ctx,fmpz_mod_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--extras',default='');a=ap.parse_args()
start=time.time();base=Path('swarm/X30/runs');d=json.loads((base/'cert_z0_modx_resultants_p32003_summary.json').read_text())
C=fmpz_mod_mpoly_ctx.get(('p','y','x'),32003,ordering='lex');p,y,x=C.gens();g=fmpz_mod_mpoly(d['gcd'],C)
for pair in filter(None,a.extras.split(',')):
 r=json.loads((base/('cert_z0_modx_resultant_012_'+pair+'_p32003.json')).read_text())
 g=g.gcd(fmpz_mod_mpoly(r['normalized_resultant'],C))
removed=[]
for unit in [y,y-1]:
 count=0
 while g:
  q,r=divmod(g,unit)
  if r:break
  g=q;count+=1
 removed.append(count)
out={'guard_valuations':removed,'remaining_degree':int(g.degrees()[1]),'remaining':str(g),'factors':str(g.factor()),
 'seconds':time.time()-start,'evidence':'exact modulo32003 only; no Q degree/valuation lifting established'}
(base/('cert_z0_projected_gcd'+('_with_'+a.extras.replace(',','_') if a.extras else '')+'.json')).write_text(json.dumps(out,indent=2));print(out,flush=True)
