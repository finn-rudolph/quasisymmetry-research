"""Run the independent P2 audit with FFT projection (less roundoff than dense quadrature).
Writes separate JSON/text from the original dense-projection diagnostics.
"""
import sys,json
from pathlib import Path
import numpy as np
from scipy.fft import rfft
import p2_crosscheck as pc

def fit_fft(arr,thmat,phmat):
    nt=np.sum(thmat*thmat,axis=0)
    if arr.ndim==3:
        coeff=np.einsum('tm,tpc->mpc',thmat.astype(np.longdouble),arr.astype(np.longdouble))/nt[:,None,None]
    else:
        coeff=np.einsum('tm,tp->mp',thmat.astype(np.longdouble),arr.astype(np.longdouble))/nt[:,None]
    fourier=rfft(coeff,axis=1)/coeff.shape[1]
    out=np.empty((coeff.shape[0],phmat.shape[1])+coeff.shape[2:],dtype=np.longdouble)
    out[:,0]=fourier[:,0].real
    for k in range(1,(phmat.shape[1]+1)//2):
        out[:,2*k-1]=2*fourier[:,k].real
        out[:,2*k]=-2*fourier[:,k].imag
    # Modes below input floating point accuracy otherwise amplify d/dphi noise.
    scale=max(1,float(np.max(np.abs(out))))
    out[np.abs(out)<3e-15*scale]=0
    return np.asarray(out,dtype=float)

def main():
    pc.fit=fit_fft
    new='--new' in sys.argv
    if new:
        from pressure_ellipse_class import EngineEllipse
        E=EngineEllipse(frequency=True,D_one=True)
        exs=json.load(open('swarm/X31/runs/pressure_closed_branches.json'))
        # One moderate-transform branch per certified geometry.
        exs=[exs[0],exs[3],exs[6]]
    else:
        E=pc.EngineG0()
        exs=json.load(open('swarm/X31/runs/closure_mp.json'))
    E.setB();E.first_order();E.level(2);E.level(3);E.V[4]=E.reconstruct(4)
    rows=[]
    for ex in exs:
        for nf in ([int(x) for x in sys.argv[1:] if x!='--new'] or [192,256]):
            row=pc.test(E,ex,nf);row['projection']='FFT, coefficient cutoff3e-15 times max(1,coefficient max)'
            rows.append(row);print(json.dumps(row),flush=True)
            name='p2_fft_new.json' if new else 'p2_fft.json'
            Path('swarm/X31/runs',name).write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
