from highprec import *
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X12/runs/fixedk_half_continue.json'
P=HP(source);c=P.evaluate(P.q0);ev,V=np.linalg.eigh(c['float_H']);v=V[:,0]
eps=float(sys.argv[2]) if len(sys.argv)>2 else 1e-6
tag=sys.argv[3] if len(sys.argv)>3 else 'check_highprec'
print('HP CHECK BASE','res',str(c['res']),'minH',ev[0],'span',c['fiber_span_defect'],'orth',c['fiber_full_orthogonality'],flush=True)
cp=P.evaluate(P.q0+eps*v,predict(c,eps*v));cm=P.evaluate(P.q0-eps*v,predict(c,-eps*v))
fd=(cp['float_g']-cm['float_g'])/(2*eps);expected=c['float_H']@v
rel=np.linalg.norm(fd-expected)/np.linalg.norm(expected)
gfd=float(((cp['phi']-cm['phi'])/arb(2*eps)).mid());analytic=float(c['float_g']@v)
print('HP CHECK','epsilon',eps,'H relative',rel,'scalar_gradient_error',abs(gfd-analytic),'directional curvatures',float(v@fd),float(v@expected),flush=True)
assert rel<1e-3 and c['fiber_span_defect']<1e-60 and c['fiber_full_orthogonality']<1e-60
Path('swarm/X12/runs',tag+'.json').write_text(json.dumps(dict(source=source,epsilon=eps,hessian_relative_error=float(rel),gradient_error=abs(gfd-analytic),
    analytic_directional=float(v@expected),fd_directional=float(v@fd),fiber_span_defect=c['fiber_span_defect'],fiber_full_orthogonality=c['fiber_full_orthogonality'],
    curvature_audit=curvature_audit(c['H'],c['g']),constraints=c['constraints']),indent=2))
print('PASS',flush=True)
