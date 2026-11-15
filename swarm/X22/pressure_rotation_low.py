"""Bounded modular low projection of rotational pressure incidence."""
import argparse,json,sys,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from pressure_modular_ad import ad_fields,ns,jacobian
sys.path.insert(0,'swarm/X20')
from exceptional_seeds import rotation_seed

def rank(A,p):return nmod_mat(A.tolist(),p).rank()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=14)
    ap.add_argument('--primes',default='32003,32009');args=ap.parse_args();records=[]
    for p in map(int,args.primes.split(',')):
        start=time.time();S,X=rotation_seed(args.level,p)
        A=jacobian(S,X,cleared=True);N=ns(A,p);rA=S.nunk-N.shape[1]
        out,strain,_=ad_fields(S,X,N)
        assert not np.any(out[0]) and not np.any(out[1])
        assert rank(strain,p)==1
        V=ns(strain,p);T=N@V%p
        k=next(j for j in range(N.shape[1]) if np.any(strain[:,j]));e=N[:,k]
        out2,_,_=ad_fields(S,X,T,e);mixed=out2[3]
        assert not np.any(out2[0]) and not np.any(out2[1]) and not np.any(out2[2])
        M=np.column_stack((A,mixed));rr,rm=nmod_mat(M.tolist(),p).rref()
        piv=[next(j for j in range(M.shape[1]) if rr[i,j]) for i in range(rm)]
        C=np.asarray([[int(rr[i,S.nunk+j]) for j in range(T.shape[1])]
                      for i,pc in enumerate(piv) if pc>=S.nunk],dtype=np.int64)
        U=ns(C,p);I=T@U%p
        # At the rational rotation seed k0=(0,12,0), curl k0=(0,0,12).
        # The normalized gradient numerator has denominator C0 F0^2.
        # Its derivative's denominator term drops out of k0.dot(delta curl k)
        # because k0.dot(curl k0)=0. Up to a nonzero scalar the pitch
        # variation is C0*F0*delta H_z + delta numerator_(x,z)
        # - delta numerator_(z,x), where u=H/F.
        _,grad,fields=ad_fields(S,X,I,full_gradient=True)
        F0=int(fields['F'][0][0]);C0=6
        pitch=(C0*F0*fields['H'][2][1][0]+grad[2]-grad[6])%p
        dj=next(j for j,c in enumerate(S.cols) if c[0]=='d' and c[3]==0)
        D0=I[dj]
        projections=[]
        for d in range(1,args.level+1):
            jj=[j for j,c in enumerate(S.cols) if c[1]<=d]
            dd=[j for j,c in enumerate(S.cols) if c[0]=='d' and c[1]<=d]
            projections.append(dict(level=d,incidence_low_rank=rank(I[jj],p),
                                    D_profile_rank=rank(I[dd],p) if dd else 0))
        rec=dict(arithmetic='exact mod p; finite-jet evidence only',L=args.level,prime=p,
                 jacobian_rank=rA,TN=T.shape[1],mixed_rank=rm-rA,incidence=I.shape[1],
                 pitch_rank=rank(pitch[None,:],p),D0_rank=rank(D0[None,:],p),
                 pitch_D0_joint_rank=rank(np.asarray([pitch,D0]),p),
                 projections=projections,seconds=time.time()-start)
        records.append(rec);print(json.dumps(rec),flush=True)
        Path(f'swarm/X22/runs/pressure_rotation_low_L{args.level}.json').write_text(json.dumps(records,indent=2)+'\n')

if __name__=='__main__':main()
