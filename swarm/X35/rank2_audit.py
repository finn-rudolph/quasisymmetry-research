"""Verify a saved rank2 guard-power certificate independently and exactly.
Imports no producer. A modular identity never sets Q_unit_ideal_certified.
"""
import argparse,gzip,hashlib,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpz_mod_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('prefix');a=ap.parse_args();base=Path(a.prefix);assert base.is_relative_to(Path('swarm/X35'));start=time.time();meta=json.load(gzip.open(base.with_suffix('.sources.json.gz'),'rt'));prime=meta['prime'];source=Path(meta['source']);assert hashlib.sha256(source.read_bytes()).hexdigest()==meta['source_sha256'];lines=source.read_text().splitlines();assert lines[0]=='sat,H,P,W,X,Y' and lines[1]=='0';texts=[q.strip() for q in '\n'.join(lines[2:]).split(',')];O=fmpq_mpoly_ctx.get(('sat','H','P','W','X','Y'),ordering='lex');old=[fmpq_mpoly(t,O) for t in texts];Q=fmpq_mpoly_ctx.get(('P','W','X','Y'),ordering='lex');P,W,X,Y=Q.gens();rows=[]
for f in old[1:6]:
 assert f.degrees()[0]==0 and f.degrees()[1]<=1
 row=[]
 for j in [1,0]:row.append(Q.from_dict({m[2:]:c for m,c in f.to_dict().items() if m[1]==j}))
 rows.append(row)
assert old[0].degrees()[0]==old[0].degrees()[1]==0
F=Q.from_dict({m[2:]:c for m,c in old[0].to_dict().items()});rows.extend([[F,Q.constant(0)],[Q.constant(0),F]])
assert rows==[[fmpq_mpoly(t,Q) for t in row] for row in meta['generators']]
g=X*Y*(2*Y-1-W)*(2*Y-2-W)*(Y-1-W)*((Y-1)*(3*Y-2*W)-X*Y);assert g==fmpq_mpoly(meta['guard'],Q)
assert old[-1]==O.gens()[0]*fmpq_mpoly(str(g),O)-1
k=int(Path(str(base)+'.power.txt').read_text().strip());assert 0<=k<=meta['max_power']
if prime:
 C=fmpz_mod_mpoly_ctx.get(('P','W','X','Y'),prime,ordering='lex')
 def cv(f):return C.from_dict({m:int(c.p)*pow(int(c.q),-1,prime)%prime for m,c in f.to_dict().items()})
else:C=Q;cv=lambda f:f
multipliers=[cv(fmpq_mpoly(Path(str(base)+'.coef'+str(i)+'.txt').read_text().strip(),Q)) for i in range(7)];lhs=[C.constant(0),C.constant(0)]
for z,row in zip(multipliers,rows):
 for j in range(2):lhs[j]+=z*cv(row[j])
assert lhs[0]==0 and lhs[1]==cv(g)**k
rec={'verified_identity':True,'prime':prime,'Q_unit_ideal_certified':prime==0,'power':k,'source_sha256':meta['source_sha256'],'multiplier_terms':[len(f) for f in multipliers],'seconds':time.time()-start};base.with_suffix('.audit.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec,indent=2),flush=True)
