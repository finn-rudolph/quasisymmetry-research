import json
from flint import fmpq_mpoly_ctx,fmpq_mpoly
from pathlib import Path
for p in ['swarm/X34/runs/x33_a0_nospan.json','swarm/X34/runs/x33_slice0_Q.json']:
 d=json.loads(Path(p).read_text());C=fmpq_mpoly_ctx.get(d['variables']);fs=[fmpq_mpoly(s,C) for s in d['equations']]
 print(p,'variables',d['variables'],'eqs',len(fs))
 print('row_stats',[(i,len(f),int(f.total_degree())) for i,f in enumerate(fs)])
 print('max_degrees',[max(f.degrees()[i] for f in fs) for i in range(len(d['variables']))])
 print('maxbits',max(max(abs(int(c.numerator)).bit_length(),int(c.denominator).bit_length()) for f in fs for c in f.coeffs()))
