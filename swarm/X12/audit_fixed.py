"""Audit a fixed-K stationary point: weakest Hessian sign and released-K descent."""
from manifold import *
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X12/runs/fixedk_fresh0.json'
d=json.loads(Path(source).read_text());M=Constrained(source);G=Guards(M.E,thresholds=d['thresholds'])
th=G.thresholds.copy();th[3]*=1.001;M.extra=(Guards(M.E,thresholds=th),[4])
y,ok,err,_=M.correct(M.E.y0);assert ok;c=M.evaluate(y);ev,U=np.linalg.eigh(c['H']);v=c['T']@U[:,0]
print('FIXED',np.sqrt(2*c['phi']),'gradient',np.linalg.norm(c['g']),'Hmin',ev[0],'constraints',c['constraints'],flush=True)
checks=[]
for eps in [.01,.003,.001]:
    yp,op,ep,_=M.correct(y+eps*v);ym,om,em,_=M.correct(y-eps*v)
    cp=M.evaluate(yp);cm=M.evaluate(ym)
    fd=(cp['phi']-2*c['phi']+cm['phi'])/eps**2
    hd=U[:,0]@c['T'].T@(cp['T']@cp['g']-cm['T']@cm['g'])/(2*eps)
    row=dict(eps=eps,second_difference=float(fd),gradient_difference=float(hd),analytic=float(ev[0]),feasible=[op,om],constraint_errors=[ep,em])
    checks.append(row);print('CURVATURE',json.dumps(row),flush=True)
M.extra=None;c9=M.evaluate(y);current=G.metrics(y)[-1];th=G.thresholds.copy();th[3]=current;K=Guards(M.E,thresholds=th)
# At this base point lambda_max equals the spectral normalization in K.
dk=(current/2)*(K.jac(y)[4]@c9['T']);slope=(c9['g']@dk)/(dk@dk)
step=-(.0003*current)*dk/(dk@dk)
yn,ok,err,_=M.correct(y+c9['T']@step);cn=M.evaluate(yn)
release=dict(gradient9=float(np.linalg.norm(c9['g'])),objective_slope_per_K=float(slope),
    residual_start=float(np.sqrt(2*c9['phi'])),residual_end=float(np.sqrt(2*cn['phi'])),
    objective_change=float(cn['phi']-c9['phi']),K_start=float(current),K_end=float(G.metrics(yn)[-1]),
    guards_end=G.value(yn).tolist(),correction_ok=ok,constraints=err)
print('RELEASE',json.dumps(release),flush=True)
assert checks[-1]['gradient_difference']>0 and release['objective_change']<0 and min(release['guards_end'][1:])>0
Path('swarm/X12/runs/audit_fixed.json').write_text(json.dumps(dict(source=source,curvature=checks,release=release),indent=2));print('PASS',flush=True)
