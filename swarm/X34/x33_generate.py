"""Regenerate the two X33 rational slices with small, non-RREF generators.

Uses the copied X33 exact constant-pivot model. Only the final span RREF is
skipped, an optional generating-set replacement, so the zero set is unchanged.
Run only through swarm/sw run X34.
"""
import argparse, json, time
from pathlib import Path
from x33_model import Model
from x33_certify import primitive_scale

ap=argparse.ArgumentParser()
ap.add_argument('a', type=int, choices=[0,42])
ap.add_argument('--no-span',action='store_true')
args=ap.parse_args()
tag=f'x33_a{args.a}_'+('nospan' if args.no_span else 'small')
fix={f'k3_{j}': (args.a if j==6 else 0) for j in range(1,10)}
start=time.time()
m=Model(stage=10,prime=0,fix=fix,span=not args.no_span,compact=True)
m.skip_jet_export=True
for lev in range(3,6):assert not any(m.residual(lev))
for lev in range(6,11):
    if lev==10:m.span=False
    m.step(lev,final=lev==10)
    m.export(f'{tag}_L{lev}')
eqs=[f*primitive_scale(f) for f in m.eqs if f]
eqs.sort(key=lambda f:(f.total_degree(),len(f),str(f)))
active=sorted(set(j for f in eqs for j,d in enumerate(f.degrees()) if d))
record=dict(prime=0,stage=10,variables=[m.names[j] for j in active],
            equations=list(map(str,eqs)),fixed=fix,ranktwo=str(m.W),
            source='swarm/X33/model.py copied as x33_model.py',
            final_span_RREF=False,earlier_span_RREF=not args.no_span,
            limits='Fixed third jet over X24 generic second jet; finite stage 10 only.')
path=Path('swarm/X34/runs')/(tag+'.json')
path.write_text(json.dumps(record,indent=2)+'\n')
print('EXPORTED',path,'equations',len(eqs),'variables',len(active),
      'maxbits',max(abs(int(c.numerator)).bit_length() for f in eqs for c in f.coeffs()),
      'terms',sum(len(f) for f in eqs),'seconds',time.time()-start,flush=True)
