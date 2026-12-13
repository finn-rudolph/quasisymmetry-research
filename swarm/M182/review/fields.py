"""Separate reader and Fourier projection for M182 referee. No imports from either lane."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.io import netcdf_file
from scipy.fft import ifft2
from scipy.optimize import brentq

D = Path(__file__).resolve().parents[1]
pub = D / "scratch/public"
names = dict(HSX="wout_hsx", QHb5="wout_202201", LS54="wout_LandremanSengupta",
             NCSX="boozmn_li", QAasym="boozmn_50", LPQA="boozmn_128", LSP53="boozmn_Land")
targets = [.2,.5,.8,.1,.35,.65,.95]
pi = np.pi

def load(name):
    return json.loads((D / (name + ".json")).read_text())

def spectrum(m, n, a, shape):
    """Real part of a one-sided complex series on a periodic angle grid."""
    x = np.zeros(shape, complex)
    np.add.at(x, (m % shape[0], n % shape[1]), a)
    return ifft2(x, norm="forward").real

def project(v, i, M, J, refine):
    # Grid in VMEC theta and z=P*zeta. Construct two displacement
    # series directly, and project all output modes in one matrix product.
    P = int(v["nfp"])
    io = v["iotas"][i]
    m = v["xm_nyq"].astype(int)
    n = v["xn_nyq"].astype(int)
    I, G = v["bsubumnc"][i], v["bsubvmnc"][i]
    assert m[0] == n[0] == 0 and not np.any(n % P)
    pot = np.where(m, I/np.where(m,m,1), -G/np.where(n,n,1))
    pot[0] = 0
    shape = (4*M+8+refine, 4*J+8+refine)
    def grid(coef, mm=m, nn=n):
        return spectrum(mm,-nn//P,coef,shape)
    b = grid(v["bmnc"][i])
    h = grid(v["gmnc"][i])
    ma,na = v["xm"].astype(int), v["xn"].astype(int)
    U, V = np.indices(shape) * (2*pi/np.array(shape))[:,None,None]
    C = G[0]+io*I[0]
    def displacement(a,b):
        lam = grid(-1j*v["lmns"][i]*(1j*ma)**a*(-1j*na/P)**b,ma,na)
        pot0 = grid(-1j*pot*(1j*m)**a*(-1j*n/P)**b)
        return (G[0]*lam+io*pot0)/C, P*(pot0-I[0]*lam)/C
    du,dv = displacement(0,0)
    ux,vx = displacement(1,0)
    uy,vy = displacement(0,1)
    det = (1+ux)*(1+vy)-uy*vx
    x,z = (U+du).ravel(), (V+dv).ravel()
    assert det.min()>0
    L = np.exp(1j*np.outer(np.arange(M+1),x))
    R = np.exp(-1j*np.outer(z,np.arange(-J,J+1)))
    c = 2*((L*(b*det).ravel())@R)/b.size
    c[0,:J] = 0
    c[0,J] /= 2
    # Check |B| and g at all VMEC points. Keep real coefficients for VMEC symmetry.
    err = np.linalg.norm((L.T@c.real*R).sum(axis=1).real-b.ravel())/np.linalg.norm(b)
    jac = np.max(np.abs(np.abs(h*b*b*2*pi/(det*C*v["phi"][-1]))-1))
    mm,jj = np.indices(c.shape)
    sel = (mm>0)|(jj>=J)
    return mm[sel],(jj[sel]-J)*P,c[sel].real,io,err,jac

def surfaces(name,M=40,J=24,refine=0,info=False):
    with netcdf_file(next(pub.glob(names[name]+"*.nc")),mmap=False) as f:
        v = {k:x.data for k,x in f.variables.items()}
    boo = "jlist" in v
    ext = "_b" if boo else ""
    P = int(v["nfp"+ext])
    ns = int(v["ns"+ext])
    idx = v["jlist"]-1 if boo else np.arange(1,ns)
    s = (idx-.5)/(ns-1)
    if info:
        print(name, "ns",ns,"P",P,"aspect",float(v["aspect"+ext]),
              ("jlist "+str((idx+1).tolist()) if len(idx)<10 else ""),
              ("beta "+str(float(v["betatotal"])) if not boo else ""))
    for r in dict.fromkeys(np.argmin(abs(s-t)) for t in targets):
        i = idx[r]
        if boo:
            m,n = v["ixm_b"].astype(int),v["ixn_b"].astype(int)
            a = v["bmnc_b"][r]-1j*(v["bmns_b"][r] if "bmns_b" in v else 0)
            io = v["iota_b"][i]
            err = jac = None
        else:
            m,n,a,io,err,jac = project(v,i,M,J,refine)
        N = {"HSX":4,"QHb5":-4,"LS54":4}.get(name,0)
        assert not np.any(n%P) and n[np.argmax(abs(a)*(m==1))]==N
        k = N*m-n
        A = a/float(a[(m==0)&(n==0)][0].real)
        phase = np.angle(-np.conj(A[(m==1)&(k==0)][0]))
        A = A*np.exp(1j*phase*m)
        w = io-N
        on = k==0
        def bs(x,d=0):
            return (np.exp(1j*np.multiply.outer(x,m[on]))@((1j*m[on])**d*A[on])).real
        g = np.linspace(-pi,pi,2049)
        vals = bs(g)
        def extreme(x):
            return brentq(lambda y:bs(y,1), x-.01, x+.01)
        t0,t1 = extreme(g[vals.argmin()]),extreme(g[vals.argmax()])
        A = A*np.exp(1j*t0*m)
        lo,hi = sum(A[on]).real,(A[on]@np.exp(1j*m[on]*(t1-t0))).real
        yield SimpleNamespace(name=name,s=float(s[r]),P=P,N=N,m=m,n=n,k=k,j=k//P,
                A=A,w=w,nu=m+k/w,lo=lo,depth=hi-lo,err=err,jac=jac)

def qs(r,A):
    K = r.k
    b = spectrum(r.m,-r.n//r.P,A,(192,144))
    kb = spectrum(r.m,-r.n//r.P,1j*K*A,b.shape)
    e = np.sqrt(np.mean(kb**2/b**4)/np.mean(b**-2))
    return np.linalg.norm(A[K!=0])/np.sqrt(2),e,np.sqrt(.5*(abs(A)**2@abs(K)))

def random_vectors(name,rs):
    ci = dict(HSX=3,QHb5=4,LS54=5)[name]
    off = rs[0].k!=0
    n = len(off)
    wt = np.sum([abs(r.A)**2 for r in rs[:3]],axis=0)*off
    wt /= sum(wt)
    V = np.random.default_rng(183000+ci).normal(size=(n,24))*off[:,None]
    Z, Y = [], []
    for p in range(4):
        z = np.random.default_rng(182000+10*ci+p).normal(size=(12,n))*off
        Z.extend(z*(.5/np.sqrt(z**2@wt))[:,None])
        y = np.random.default_rng(184000+10*ci+p).random((12,n))
        Y.extend(-2.*((y<.5)&off))
    return V,wt,np.array(Z),np.array(Y)
