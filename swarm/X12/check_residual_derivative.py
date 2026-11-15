from highprec import *
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X12/runs/hp_explicit.json'
P=HP(source,explicit=True);c=P.evaluate(P.q0);ev,V=np.linalg.eigh(c['float_GN']);v=V[:,0];eps=1e-7
cp=P.evaluate(P.q0+eps*v,predict(c,eps*v));cm=P.evaluate(P.q0-eps*v,predict(c,-eps*v))
fd=(cp['residual_vector']-cm['residual_vector'])/arb(2*eps)
expected=c['residual_derivative']*acol([arb(float(z)) for z in v])
rel=upper(fd-expected)/upper(expected);gd=upper(c['g']-c['residual_derivative'].transpose()*c['residual_vector'])
rec=dict(source=source,epsilon=eps,residual_derivative_relative_error=rel,gradient_identity_defect=gd,gn_eigenvalues=ev.tolist())
print(json.dumps(rec),flush=True);assert rel<1e-3 and gd<1e-50
Path('swarm/X12/runs/check_residual_derivative.json').write_text(json.dumps(rec,indent=2));print('PASS',flush=True)
