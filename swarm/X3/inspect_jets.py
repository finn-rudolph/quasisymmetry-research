import sys, glob, time
sys.path.insert(0,'swarm/M16')
import numpy as np
from vj import Stage
from cont import scales, invariants, cosines
from cgn import sigma
S=Stage(9)
for f in sorted(glob.glob('swarm/M16/runs/*_L9.npy')):
    if 'fail' in f: continue
    X=np.load(f)
    chi,u=S.fields(X); b=np.linalg.norm([S.R.d(chi,k)[0] for k in range(3)])
    X=S.pack(chi/b,[v*b for v in u])
    n2=np.linalg.norm(X[S.collev==2]); X*=n2**(1.-S.collev)
    print(f.split('/')[-1], 'res',np.linalg.norm(S.residual(X)), 'sigma',sigma(S,X), 'cos',cosines(S,X), 'inv',invariants(S,X), 'max',np.max(np.abs(X)),flush=True)
