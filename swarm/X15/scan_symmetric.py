"""Bounded exact-prime scan of quadratic axisymmetric data on U.

Modular rank failure is not a rational failure certificate. Nonzero minors
combine with the analytic family upper bound to certify maximal Q rank.
"""
import json,sys
from pathlib import Path
import numpy as np
from flint import nmod_mat
sys.path.insert(0,'swarm/M16')
from vj import Stage
from seeds import axisym

def main():
    p=32003;L=9;S=Stage(L,p);out=[]
    vals=['-3','-2','-1','-1/2','1/2','1','2','3']
    for b in vals:
        for c in vals:
            _,X=axisym(L,1,[b,c],1,0,p=p,stage=S)
            R=S.R;chi,u=S.fields(X);B=[R.d(chi,i) for i in range(3)]
            F=R.red(sum(R.mul(v,v) for v in B));df=[R.d(F,i) for i in range(3)]
            G=R.red(sum(R.mul(B[i],df[i]) for i in range(3)));dg=[R.d(G,i) for i in range(3)]
            aa,bb,cc=([int(v[0]) for v in w] for w in (df,dg,B))
            W=sum(aa[i]*(bb[(i+1)%3]*cc[(i+2)%3]-bb[(i+2)%3]*cc[(i+1)%3]) for i in range(3))%p
            if not G[0] or not W:
                rec=dict(b=b,c=c,G=int(G[0]),W=W,status='outside_U_modp')
            else:
                assert not np.any(S.residual(X))
                J=S.jacobian(X);r=nmod_mat(J.tolist(),p).rank()
                rec=dict(b=b,c=c,G=int(G[0]),W=W,rank=r,status='maximal' if r==553 else 'exception_modp')
            out.append(rec);print(json.dumps(rec),flush=True)
    Path('swarm/X15/runs/quadratic_scan.json').write_text(json.dumps(dict(prime=p,stage=L,observations=out),indent=2)+'\n')

if __name__=='__main__':main()
