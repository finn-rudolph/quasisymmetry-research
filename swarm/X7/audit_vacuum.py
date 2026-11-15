"""Independent magnetic Killing audit of X3 JSON checkpoints, read-only imports."""
import sys,json,math,time
from pathlib import Path
sys.path.insert(0,'swarm/X3')
from reduced import SparseStage,LowMetrics,normalize,np

def metrics(Q,X):
    S=Q.S;R=S.R;X=normalize(S,X);chi,u=S.fields(X)
    # normalize fixes |B0|=||grad B0||=1: natural magnetic length is one.
    B=[R.d(chi,i) for i in range(3)]
    db=[[R.d(B[k],j) for j in range(3)] for k in range(3)]
    coords=[]
    for j in range(3):
        v=R.zero();m=[0,0,0];m[j]=1;v[R.idx[tuple(m)]]=1;coords.append(v)
    def cross(x,y):return [R.mul(x[1],y[2])-R.mul(x[2],y[1]),R.mul(x[2],y[0])-R.mul(x[0],y[2]),R.mul(x[0],y[1])-R.mul(x[1],y[0])]
    columns=[np.array([db[k][j] for k in range(3)]) for j in range(3)]
    for j in range(3):
        w=[R.zero() for _ in range(3)];w[j][0]=1
        K=cross(w,coords);wB=cross(w,B)
        columns.append(np.array([sum(R.mul(K[i],db[k][i]) for i in range(3))-wB[k] for k in range(3)]))
    ratios={}
    for d in [1,2,3,4]:
        idx=np.flatnonzero(R.deg<=d)
        weights=np.array([math.sqrt(math.prod(math.factorial(v) for v in R.mons[i])/math.factorial(sum(R.mons[i]))) for i in idx])
        M=np.column_stack([(col[:,idx]*weights).ravel() for col in columns])
        sv=np.linalg.svd(M,compute_uv=False)
        ratios[d]=dict(sv=sv.tolist(),ratio=float(sv[-1]/sv[0]))
    inv=LowMetrics(Q).values(X/Q.cs)
    return dict(physical=ratios,hessian=float(inv[0]),strain=float(inv[1]),
                G=float(inv[2]),invariant_cross=float(inv[3]))

def main():
    result=[];stages={};t0=time.time()
    for file in sorted(Path('swarm/X3/runs').glob('*.json')):
        data=json.loads(file.read_text())
        if 'coefficients' not in data:continue
        L=data['stage']
        if L not in stages:stages[L]=SparseStage(L)
        rec=dict(file=str(file),**metrics(stages[L],np.array(data['coefficients'],float)))
        result.append(rec)
        print(file.stem,'K4=%.7g'%rec['physical'][4]['ratio'],'eFG=%.7g'%rec['invariant_cross'],
              'G=%.7g'%rec['G'],'strain=%.7g'%rec['strain'],flush=True)
    Q=stages[9];S=Q.S;R=S.R
    one=R.zero();one[0]=1
    x=R.zero();x[R.idx[(1,0,0)]]=1
    y=R.zero();y[R.idx[(0,1,0)]]=1
    z=R.zero();z[R.idx[(0,0,1)]]=1
    r2=R.mul(one+x,one+x)+R.mul(y,y);v=r2-one
    power=one.copy();chi=z.copy()
    for k in range(1,10):
        power=R.mul(power,v);chi+=.5*(-1)**(k+1)*power/k
    q=z-r2/2;f=one+q
    X=S.pack(chi,[-R.mul(y,f),R.mul(one+x,f),one])
    rec=dict(file='exact_vacuum_control',**metrics(Q,X),
             residual=float(np.linalg.norm(Q.residual(X/Q.cs))))
    result.append(rec);print('exact_vacuum_control',rec,flush=True)
    Path('swarm/X7/runs/vacuum_audit.json').write_text(json.dumps(result,indent=2))
    print('DONE',len(result),'seconds',time.time()-t0,flush=True)

if __name__=='__main__':main()
