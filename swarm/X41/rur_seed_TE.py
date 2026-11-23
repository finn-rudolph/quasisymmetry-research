# Last updated 2026-11-23 00:00 by X41 (Codex)
"""Exact37-adic unit evaluations of stage10 T and E at the identified RUR seed."""
import gzip,hashlib,json,subprocess
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;src=H/'runs/stage10_background_probe.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);vals={'A':13,'B':33,'r':19,'z':1};records={}
for label in ['T','E']:
 f=parse(d['polynomials'][label],c,names);total=Fraction(0);den=set()
 for m,co in f.to_dict().items():
  term=Fraction(str(co));den.add(term.denominator)
  for nm,e in zip(names,m):term*=vals[nm]**int(e)
  total+=term
 assert all(k%37 for k in den) and total.denominator%37
 value=total.numerator*pow(total.denominator,-1,37)%37;assert value
 records[label]={'rational_value':str(total),'mod37':value,'source_polynomial':str(f),'input_denominators':sorted(den)}
assert records['T']['mod37']==28 and records['E']['mod37']==13
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','source':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'names':names,'seed':vals,'values':records,'scope':'Exact evaluation and unit evidence at the already identified37-adic RUR seed. Global nonvanishing uses irreducibility, not slice inference.'}
(H/'runs/rur_seed_TE.json').write_text(json.dumps(out,indent=2)+'\n');print({k:v['mod37'] for k,v in records.items()},flush=True)
