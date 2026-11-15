"""Bound the optimal new-coefficient residual at the validated stage9 zero.
This minimum fixes the entire lower jet; it is NOT a minimum over Z9.
"""
from newton import *
from rational import assemble
from projection import Explicit,col
from flint import arb,ctx
ctx.dps=120
certfile='swarm/X12/runs/optimized_certificate.json';cert=json.loads(Path(certfile).read_text());data=json.loads(Path(cert['center_file']).read_text())
assert arb(cert['q'])<arb('.5') and arb(cert['selfmap'])<arb('1e-40')
strings=data['coefficients']+data['fixed_stage10_extension'];Q=SparseStage(10);S=Q.S
X=np.array(strings,float);J=Q.jacobian(X/Q.cs)/Q.rs[:,None]/Q.cs[None,:];P=Explicit(S,Q,J)
xx=[arb(s,'1e-40') if i<594 else arb(s) for i,s in enumerate(strings)]
_,terms,linear=assemble(10);fr=P.rows;rm={r:i for i,r in enumerate(fr)};F=[arb(0) for _ in fr]
for (r,c,u),v in terms.items():
    if r in rm:F[rm[r]]+=(arb(v.numerator)/v.denominator)*xx[c]*xx[u]
for r,c,v in linear:
    if r in rm:F[rm[r]]+=v*xx[c]
v=P.R*col(F);minimum=(v.transpose()*v)[0,0].sqrt()
fixed=sum((F[j]*arb(float(Q.rs[r])))**2 for j,r in enumerate(fr)).sqrt()
assert minimum>arb('3.8289e-9') and minimum<arb('3.8290e-9')
rec=dict(source_certificate=certfile,center=cert['center_file'],precision_digits=ctx.dps,
         scope='minimum over arbitrary186 new stage10 coefficients at the fixed validated normalized stage9 zero',
         optimal_weighted_residual_interval=str(minimum),lower_endpoint=str(minimum.lower()),upper_endpoint=str(minimum.upper()),
         fixed_extension_weighted_interval=str(fixed),proof='compatibility.md and optimized_certificate.md')
Path('swarm/X12/runs/optimized_extension_minimum.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec),flush=True);print('FIXED-LOWER-JET MINIMUM BOUND PASSED',flush=True)
