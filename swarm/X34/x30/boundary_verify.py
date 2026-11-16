"""Independent, read-only exact multiplication of the four boundary certificates."""
import gzip,json,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
root=Path('swarm/X34/x30/runs')
for n in (3,4):
 for w in (0,1):
  stem=f'resume_modes_eta1_n{n}_w{w}'
  d=json.loads((root/(stem+'.json')).read_text());original=Path('swarm/X30/runs')/(stem+'.json');assert json.loads(original.read_text())==d
  assert d['guards']==['x'] and d['specialization']=={'y':1,'w':w}
  names=d['variables'];R=fmpq_mpoly_ctx.get(names,ordering='lex');eq=[fmpq_mpoly(s,R) for s in d['equations']]
  assert eq[-1]==fmpq_mpoly('sat*x-1',R)
  total=R.constant(0);terms=0
  if w==0:
   for i,f in enumerate(eq,1):
    blob=(root/(stem+f'_lift_{i}.txt.gz')).read_bytes();h=fmpq_mpoly(gzip.decompress(blob).decode().strip(),R);total+=f*h;terms+=len(h)
  else:
   cert=json.loads((Path('swarm/X34/runs')/f'x30_n{n}_w1.json').read_text())
   assert cert['input_sha256']==hashlib.sha256(json.dumps(d['equations'],separators=(',',':')).encode()).hexdigest()
   assert cert['selected_equations']==list(range(len(eq)))
   for rec in cert['multipliers']:
    text=''.join(gzip.decompress((Path('swarm/X34')/v).read_bytes()).decode() for v in rec['multiplier_chunks'])
    assert hashlib.sha256(text.encode()).hexdigest()==rec['sha256']
    h=fmpq_mpoly(text,R);f=eq[rec['input_index_zero_based']];scale=fmpq_mpoly(rec['scale'],R);total+=f*h*scale;terms+=len(h)
  assert total==1
  print('INDEPENDENT_BOUNDARY_Q_IDENTITY_PASS',n,w,'generators',len(eq),'multiplier_terms',terms,'source_sha256',hashlib.sha256(original.read_bytes()).hexdigest(),flush=True)
print('ALL_FOUR_BOUNDARY_CERTIFICATES_PASS',flush=True)
