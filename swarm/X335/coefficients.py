"""Ordinary Taylor matching of the *printed recursion* in quartic.md.

No continuation in delta, equilibrium solve or small-amplitude fit
is used to obtain these coefficients. The last comparison constructs
a separate finite-parameter solution using the radial graph and Collar.
Use coefficients.md for the commands, conventions and limitations.
"""
import argparse
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy import fft
from scipy.linalg import lu_factor, lu_solve
from meridian import av, diff, dot, grid, kepler, maxabs, rot, Surface
from power import Series, RotSurface, Increment
from rot_coefficients import TaylorReference
from volume import Panels, Variation, shift


def interpolate(a, v, degree, orders=0):
    """From exterior Chebyshev points on [0,1] to radial Gauss points.

    Truncate in v to the known upper degree, independently at each
    epsilon order. Return the v derivatives divided by factorial.
    """
    shape = a.shape
    n = len(a)
    out = np.empty((orders+1,n,len(v))+shape[2:],dtype=float)
    for j in range(n):
        co = fft.dct(a[j,::-1].reshape(shape[1],-1),type=1,axis=0)/(shape[1]-1)
        co[0] /= 2
        co[-1] /= 2
        co = np.array(co[:degree+j+1],float)
        for k in range(orders+1):
            values = cheb.chebvander(2*v-1,len(co)-1)@co
            out[k,j] = values.reshape(out[k,j].shape)
            co = cheb.chebder(co,axis=0)*(2/(k+1))
    return out


