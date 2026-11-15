"""Column-equilibrated structured elimination, with original equation norms.

Only the representations of generalized inverses/null bases change. The low
base remains Euclidean-orthonormal. This is an experimental numerical variant;
compare objectives and finite differences before trusting it. All residuals
are still evaluated in the original rows.
"""
import numpy as np
from m15lib import gap_at,gap_rank,RANKS


def structure(Bk,y,base_dim=None,verbose=False,ranks=RANKS,row_equilibrate=False,orthonormal_null=False,fiber_block_scale=False):
    St=Bk.St;F=St.F(y);J=St.J(y)
    cL,cH,cZ,rlo,rhi,rnew=Bk.cL,Bk.cH,Bk.cZ,Bk.rlo,Bk.rhi,Bk.rnew
    u,s,vt=np.linalg.svd(J[np.ix_(rlo,cL)],full_matrices=True)
    klo=ranks['lo'];T6=vt[klo:].T;plo=(vt[:klo].T,u[:,:klo],s[:klo])
    M=J[np.ix_(rhi,cH)]
    mn=np.linalg.norm(M,axis=0)
    mc=np.where(mn>0,1/np.maximum(mn,1e-12),1.)
    T=M*mc[None,:];rw=np.ones(len(M))
    if row_equilibrate:
        rn=np.linalg.norm(T,axis=1)
        rw=1/np.maximum(rn,max(np.max(rn)*1e-4,1e-12))
    u1,s1,v1t=np.linalg.svd(rw[:,None]*T,full_matrices=True)
    # P = D V S^-1 U^T R. Store R U so the original-row correction
    # and multiplier formulas remain valid. R U_null spans ker(M^T).
    k10=ranks['m10'];U10=rw[:,None]*u1[:,:k10];U10p=rw[:,None]*u1[:,k10:];S10v=s1[:k10]
    V10=mc[:,None]*v1t[:k10].T;N10=mc[:,None]*v1t[k10:].T
    if orthonormal_null:N10=np.linalg.qr(N10,mode='reduced')[0]
    JhL=J[np.ix_(rhi,cL)];Bc=U10p.T@JhL@T6
    u2,s2,v2t=np.linalg.svd(Bc,full_matrices=True)
    if base_dim is None:k2,g2=gap_rank(s2,max(1,len(s2)-12),len(s2))
    else:
        k2=T6.shape[1]-base_dim;g2=gap_at(s2,k2)
    B6=T6@v2t[k2:].T;pc=(T6@v2t[:k2].T,u2[:,:k2],s2[:k2])
    dH6=-V10@((U10.T@JhL@B6)/S10v[:,None])
    JnL,JnH,T11=J[np.ix_(rnew,cL)],J[np.ix_(rnew,cH)],J[np.ix_(rnew,cZ)]
    Af=np.concatenate([JnH@N10,T11],axis=1)
    norms=np.linalg.norm(Af,axis=0)
    fc=np.where(norms>0,1/np.maximum(norms,max(np.max(norms)*1e-12,1e-12)),1.)
    if fiber_block_scale:
        nn=N10.shape[1]
        rms=np.linalg.norm(Af[:,:nn])/np.sqrt(max(nn,1))
        fc[:nn]=1/max(rms,1e-12)
    uf,sf,vft=np.linalg.svd(Af*fc[None,:],full_matrices=False)
    kf=ranks['f'];Uf=uf[:,:kf]
    # Stored vf includes the variable scaling, so base_step/lifts give
    # J_f W=Uf and solve the same original affine least-squares problem.
    vf=vft[:kf]*fc[None,:]
    Pp=lambda x:x-Uf@(Uf.T@x)
    f=F[rnew];Ab=JnL@B6+JnH@dH6
    return dict(F=F,J=J,f=f,c_lo=F[rlo],c_hi=F[rhi],T6=T6,plo=plo,
                k10=k10,U10=U10,S10v=S10v,V10=V10,U10p=U10p,N10=N10,
                B6=B6,pc=pc,dH6=dH6,Uf=Uf,sf=sf[:kf],vf=vf,Af=Af,Ab=Ab,
                bt=Pp(f),Abt=Pp(Ab),obj=np.linalg.norm(Pp(f)),JhL=JhL,
                gaps=dict(lo=(klo,gap_at(s,klo)),m10=(k10,gap_at(s1,k10),s1[k10-1]/s1[0]),
                          cond=(k2,g2,s2[k2-1],s2[k2] if k2<len(s2) else 0),f=(kf,gap_at(sf,kf))),
                base_sv=s2[k2:],cond_sv=s2,
                scaling=dict(row_equilibrated=bool(row_equilibrate),
                             orthonormal_null=bool(orthonormal_null),
                             fiber_block_scale=bool(fiber_block_scale),
                             m10_range=[float(min(mc)),float(max(mc))],
                             row_range=[float(min(rw)),float(max(rw))],
                             fiber_range=[float(min(fc)),float(max(fc))],
                             m10_null_error=float(np.linalg.norm(M@N10)),
                             fiber_null_relative=float(sf[kf]/sf[0])))
