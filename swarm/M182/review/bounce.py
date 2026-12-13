"""Bounce-action derivative via a phase FFT. Independent of M182 and X166."""
import ctypes
import subprocess
from functools import lru_cache
from pathlib import Path
from scipy.special import roots_legendre
from scipy.fft import ifft, fft
from fields import np, pi, spectrum, load, surfaces, random_vectors
from topology import status

@lru_cache(None)
def integral():
    here = Path(__file__).resolve().parent
    so = here/"scratch/action.so"
    so.parent.mkdir(exist_ok=True)
    subprocess.run(["gcc","-O3","-shared","-fPIC",str(here/"action.c"),"-lm","-o",str(so)],check=True)
    fn = ctypes.CDLL(str(so)).integral
    fn.argtypes = [ctypes.c_int]*4+[np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")]*6
    fn.restype = ctypes.c_int
    return fn

@lru_cache(None)
def nodes(nq,nb,design):
    x,w = roots_legendre(nq)
    bands = [[.15,.85]] if design else [[.05,.15],[.15,.85],[.85,.95]]
    q,dq = [],[]
    for a,b in bands:
        q.extend(a+(x+1)*(b-a)/2)
        dq.extend(w*(b-a)/2)
    theta = (np.arange(nb)+.5)*pi/nb
    return np.array(q),np.array(dq),.5*(1-np.cos(theta)),np.sin(theta)*pi/(2*nb)

@lru_cache(4)
def phase(n,nu,lo,hi,P,w,shift):
    j = np.arange(lo,hi+1)
    return np.exp(1j*np.outer(j,P*np.linspace(-pi,pi,n+1)/w+2*pi*shift/nu))

def drift(r,A,n=1024,nu=96,nq=36,nb=96,design=False,shift=.37):
    # grid of signed strengths at fixed labels via the sheared double Fourier transform
    jmin,jmax = min(r.j),max(r.j)
    mat = np.zeros((jmax-jmin+1,n),complex)
    np.add.at(mat,(r.j-jmin,r.m),A*(-1.)**r.m)
    f = ifft(mat,axis=1,norm="forward")
    z = np.zeros((nu,n+1),complex)
    ff = np.column_stack((f,f[:,0]))*phase(n,nu,jmin,jmax,r.P,r.w,shift)
    if len(ff)<=nu:
        z[np.arange(jmin,jmax+1)%nu] = ff
    else:
        for j,row in enumerate(ff,jmin):
            z[j%nu]+=row
    b = ifft(z,axis=0,norm="forward").real.copy()
    q,dq,x,weights = nodes(nq,nb,design)
    y = r.lo+q*r.depth
    J,T = np.empty((2,nu,len(y)))
    rc = integral()(n,nu,len(y),nb,b,y,x,weights,J,T)
    if rc:
        raise ValueError((rc,r.name,r.s))
    k = np.fft.fftfreq(nu,1/nu)*r.P
    d = ifft((1j*k)[:,None]*fft(J,axis=0),axis=0).real
    inv = np.mean(spectrum(r.m,-r.n//r.P,A,(192,144))**-2)
    wt = (r.depth/(4*pi*inv))*dq/y**2
    D2 = (wt*(d*d/T).mean(axis=0)/r.w**2).reshape(-1,nq).sum(axis=1)
    prob = (wt*T.mean(axis=0)).reshape(-1,nq).sum(axis=1)
    return np.sqrt(D2),prob

def quickguard(r):
    # Sufficient continuum test using only the projected series, bounds on off-line values and slopes.
    x = np.linspace(0,pi,1025)
    on = r.k==0
    m = r.m[on]
    c = r.A[on]
    assert max(abs(c.imag))<1e-13
    z = np.exp(1j*np.outer(x,m))*c
    v = z.real.sum(axis=1)
    d = (z@(1j*m)).real
    gap = .5*(x[1]-x[0])
    vf = gap*(abs(c)@m)
    df = gap*(abs(c)@m**2)
    def check(a):
        b = abs(a[~on])
        delta = sum(b)+vf
        a0,a1 = r.lo+.05*r.depth-delta,r.lo+.95*r.depth+delta
        return (v[0]<a0 and v[-1]>a1 and
                np.min(d[(v>=a0)&(v<=a1)])>df+b@abs(r.nu[~on])+1e-10)
    return check

def hsx():
    rs = list(surfaces("HSX"))
    V,_,_,_ = random_vectors('HSX',rs)
    for i in [1,4]:
        r = rs[i]
        for grid in [(1536,256,80,192),(3072,512,144,320)]:
            vs = []
            for rec in [{}]+load("t3_HSX")["steps"]:
                A = r.A if not rec else r.A*(1+V@rec["y"])
                dd,pp = drift(r,A,*grid,design=True)
                vs.append(dd[0])
            print("HSX",r.s,grid,"initial",vs[0],"ratios",np.round(np.array(vs)/vs[0],7))
    r = list(surfaces("QAasym"))[1]
    for eps in [.25,1/16,1/256]:
        a = r.A*np.where(r.k==0,1.,eps)
        print("QAasym",r.s,"eps",eps,status(r,a))
        if eps==1/256:
            print("Db/eps",drift(r,a,4096,144,144,512,True)[0][0]/eps)

if __name__=="__main__":
    hsx()
