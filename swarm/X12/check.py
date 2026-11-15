from newton import *
t=time.time();E=Model(sys.argv[1] if len(sys.argv)>1 else 'swarm/X3/runs/certcenter_decimal.json');G=Guards(E)
y=E.y0;c=E.evaluate(y);rng=np.random.default_rng(12);d=rng.normal(size=len(y));d/=np.linalg.norm(d)
print('initial',G.initial,'rank',c['rank'],'gap',c['gap'],'null_cross',c['null_cross'],'orth',c['orth'],flush=True)
print('raw agreement',np.max(np.abs(c['r']-E.Q.rs*E.S.residual(c['z']*E.Q.cs))),flush=True)
for eps in [1e-3,1e-4,1e-5,1e-6]:
    cp=E.evaluate(y+eps*d);cm=E.evaluate(y-eps*d)
    hd=(cp['g']-cm['g'])/(2*eps);gd=(cp['phi']-cm['phi'])/(2*eps)
    print('Hessian FD',eps,np.linalg.norm(hd-c['H']@d)/np.linalg.norm(c['H']@d),'gradient',abs(gd-c['g']@d),flush=True)
v=rng.normal(size=5);J=G.jac(y);H=G.hess(y,v)
for eps in [1e-4,1e-5,1e-6]:
    fd=(G.jac(y+eps*d).T@v-G.jac(y-eps*d).T@v)/(2*eps)
    print('guard H FD',eps,np.linalg.norm(fd-H@d)/np.linalg.norm(H@d),flush=True)
# Compare cheap K3 assembly to X7's independent physical audit.
sys.path.insert(0,'swarm/X7');from audit_vacuum import metrics
m=metrics(E.Q,c['z']*E.Q.cs)
print('X7 K3',m['physical'][3]['ratio'],'ours',G.metrics(y)[-1],flush=True)
assert np.linalg.norm(hd-c['H']@d)/np.linalg.norm(c['H']@d)<1e-5
assert abs(m['physical'][3]['ratio']-G.metrics(y)[-1])<1e-10
print('PASS seconds',time.time()-t,flush=True)
