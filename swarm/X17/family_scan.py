"""Targeted prime-field ranks throughout the explicit exceptional family.

Exact-Q rank implications use the analytic N/D upper bounds described in
family_extension.md. A failed modular test is only flagged, never called
a characteristic-zero exception without further proof.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from flint import nmod_mat
from gaussian_certificate import ns,cert
from exceptional_family import seed,base_units
from profile_scan import units
from vj import Stage

def cases():
    out=[]
    for B,g,D in [(1,0,1),(0,1,-1),(1,1,0),(1,1,1),(2,-1,1),(1,-1,-1)]:
        for k in [-2,-1,0,1,2]:
            out.append(dict(A=1,B=B,gamma=g,D=D,kappa=k,q0=(1,0)))
    out.extend([dict(A=2,B=1,gamma=1,D=2,kappa=3,q0=(1,1)),
                dict(A=-1,B=2,gamma=-2,D=1,kappa=-3,q0=(2,1))])
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--levels',default='10');ap.add_argument('--out',default='family_scan');args=ap.parse_args();out=[]
    for L in map(int,args.levels.split(',')):
        S=Stage(L,args.prime);p=args.prime;Jzero=S.jacobian(np.zeros(S.nunk,dtype=np.int64))
        for idx,params in enumerate(cases()):
            start=time.time();X,V=seed(S,params);J=S.jacobian(X)
            assert not np.any(S.residual(X));assert not np.any(J@V%p)
            G,W=units(S,X);exactunits=base_units(params)
            rec=dict(case=idx,L=L,prime=p,params=params,G_Q=str(exactunits[0]),W_Q=str(exactunits[1]))
            if not G or not W:rec['status']='outside_U_modp'
            else:
                r=nmod_mat(J.tolist(),p).rank();rec['rank']=r;rec['nullity']=S.nunk-r
                if r==S.nunk-(3*L+15):
                    N=ns(J,p);strain=np.asarray([np.asarray(S.strain(N[:,j]))[:,0] for j in range(N.shape[1])],dtype=np.int64).T
                    C=ns(strain,p);T=N@C%p;assert T.shape[1]==3*L+14
                    D=(S.jacobian(V)-Jzero)%p;Q2=D@V%p*pow(2,-1,p)%p;mixed=D@T%p
                    A=np.column_stack((J,mixed,Q2));rr=nmod_mat(A.tolist(),p).rank();rec['divided_rank']=rr-r
                    rec['status']='rigid_Q' if L==10 and rr-r==15 else 'extra_divided_degeneracy_modp'
                    # Complete nonzero minors and tangent lift data for each passing point.
                    if rec['status']=='rigid_Q':
                        rec['jacobian_certificate']=cert(J,p);rec['divided_certificate']=cert(A,p)
                else:rec['status']='extra_linear_degeneracy_modp'
            rec['seconds']=round(time.time()-start,3);out.append(rec)
            print(json.dumps({k:v for k,v in rec.items() if not k.endswith('_certificate')}),flush=True)
            Path(f'swarm/X17/runs/{args.out}.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
