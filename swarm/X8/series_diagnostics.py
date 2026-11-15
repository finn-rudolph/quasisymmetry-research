"""Fourier coefficient and derivative growth along the resolution sequence."""
import sys
import json
import pickle
import numpy as np

for fn in sys.argv[1:]:
    raw=pickle.load(open(fn,'rb'));p=raw['p'];m=raw['meta'];a=m['args']
    nfp,nf=a['nfp'],a['nf']
    phiweight=np.r_[1.,np.full(2*nf,.5)]
    def derivative(c):
        out=np.zeros_like(c)
        for k in range(1,nf+1):
            out[:,2*k-1]=k*nfp*c[:,2*k]
            out[:,2*k]=-k*nfp*c[:,2*k-1]
        out[:,:,0]-=c[:,:,1]
        out[:,:,1]+=c[:,:,0]
        return out
    data=[]
    for n,c in enumerate(p['x'][:-1]):
        tw=np.full(n+1,.5)
        if n%2==0:tw[0]=1.
        wt=tw[:,None,None]*phiweight[None,:,None]
        def norm(cc):return float(np.sqrt(np.sum(wt*cc*cc)))
        norms=[norm(c)]
        work=c.copy()
        for r in range(1,4):
            work=derivative(work);norms.append(norm(work))
        tail=c.copy();tail[:,:2*(nf//2)+1]=0
        energy=np.sum(wt*c*c,axis=(0,2))
        spectrum=np.r_[energy[0],[energy[2*k-1]+energy[2*k] for k in range(1,nf+1)]]
        meanmode=float(np.dot(np.arange(nf+1),spectrum)/spectrum.sum())
        data.append(dict(radial_order=n,derivative_norms=norms,upper_half_norm=norm(tail),
                         mean_fourier_mode=meanmode,mode_norms=np.sqrt(spectrum).tolist()))
    print(json.dumps(dict(file=fn,N=a['N'],nf=nf,F=m['F'],tau_max=m['tau_max'],
                          maxcoef=m['maxcoef'],geometry=data)),flush=True)
