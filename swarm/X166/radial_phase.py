"""Algebraic, frozen-operator and ODE comparisons for radial_phase.md."""
from __future__ import annotations

import argparse
import sys
import traceback

import numpy as np
from math import cos,sin
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

from mirror import build

ETA=.4
S0=.5
W=np.sqrt(5.)
D=12.
H=.04
BAND=(.15,.85)


def amplitude(x,twist):
    if twist:
        return x*(1+1j*D*x)**2,1.+4j*D*x-3*D*D*x*x
    return x*(1+D*D*x*x),1.+3*D*D*x*x


def analytic(q,turns,nleg,twist):
    # Sine substitution also resolves the square root in the first moment.
    z,weights=roots_legendre(nleg)
    d=np.arccos(1-2*q)
    t=d*np.sin(.5*np.pi*z)
    y=1.-H+2*H*q
    b=1.-H*np.cos(t)
    r=(ETA/W)*np.sqrt(1.-b/y)/b
    p=(1./b-.5/y)*np.cos(t/W)/b**2
    a=weights*p*(.5*np.pi*d*np.cos(.5*np.pi*z))
    U,M,V=a.sum(),a@r,a@(r*r)
    c=1j*np.exp(1j*d/W)*ETA**2/(2*W**3)
    if twist:
        first=U-D**2*V
        height=2*D*M
    else:
        first=U+D**2*V
        height=0.
    Q=abs(c)**2*(first**2+(2*turns+1)*(4*turns+1)*height**2/3.)
    events=c*(first*(np.arange(2*turns)%2==0)+1j*height*np.arange(1,2*turns+1))
    return Q,events


def calc(twist,turns,nq,nb):
    # Interpolation in sqrt s is exact to rounding on these 7 nodes.
    s=(np.sqrt(S0)-.08*np.cos(np.arange(7)*np.pi/6))**2
    tables=[]
    for node in s:
        g=amplitude(node-S0,twist)[0]
        tables.append({(0,0):1.,(-1,0):-.5*H,(1,0):-.5*H,
                       (0,-1):.5*g,(0,1):.5*np.conj(g)})
    op=build(s,tables,np.full(7,W),0,S0,ETA,1.,turns,BAND,nq,nb,2.e-12)
    cost=op.cost_gradient()[0]
    z,v=roots_legendre(nq)
    q=.5*sum(BAND)+.5*(BAND[1]-BAND[0])*z
    val=.5*sum(w*analytic(p,turns,nb,twist)[0] for p,w in zip(q,v,strict=True))
    rel=abs(cost/val-1.)
    print("twist",twist,"n",turns,"D formula, operator",np.sqrt(val),np.sqrt(cost),
          "squared rel error",rel,"s range",op.checks["s_range"],flush=True)
    if rel>1.e-8:
        raise ValueError("Operator and analytic formula disagree")
    return np.sqrt(val)


def direct(twist,turns,eps,rtol):
    event_rows=[]
    pred_rows=[]
    max_e=0.
    for q in [.195,.5,.805]:
        d=np.arccos(1-2*q)
        y=1-H+2*H*q
        period=4*np.pi/(W*np.sqrt(2*H))
        expected=analytic(q,turns,160,twist)[1]
        def rhs(tau,x):
            s,t,phi,xi=x
            g,p=amplitude(s-S0,twist)
            u=complex(cos(phi),sin(phi))
            z=g*u
            B=1.-H*cos(t)+eps*z.real
            Bt=H*sin(t)
            Bs=eps*(p*u).real
            Bp=-eps*z.imag
            A=ETA*(xi*xi/B+.5/y)
            return [-A*Bt,W*xi*B+A*Bs,xi*B,-.5*B*(W*Bt+Bp)/y]
        def mirror(tau,x):
            return x[3]
        mirror.terminal=1+2*turns
        for j in range(6):
            phi=2*np.pi*(j+.277)/6
            sol=solve_ivp(rhs,(0.,turns*3*period),[S0,-d,phi,0.],events=mirror,method="DOP853",
                          rtol=rtol,atol=.01*rtol,max_step=period/30.)
            if not sol.success or len(sol.t_events[0])!=1+2*turns:
                raise ValueError("Missing direct mirror event")
            events=sol.y_events[0][1:]
            if np.max(abs(sol.y[0]-S0))>.09 or np.max(abs(sol.y[1]))>=np.pi:
                raise ValueError("Out of test domain")
            s,t,v,w=events.T
            strength=1.-H*np.cos(t)+eps*(amplitude(s-S0,twist)[0]*np.exp(1j*v)).real
            max_e=max(max_e,float(np.max(abs(strength/y-1.))))
            event_rows.append((s-S0)/eps)
            pred_rows.append(2*np.real(np.exp(1j*phi)*expected))
    norm=np.linalg.norm
    rel=norm(np.subtract(event_rows,pred_rows))/norm(pred_rows)
    print("twist",twist,"turns",turns,"eps",eps,"signed discrepancy",rel,
          "max mirror energy residual",max_e,flush=True)
    return rel


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--fine",action="store_true")
    a=p.parse_args()
    nq,nb,rtol=(96,256,3.e-13) if a.fine else (48,128,3.e-12)
    print("width",ETA,"w",W,"D",D,"h",H,"nq,nb,rtol",nq,nb,rtol)
    for n in [1,32]:
        x,y=[calc(tag,n,nq,nb) for tag in (False,True)]
        print("ratio",n,y/x)
    for twist in [False,True]:
        errors=[direct(twist,4,eps,rtol) for eps in [.001,.000125]]
        if not errors[-1]<errors[0] or errors[-1]>.05:
            raise ValueError("Check signed responses")
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