class Expansion:
    def __init__(self, degree=5, nt=128, kt=48, na=18, panels=6, order=11,
                 ratio=1.69, periods=6, amplitude=64, batch=4, stronger=False,
                 precision=False, inner_order=23, offset=False):
        if offset:
            if stronger:
                raise ValueError("Choose only one family")
            periods,amplitude = 4,96
        self.nt,self.kt,self.na = nt,kt,na
        self.degree,self.P,self.A,self.batch = degree,periods,amplitude,batch
        if degree+1 >= na//2:
            raise ValueError("Increase the angular mesh")
        self.r = r = Panels(1.,panels,order,ratio)
        self.v = r.s[:,None,None,None]
        self.alpha = grid(na)[None,:,None,None]
        self.k = np.arange(na//2+1)[None,:,None,None]
        self.nr = len(self.v)
        par = dict(a=72,c=48000,kappa=-.2) if stronger else {}
        print(f"degree={degree} n_t={nt} kt={kt} n_alpha={na} m={periods} A_b={amplitude}")
        print(f"panels={panels} order={order} ratio={ratio} v_min={r.bounds[0]:.6g}",flush=True)
        self.ref = ref = TaylorReference(degree+5,nt,kt,panels=6,order=inner_order,
                                        precision=precision,offset=offset,**par).match()
        self.d,self.zeta0,self.nu = ref.d,ref.leading,ref.nu
        self.F = ref.c*ref.d**(2+ref.nu)
        self.ranges = [(i,min(i+batch,self.nr)) for i in range(0,self.nr,batch)]
        self.reference()
        self.linear()
        # Two extra zeros for extraction of the scalar numerator.
        self.U = np.zeros((degree+3,self.nr,na,1,1))
        self.H = np.zeros_like(self.U)
        self.Z = np.zeros(self.U.shape[:3]+(nt,3))
        self.Zv = np.zeros_like(self.Z)
        self.lead()

    def reference(self):
        r,i = self.ref, self.ref.i0
        n = self.degree+3
        X = Series(r.X[:n,i:])
        Q = r.Q[:n,i:].copy()
        Z = r.zeta[r.nu:r.nu+n,i:].copy()
        # The lower zeta coefficients vanish exactly. Its leading one
        # and Q_0 are independent of v. Use the ball-checked constants.
        Z[0] = self.zeta0
        Q[0] = 2.883071472136271 if r.offset else 1.9986098216106182
        S = RotSurface(X)
        P = self.d*S.A*Series(Z)
        self.Pvalues = P.a
        self.Xr = interpolate(X.a,self.r.s,0)[0]
        self.Pr,self.Pv = interpolate(P.a,self.r.s,r.nu,1)
        self.Qr = interpolate(Q,self.r.s,0,1+n//2)
        self.Zr = interpolate(Z,self.r.s,r.nu,1+n//2)

    def da(self,x):
        f = fft.rfft(x,axis=1)
        f[:,-1] = 0
        return fft.irfft(f*(1j*self.P*self.k),self.na,axis=1)

    def row(self,y):
        return av(dot(self.D0,y)+dot(self.D1,self.da(y)))

    def column(self,u):
        return self.C0*u+self.C1*self.da(u)

    def linear(self):
        X,T,Tt,G,Gt,Gtt = (x[None,None,...] for x in
                            kepler(0.,grid(self.nt),self.ref.K,self.ref.e02))
        s = Surface(T,rot(X),Tt,rot(T))
        r0,r1,_,_ = s.rows()
        self.D0,self.D1 = -diff(r0)-rot(r1), r1
        Ag = Variation(s,Gt,rot(G),Gtt,rot(Gt),True).A
        A = s.A
        At = diff(A)
        Ga = Variation(s,At,rot(A),diff(At),rot(At),True).G
        Ua = Variation(s,0*T,A,0*Tt,At,True).G
        w,j = shift(s.l,s.m,s.o,s.eta1,s.eta2,-s.Q,1.)
        self.C0 = self.d**2*self.zeta0*(Ga-Ag)
        self.C1 = self.d**2*self.zeta0*(Ua+T*w+rot(X)*j)
        rho = av(dot(self.D0,self.C0)).item()
        sig = -av(dot(self.D1,self.C1)).item()
        scale = -self.d**2*self.zeta0
        error = max(abs(rho/scale+4.048330077175816),
                    abs(sig/scale-4.166270539684403))
        if self.ref.offset:
            error = max(abs(rho/scale+6.279801516595499),
                        abs(sig/scale-7.111819650531635))
        print(f"Seed ZD={rho/scale:.10g} r2={sig/scale:.10g} error={error:.3e}")
        if error > 3.e-4 or sig+rho <= 0:
            print("Insufficient magnetic time resolution at the seed")
            sys.exit(3)
        F,V = self.F,self.r.V
        self.omega = rho+sig*(self.P*np.arange(self.na//2+1))**2
        self.rate = np.sqrt(self.omega[1]/F)
        # Discrete Green operator: h=U_v, U=integral h.
        # F(v^4 h + 4v^3 U) - omega integral U = g + integral L f.
        self.solvers = []
        for k,omega in enumerate(self.omega):
            A = F*(np.diag(self.r.s**4)+4*self.r.s[:,None]**3*V)-omega*(V@V)
            if k:
                A = np.block([[A,F*np.ones((len(A),1))],
                              [self.r.last[None,:],np.zeros((1,1))]])
            self.solvers.append(lu_factor(A))

    def lead(self):
        v,L = self.v,self.rate
        a = self.A*self.d**2
        q = a*np.exp(L*(1-1/v))*np.cos(self.alpha)
        self.U[0] = q/v**3
        self.H[0] = self.U[0]*(L-3*v)/v**2
        self.Z[0] = self.column(q*(1/(L*v)+1/L**2))
        h,_,_ = self.scalar(0,self.U[0]*0)
        print(f"lambda_m={L:.12g}, Green lead check max |h-h0|={maxabs(h-self.H[0]):.3e}",
              flush=True)

    def scalar(self,j,rhs):
        b = fft.rfft(rhs,axis=1).real[:,:,0,0]
        out = np.zeros_like(b)
        intrinsic = maxabs(b[:,j+2:])/self.na if j+2 < b.shape[1] else 0
        jump = 0
        for k in range(j+2):
            B = b[:,k]
            if k:
                end = self.na*self.A*self.d**2/2 if j==0 else 0.
                x = lu_solve(self.solvers[k],np.r_[B,end])
                jump = max(jump,abs(x[-1])/self.na)
                out[:,k] = x[:-1]
            else:
                out[:,k] = lu_solve(self.solvers[k],B)
        return fft.irfft(out,self.na,axis=1)[:,:,None,None],intrinsic,jump


    def source(self,j,lo,hi):
        """Scaled equation (2). Extract only the required degrees."""
        n = j+3
        part = slice(lo,hi)
        def take(a):
            return Series(a[:n,part])
        # Future coefficients in these arrays are zero by construction.
        U,H,Z = map(take,(self.U,self.H,self.Z))
        v = self.v[part]
        P,Pv = take(self.Pr),take(self.Pv)
        def change(profile):
            raw = take(profile[0])
            change = U*0.
            for k in range(1+(n-1)//2,0,-1):
                change = U*(take(profile[k])+change.shift(2))
            return raw, change, raw+change.shift(2)
        q,dq,qs = change(self.Qr)
        z,dz,zs = change(self.Zr)
        vel = 1+H.shift(2)
        Fs = self.F*(v+U.shift(2))**4
        bs = -Fs.shift(2)-zs*qs
        a = self.d*U.da(self.P)
        y = P*U+Z.shift()
        S = RotSurface(take(self.Xr))
        nu = self.nu
        V = Increment(S,y,self.P,power=nu+3)
        # gamma = gamma_0 + epsilon**(nu+2) g
        gamma1,gamma2 = S.eta1+(z*S.xi1).shift(nu), S.eta2+(z*S.xi2).shift(nu)
        f1 = V.deta1.shift()+(dz+zs*H)*S.xi1+(zs*vel*V.dxi1).shift(nu+1)
        f2 = V.deta2.shift()+(dz+zs*H)*S.xi2+(zs*vel*V.dxi2).shift(nu+1)
        g1,g2 = f1,f2
        for _ in range(1+(j+1)//(nu+3)):
            w1,w2 = V.correction(gamma1+g1.shift(nu+2),gamma2+g2.shift(nu+2),bs,zs)
            g1,g2 = f1+(a*w1).shift(), f2+(a*w2).shift()
        b1,b2 = gamma1+g1.shift(nu+2), gamma2+g2.shift(nu+2)
        dx = (V.dN+V.T*b1+V.U*b2).shift()+S.T*g1+S.U*g2
        var = (V.v1*b2-V.v2*b1).av()
        f = self.d*dx-Pv*U-P*H
        g = V.dD.shift()-(Fs*vel-self.F*v**4)+zs*((V.dQ.shift(nu+1)-dq)*vel-(a*var).shift())
        return f.a[j+1],g.a[j+2]

    def match(self):
        start = time.monotonic()
        print("j    max U       max h       max Z       g tail     mean jump   seconds",flush=True)
        for j in range(self.degree+1):
            tail = jump = 0.
            if j:
                f,g = np.empty_like(self.Z[j]),np.empty_like(self.U[j])
                for lo,hi in self.ranges:
                    f[lo:hi],g[lo:hi] = self.source(j,lo,hi)
                # Reflection and the proved finite support in alpha.
                f = diff(f,0,self.kt)
                f = .5*(f+np.roll(f[:,::-1,::-1],(1,1),axis=(1,2))*np.array([1.,-1.,-1.]))
                modes = fft.rfft(f,axis=1)
                modes[:,j+2:] = 0.
                f = fft.irfft(modes,self.na,axis=1)
                self.H[j],tail,jump = self.scalar(j,g+self.r.integral(self.row(f)))
                self.U[j] = self.r.integral(self.H[j])
                self.Zv[j] = self.column(self.U[j])+f
                self.Z[j] = self.r.integral(self.Zv[j])
            if not np.all(np.isfinite(self.Z[j])):
                print("Coefficient calculation failed")
                sys.exit(3)
            print(f"{j:2d} {maxabs(self.U[j]):.5e} {maxabs(self.H[j]):.5e} "
                  f"{maxabs(self.Z[j]):.5e} {tail:.3e} {jump:.3e} "
                  f"{time.monotonic()-start:6.1f}",flush=True)
        return self

    def compare(self,eps,its=84):
        from elongated import ShearGraph
        from volume import Collar
        r = self.ref
        delta = self.d*eps
        if r.offset:
            from offset import OffsetGraph
            ref = OffsetGraph(delta=delta,a=r.a,c=r.c,n=self.nt,
                              ntheta=256,modes=64).solve(delta*1.12)
        else:
            ref = ShearGraph(delta=delta,a=r.a,c=r.c,quadratic=r.kappa,n=self.nt,
                             power=4,ntheta=224,modes=56).solve(delta*1.12)
        m = Collar(ref,end=delta,periods=self.P,na=self.na,ka=self.degree+1,kt=self.kt,
                   panels=self.r.panels,deg=self.r.deg,ratio=self.r.bounds[1]/self.r.bounds[0])
        m.solve(self.A*delta**3,its=its,relax=.66,verbose=its)
        if m.last_change > eps**2*1e-6 or maxabs(m.rad.s/delta-self.r.s)>2e-14:
            print("Finite-parameter comparison did not converge on matching grid")
            sys.exit(3)
        exact = [m.rad.integral(m.h)/delta/eps**2,m.h/eps**2,m.z/eps**(4+r.nu)]
        print(f"Finite-parameter comparison at epsilon={eps}, delta={delta:.10f}")
        print("j    max dU       max dh       max dZ       physical max |ds|")
        for j in range(self.degree+1):
            a,b,c = (maxabs(Series(series[:j+1]).value(eps)-target)
                     for series,target in zip((self.U,self.H,self.Z),exact))
            print(f"{j:2d} {a:.6e} {b:.6e} {c:.6e} {a*eps**2*delta:.6e}",flush=True)
        return a,b,c


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--degree",type=int,default=5)
    p.add_argument("--nt",type=int,default=128)
    p.add_argument("--kt",type=int,default=48)
    p.add_argument("--panels",type=int,default=6)
    p.add_argument("--order",type=int,default=11)
    p.add_argument("--ratio",type=float,default=1.69)
    p.add_argument("--na",type=int,default=18)
    p.add_argument("--batch",type=int,default=4)
    p.add_argument("--inner-order",type=int,default=23)
    p.add_argument("--eps",type=float,nargs="*",default=[.125])
    p.add_argument("--precision",action="store_true")
    p.add_argument("--stronger",action="store_true")
    p.add_argument("--offset",action="store_true")
    args = vars(p.parse_args())
    eps = args.pop('eps')
    start = time.monotonic()
    t = Expansion(**args).match()
    for e in eps:
        err = t.compare(e)
        if not np.all(np.isfinite(err)):
            print("Nonfinite comparison")
            sys.exit(3)
    print(f"Completed in {time.monotonic()-start:.1f} s")

