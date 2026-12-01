"""Check the ODE, both real diagnostics, the singular chart and the reported returns."""
import json
from decimal import Decimal as D,getcontext
from pathlib import Path
import mpmath as mp
import numpy as np
from shooting import circle_seed,flow,defects,adaptive,Kval,Shoot
from local_search import coefficients
from geometry_a import Symmetric,circle
from geometry_b import Geometry
from precision import phat,eq
from precision_b import integrate,residual,K
from cusp_b import arc,lib as cusplib
from cusp_b import param as cusp_parameters
from cusp_local import coefficients as cusp_coefficients
from cusp_precision import moments as cusp_moments

def main():
    getcontext().prec=58;mp.mp.dps=54
    z,p,h=circle_seed(.5,1.,16)
    full,_,_=circle_seed(.5,1.,32)
    O=adaptive(z,p,h/16,2)
    assert np.max(abs(O[:,1]-full[1::2]))<4e-10
    assert np.max(abs(O[-1,-1,[1,2,5]]))<1e-9
    assert np.max(abs(defects(z,p)[:,1]))<1e-8
    print('Exact A branch agrees with DOP853 at interior points and the sections.')

    # Decimal Taylor jets followed by the unmodified polynomial, compared with C.
    for z,p in [(np.array([.8,.13,-.2,.48,.65,-.28]),np.array([-.13,0.,.31,.55])),
                (np.array([1.3,-.45,.32,-.38,.41,.3]),np.array([0.,0.,-.54,.21]))]:
        init=[D(str(z[0])).sqrt(),*map(lambda q:D(str(q)),z[1:])]
        dd=phat(init,tuple(D(str(p[k])) for k in [0,2,3]))
        val=defects(z,p)[0];assert abs(complex(dd)-complex(val[0],val[1]))<1e-9
    z=np.array([1.,.26,-.13,.47,.33,-.38]);p=np.array([0.,.43,-.28,.38])
    Z=[flow(z,p,sign*1e-5,8)[0][0,0] for sign in [-1,1]]
    dK=(Kval(Z[1][None,:],p)-Kval(Z[0][None,:],p)).item()/(2e-5)
    assert abs(dK-defects(z,p)[0,0]/8)<2e-7
    print('Independent Taylor polynomial and the B identity Re(Phat)/8 = K\' agree.')

    for mode,v in [('A',np.array([.5,-.23,0.,-.12,0.,.23,.13])),
                   ('B',np.array([.5,-.23,.11,0.,.3,.23,.13]))]:
        y,q,A,a,d,g,c=v;z=np.array([1.,0.,0.,y,y*(2*y*y+.25-q),A]);p=np.array([a,d,g,c])
        out,ok=flow(z,p,.04,120)
        val=defects(out[0],p)[0]
        pred=np.polynomial.polynomial.polyval(.4,coefficients(mode,v,.1))
        assert ok[0] and abs(pred-(val[0]/8 if mode=='A' else val[2]))<2e-10
    s=Symmetric(40,192);r=s.calc(circle(s,.22,.17),True)
    assert max(r['norms'][:2])<1e-9 and r['norms'][2]>.25
    s=Geometry('stops',8,256)
    z=s.calc(np.zeros(s.nvar),True)
    assert z['Emiss']<2e-13 and z['min_st']>.6 and z['drS']>.1
    print('Local Taylor coefficients, the integrated A law and the two-stop B chart pass.')

    # Both one-sided launches must give the known first two jets and the
    # energy-law value; check an overlapping Taylor/regular integration.
    H,Phi=.8,.53;cp=np.array([H,Phi,-1.5,.2]);t=1e-5
    first=-(H*H+1j*H)/(1+H*H)
    second=Phi*(3*H+1j*(1-2*H*H))
    for side in [-1,1]:
        zz=np.empty(6);cusplib.cuspstart(*cp,side*t,zz)
        assert abs((zz[2]+1j*zz[3]-first*(side*t))*2/t**2-second)<4e-5
        ok,zz=arc(cp,side,0,2e-4,.018)
        direct=np.empty(6);cusplib.cuspstart(*cp,side*.018,direct)
        assert ok and np.max(abs(zz[1:]-direct))<3e-9
    print('Ordinary B cusp launches agree with both stop jets and the regular flow.')
    Kjet=cusp_coefficients(*cp)
    smooth=cusp_moments(*(mp.mpf(str(q)) for q in cp),nmax=8)
    assert max(abs(Kjet[:8]-np.array(smooth,dtype=float)))<3e-13
    for side in [-1,1]:
        ok,z=arc(cp,side,0,3e-5,.066)
        Kpoint=Kval(z[None,1:],cusp_parameters(cp))[0]
        assert ok and abs(np.polynomial.polynomial.polyval(side*.066,Kjet)-Kpoint)<3e-10
    print('Two cusp moment formulas and a separate regular integration agree.')

    a=json.loads(Path('runs/precision.json').read_text())
    rr,V=eq(list(map(mp.mpf,a['P'])),96,32)
    assert max(map(abs,rr))<mp.mpf('1e-19')
    assert abs(V[1].real-V[0].real)>mp.mpf('.7538')
    b=json.loads(Path('runs/precision_b.json').read_text())
    st,pa=integrate(b['P'],192,36,8)
    assert max(map(abs,residual(st)))<D('1e-17')
    Kvals=[K(q,pa) for q in st];assert max(Kvals)-min(Kvals)>47
    print('Both high-precision data sets return and close in the independent check.')
    print('Both fail the unused real law at interior points.')
if __name__=='__main__':main()
