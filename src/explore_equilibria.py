"""Reproducible surface diagnostics for both supplied exact equilibrium families.
No equilibrium or QS is inferred from small collocation residuals. Axisymmetric
members are controls. Uses Cartesian fourth-order finite differences, including
for the complex-valued sheared construction (complex-step is invalid there).
Outputs JSON to stdout; no files are written by this script.
"""
import json
import numpy as np


def integer_field(q,e):
    x,y,z=np.moveaxis(np.asarray(q),-1,0)
    a,b=np.sqrt(1+e),np.sqrt(1-e)
    ss=x*x/(a*a)+y*y/(b*b)
    rad=1-(1-ss)**2-4*z*z
    if np.any(rad<=0): raise ValueError('outside smooth domain')
    f=np.sqrt(rad)
    B=np.stack(((2*z*x-a/b*f*y)/ss,(2*z*y+b/a*f*x)/ss,1-ss),axis=-1)
    psi=(x*x+y*y+4*z*z+np.sum(B*B,axis=-1)-2+e*e)/4
    return np.concatenate((B,psi[...,None],(-2*psi)[...,None]),axis=-1)


def integer_surface(e,r,n):
    al,ze=np.meshgrid(2*np.pi*(np.arange(n)+.173)/n,2*np.pi*(np.arange(2*n)+.317)/(2*n),indexing='ij')
    u=-e/2+r*np.cos(al); v=r*np.sin(al)
    L=np.sqrt((1+np.sqrt(1-4*(u*u+v*v)))/2)
    return np.stack((np.sqrt(1+e)*(L*np.cos(ze)+(u*np.cos(ze)+v*np.sin(ze))/L),
                     np.sqrt(1-e)*(L*np.sin(ze)+(v*np.cos(ze)-u*np.sin(ze))/L),
                     v*np.cos(2*ze)-u*np.sin(2*ze)),axis=-1).reshape(-1,3)


def sheared_field(q,e,S=1.,lam=1.):
    x,y,z=np.moveaxis(np.asarray(q),-1,0)
    w=x+1j*y; wb=np.conj(w)
    K=wb*np.sqrt(1+e/(wb*wb)); Xi=w*K+np.pi/2-S
    bh=1j*np.exp(-1j*lam*z)*np.sin(Xi)/(2*K)
    X=np.real(np.exp(-1j*lam*z)*np.cos(Xi))
    psi=(np.sin(lam*z)**2+X*X)/2
    return np.stack((bh.real,bh.imag,X/lam,psi,-psi/(lam*lam)),axis=-1)


def sheared_surface(e,k,n,S=1.,lam=1.):
    al,ze=np.meshgrid(2*np.pi*(np.arange(n)+.173)/n,2*np.pi*(np.arange(2*n)+.317)/(2*n),indexing='ij')
    X=k*np.cos(al); Y=k*np.sin(al); nu=e/2*np.sin(2*ze)
    sig=S+np.arctan(np.tanh(nu)*Y/np.sqrt(1-Y*Y))-np.arcsin(X/np.sqrt(np.cosh(nu)**2-Y*Y))
    h=np.sqrt(4*sig*sig+e*e)
    return np.stack((np.sqrt((h-e)/2)*np.cos(ze),np.sqrt((h+e)/2)*np.sin(ze),-np.arcsin(Y)/lam),axis=-1).reshape(-1,3)


def derivative(fun,q,h):
    ans=[]
    for j in range(3):
        d=np.zeros(3); d[j]=h
        ans.append((-fun(q+2*d)+8*fun(q+d)-8*fun(q-d)+fun(q-2*d))/(12*h))
    return np.stack(ans,axis=-1)


def diagnose(fun,q,h):
    values=fun(q); B=values[:,:3]; jac=derivative(fun,q,h)
    J=np.stack((jac[:,2,1]-jac[:,1,2],jac[:,0,2]-jac[:,2,0],jac[:,1,0]-jac[:,0,1]),axis=-1)
    gp=jac[:,4,:]; gpsi=jac[:,3,:]
    gs=2*np.einsum('ni,nij->nj',B,jac[:,:3,:])
    AA=np.einsum('ni,ni->n',np.cross(B,gpsi),gs)
    CC=np.einsum('ni,ni->n',B,gs)
    fitted=np.dot(AA,CC)/np.dot(CC,CC)
    # Denominator fixed by A, not by a potentially huge fitted F.
    qs=np.linalg.norm(AA-fitted*CC)/np.linalg.norm(AA)
    force=np.cross(J,B)-gp
    rms=lambda a: float(np.sqrt(np.mean(np.sum(a*a,axis=-1))))
    return {'force_relative_rms':rms(force)/rms(gp),
            'divergence_max_abs':float(np.max(np.abs(np.trace(jac[:,:3,:],axis1=1,axis2=2)))),
            'tangency_relative_rms':float(np.linalg.norm(np.sum(B*gpsi,axis=-1))/np.linalg.norm(np.linalg.norm(B,axis=-1)*np.linalg.norm(gpsi,axis=-1))),
            'surface_flux_spread':float(np.ptp(values[:,3])),
            'qs_fit_relative_rms':float(qs),'fitted_F':float(fitted),
            'C_rms':float(np.sqrt(np.mean(CC*CC)))}


def run():
    rows=[]
    for family in ('integer','sheared'):
        for e in (0.,.1,.3,.6):
            for n in (16,32):
                for step in (1e-3,3e-4,1e-4):
                    if family=='integer':
                        radius=.15*(1-e); q=integer_surface(e,radius,n)
                        fun=lambda q:integer_field(q,e)
                    else:
                        radius=.1; q=sheared_surface(e,radius,n)
                        fun=lambda q:sheared_field(q,e)
                    row={'family':family,'epsilon':e,'radius_parameter':radius,'n':n,'difference_step':step}
                    row.update(diagnose(fun,q,step)); rows.append(row)
    # Controls verify differentiation and sign conventions, not existence.
    for r in rows:
        assert r['force_relative_rms']<1e-6, r
        assert r['tangency_relative_rms']<1e-6, r
        if r['epsilon']==0: assert r['qs_fit_relative_rms']<1e-6, r
        else: assert r['qs_fit_relative_rms']>1e-3, r
    return {'description':'Uniform sampling in explicit surface parameters; no area weighting. S=lambda=1 in sheared family.',
            'versions':{'numpy':np.__version__},'rows':rows}

if __name__=='__main__': print(json.dumps(run(),indent=2))
