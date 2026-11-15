from manifold import *
source=sys.argv[1];M=Constrained(source);E=M.E;y=E.y0
c=M.evaluate(y);print('UNFIXED',c['dim'],c['gaplow'],c['low_singular_tail'],flush=True)
d=json.loads(Path(source).read_text());th=np.array(d['thresholds']);th[3]*=1.001;M.extra=(Guards(E,thresholds=th),[4])
c=M.evaluate(y);print('FIXED',c['dim'],c['gaplow'],c['low_singular_tail'],flush=True)
S=E.S;X=np.array(d['coefficients']);z=X/E.Q.cs;J=E.Q.jacobian(z)[np.ix_(S.rowlev<10,S.collev<10)];s=np.linalg.svd(J,compute_uv=False)
print('FULL STAGE9 expected rank561: relative singulars555..567',s[554:568]/s[0],flush=True)
