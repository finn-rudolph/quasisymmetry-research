"""New nearby stage9 branches, using null-tangent perturbations and Newton correction."""
from newton import *
from scipy.linalg import lstsq

def main(args):
    E=Model('swarm/X3/runs/certcenter_decimal.json',9);rng=np.random.default_rng(1283)
    y=E.y0;c=E.evaluate(y);h=E.M.h@c['z'];hn=2*h@E.Hmap
    D=np.vstack([c['D'],hn]);U,s,V=svd(D,full_matrices=True);k=np.count_nonzero(s>s[0]*1e-9);N=V[k:].T
    print('stage9 low tangent dim',N.shape[1],'D rank',k,'gap',s[k-1]/s[0],'next',s[k]/s[0],flush=True)
    for seed in range(3):
        v=N@rng.normal(size=N.shape[1]);v*=.2/np.linalg.norm(v);yy=E.retract(y+v)
        for it in range(35):
            c=E.evaluate(yy);hn=E.M.h@c['z'];r=np.r_[c['r'],hn@hn-1];D=np.vstack([c['D'],2*hn@E.Hmap]);res=np.linalg.norm(r)
            if it%5==0:print('seed',seed,'it',it,'r',res,flush=True)
            if res<2e-11:break
            p=lstsq(D,-r,cond=1e-10,lapack_driver='gelsd')[0]
            for j in range(12):
                yp=E.retract(yy+p*2**-j);cp=E.evaluate(yp)
                if np.linalg.norm(cp['r'])<res:yy=yp;break
            else:break
        c=E.evaluate(yy);X=c['z']*E.Q.cs
        data=dict(stage=9,source='null tangent at X3 certificate, amplitude .2',seed=seed,weighted_residual=float(np.linalg.norm(c['r'])),max_raw_residual=float(np.max(np.abs(c['r']/E.Q.rs))),coefficients=X.tolist())
        Path(f'swarm/X12/runs/fresh9_{seed}.json').write_text(json.dumps(data,indent=2));print('DONE',seed,data['weighted_residual'],E.M.values(c['z']),flush=True)
if __name__=='__main__':main(sys.argv[1:])
