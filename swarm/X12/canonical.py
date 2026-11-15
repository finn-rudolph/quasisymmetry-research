"""Rotate a raw jet so B0=e_z and u_perp is along +x; no physical restriction."""
from newton import *

def rotate(Q,X):
    S=Q.S;R=S.R;X=normalize(S,X);chi,u=S.fields(X)
    b=np.array([R.d(chi,i)[0] for i in range(3)]);b/=np.linalg.norm(b);u0=np.array([v[0] for v in u]);a=u0-b*(b@u0);a/=np.linalg.norm(a)
    Rot=np.column_stack([a,np.cross(b,a),b]);one=R.zero();one[0]=1;lin=[]
    for i in range(3):
        v=R.zero()
        for j in range(3):v[R.idx[tuple(int(k==j) for k in range(3))]]=Rot[i,j]
        lin.append(v)
    powers=[[one.copy()] for _ in range(3)]
    for i in range(3):
        for k in range(1,R.N+1):powers[i].append(R.mul(powers[i][-1],lin[i]))
    matrix=np.column_stack([R.mul(R.mul(powers[0][a],powers[1][b]),powers[2][c]) for a,b,c in R.mons])
    chin=matrix@chi;un=Rot.T@np.array([matrix@v for v in u]);Y=S.pack(chin,un)
    # Repair first-level normalization to exact float constants, removing tiny rotational drift.
    for j,c in enumerate(S.cols):
        if c[0]=='chi' and c[1]==1:
            m=R.harmonic_basis()[2][c[2]];Y[j]=float(m==(0,0,1))
        if c[0]=='u' and c[1]==1 and c[2] in [1,2]:Y[j]=float(c[2]==2)
    return Y,Rot
if __name__=='__main__':
    for src,tag in [('swarm/X3/runs/certcenter_decimal.json','canonical_cert9'),('swarm/X3/runs/source_b3.json','canonical_b3'),
                    ('swarm/X3/runs/source_s0.json','canonical_s0'),('swarm/X12/runs/fresh9_0.json','canonical_fresh0')]:
        d=json.loads(Path(src).read_text());Q=SparseStage(d['stage']);X=np.array(d['coefficients'],float);Y,O=rotate(Q,X)
        metrics=LowMetrics(Q).values(Y/Q.cs).tolist();r=float(np.linalg.norm(Q.residual(Y/Q.cs)))
        Path(f'swarm/X12/runs/{tag}.json').write_text(json.dumps(dict(source=src,stage=d['stage'],rotation=O.tolist(),coefficients=Y.tolist(),weighted_residual=r,metrics=metrics),indent=2))
        print(tag,'residual',r,'metrics',metrics,flush=True)
