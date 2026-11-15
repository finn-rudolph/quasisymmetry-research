"""Independent all235 vs explicit28 value/derivative/lift comparison."""
from highprec import *
import gc
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X12/runs/hp_initial.json'
P=HP(source,explicit=False);a=P.evaluate(P.q0);free=P.free.copy();del P;gc.collect()
P=HP(source,explicit=True);b=P.evaluate(P.q0);assert P.free==free
resdiff=float(abs(a['res']-b['res']).upper());gd=upper(a['g']-b['g']);hd=upper(a['H']-b['H'])
lift=P.projection.lift(P,b)
rec=dict(source=source,precision_digits=ctx.dps,residual=str(b['res']),residual_difference=resdiff,gradient_difference=gd,hessian_difference=hd,
         fiber_span_defect=b['fiber_span_defect'],fiber_constraint_defect=b['fiber_constraint_defect'],lift_defect=lift['lift_defect'],
         full_seconds=a['seconds'],explicit_seconds=b['seconds'],curvature_audit=curvature_audit(b['H'],b['g']))
print('COMPARISON',json.dumps(rec),flush=True)
assert resdiff<1e-45 and gd<1e-40 and hd<1e-35
Path('swarm/X12/runs/check_projection.json').write_text(json.dumps(rec,indent=2))
print('PASS',flush=True)
