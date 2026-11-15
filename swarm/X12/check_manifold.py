from manifold import *
M=Constrained(sys.argv[1] if len(sys.argv)>1 else 'swarm/X3/runs/certcenter_decimal.json');G=Guards(M.E)
if len(sys.argv)>2 and sys.argv[2]=='fixk':
    th=np.array(json.loads(Path(sys.argv[1]).read_text())['thresholds']);th[3]*=1.001
    M.extra=(Guards(M.E,thresholds=th),[4])
y,ok,err,_=M.correct(M.E.y0);assert ok
c=M.evaluate(y);rng=np.random.default_rng(16);d=rng.normal(size=c['dim']);d/=np.linalg.norm(d);v=c['T']@d
print('BASE',{k:c[k] for k in ['phi','constraints','dim','rank9','rankfiber','ranklow','gap9','gapfiber','gaplow','multiplier_defect']},flush=True)
for eps in [1e-3,1e-4,1e-5]:
    yp,op,ep,_=M.correct(y+eps*v,tol=M.ctol);ym,om,em,_=M.correct(y-eps*v,tol=M.ctol)
    cp=M.evaluate(yp);cm=M.evaluate(ym)
    hd=c['T'].T@(cp['T']@cp['g']-cm['T']@cm['g'])/(2*eps)
    rel=np.linalg.norm(hd-c['H']@d)/np.linalg.norm(c['H']@d)
    gf=(cp['phi']-cm['phi'])/(2*eps)
    print('FD',eps,'Hrel',rel,'gerr',abs(gf-c['g']@d),'corrections',op,om,ep,em,flush=True)
    if eps==1e-4:assert rel<1e-3
print('PASS',flush=True)
