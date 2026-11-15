"""Read-only audit of saved chart jets; writes only X7 outputs.

Report X5's chart-weighted test AND a physical Cartesian Taylor test. The
latter uses length 1/|u0|, translation generators of that length, and symmetric
Taylor-tensor weights, so it is invariant under Euclidean changes of frame and
the physical similarity used by X5. Finite jets/float singular values only.
"""
import sys,json,glob,math,time
from pathlib import Path
sys.path.insert(0,'swarm/X5')
from chart_seed import Algebra,build,mk,rescale,np,jnp
from killing import defect

S6=mk(6,.3,free=True);T=Algebra(S6.A)

def metrics(y,source):
    y=rescale(source,y,S6); S=S6; A=S.A
    X,beta,C,D=S.unpack(jnp.asarray(y));X=np.asarray(X)
    beta,C,D=map(np.asarray,(beta,C,D))
    part=S.parts(jnp.asarray(y)); B=np.asarray(part['B']);xq=np.asarray(part['Xq'])
    invdet=T.inv(np.asarray(part['Delta']))
    gq=np.array([[T.mul(v,invdet) for v in row] for row in
                 [T.cross(xq[1],xq[2]),T.cross(xq[2],xq[0]),T.cross(xq[0],xq[1])]])
    def dx(v,j):return sum(T.mul(T.d(v,i),gq[i,j]) for i in range(3))
    db=np.array([[dx(B[k],j) for j in range(3)] for k in range(3)])
    un=np.linalg.norm(xq[2,:,0]);ell=1/un
    columns=[ell*db[:,j] for j in range(3)]
    for j in range(3):
        w=[T.c(float(i==j)) for i in range(3)]; K=T.cross(w,X);wB=T.cross(w,B)
        columns.append(np.array([sum(T.mul(K[i],db[k,i]) for i in range(3))-wB[k] for k in range(3)]))
    mons=[tuple(m) for m in A.monos if sum(m)<=4]
    out=np.zeros((len(mons),3,6))
    for cc,col in enumerate(columns):
        derivatives={(0,0,0):col}
        for mi,m in enumerate(mons):
            d=sum(m)
            if d:
                ax=next(i for i in range(3) if m[i]);prev=list(m);prev[ax]-=1
                derivatives[m]=np.array([dx(v,ax) for v in derivatives[tuple(prev)]])
            fac=math.prod(math.factorial(v) for v in m)
            out[mi,:,cc]=derivatives[m][:,0]*ell**d/math.sqrt(fac*math.factorial(d))
    svs={}
    for d in [1,2,3,4]:
        M=out[[sum(m)<=d for m in mons]].reshape(-1,6)
        sv=np.linalg.svd(M,compute_uv=False)
        svs[d]=dict(sv=sv.tolist(),ratio=float(sv[-1]/sv[0]))
    gradbeta=sum(T.d(beta,i)[0]*gq[i,:,0] for i in range(3))
    gb=gq[1,:,0];eg=np.cross(gb,gradbeta)
    Ux=np.array([[dx(xq[2,k],j)[0] for j in range(3)] for k in range(3)])
    strain=(Ux+Ux.T)/2;u=xq[2,:,0];gp=gq[0,:,0]
    gauge=(np.outer(u,gp)+np.outer(gp,u))/2
    mod=strain-gauge*np.sum(strain*gauge)/np.sum(gauge*gauge)
    return dict(physical=svs,chart={d:float(v[-1]/v[0]) for d,v in defect(y,N=6).items()},
                u0=float(un),C0=float(C[0]),D0=float(D[0]),
                Cp=float(T.d(C,0)[0]),Dp=float(T.d(D,0)[0]),
                beta0=float(beta[0]),betap=float(T.d(beta,0)[0]),
                invariant_cross=float(np.linalg.norm(eg)*ell**3),
                strain_mod_flux=float(np.linalg.norm(mod)*ell**2),
                chart_condition=float(np.linalg.cond(xq[:,:,0].T)))

def main():
    entries=[]
    for f in sorted(glob.glob('swarm/M15/runs/*.npy')):
        name=Path(f).stem
        if '_N' in name:
            if not name.endswith('_N10'):continue
            C0,Xe0={'A':(.3,1.),'B':(.7,2.),'C':(-.5,1.),'b2':(.7,1.)}[name.split('_')[1]]
            entries.append((f,mk(10,.3,C0=C0,Xe0=Xe0)))
        else:
            y=np.load(f);rho=.5 if 'M2' in name else .3
            entries.append((f,mk(11,rho,free=len(y)==1097)))
    f='swarm/M9/runs/brr_b1_N10.npy'
    if Path(f).exists():entries.append((f,mk(10,1.)))
    for f in sorted(glob.glob('swarm/X5/runs/*.npy')):
        N=12 if 'N12' in f else 11
        entries.append((f,mk(N,.3,free=True)))
    result=[];t0=time.time()
    for f,S in entries:
        y=np.asarray(np.load(f,allow_pickle=True),float);assert len(y)==S.ny,(f,len(y),S.ny)
        rec=dict(file=f,**metrics(y,S));result.append(rec)
        print(Path(f).stem,'K4=%.6g'%rec['physical'][4]['ratio'],
              'chart=%.6g'%rec['chart'][4], 'eFG=%.6g'%rec['invariant_cross'],
              'strain=%.6g'%rec['strain_mod_flux'],'Cp=%.4g Dp=%.4g'%(rec['Cp'],rec['Dp']),flush=True)
        Path('swarm/X7/runs/mhs_audit.json').write_text(json.dumps(result,indent=2))
    print('DONE',len(result),'seconds',time.time()-t0,flush=True)

if __name__=='__main__':main()
