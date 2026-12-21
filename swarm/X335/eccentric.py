"""Second numerical reference calculation. See the derivation in numeric.md.

Cauchy evolution of the graph q=f(s,theta), g=f_s, where q is the Kepler
label and theta the eccentric angle. This evaluates the same rotational ODE
as meridian.py, through the Grad-Shafranov equation in a different chart.
"""
import sys
import time
import numpy as np
from scipy import fft
from scipy.integrate import solve_ivp
from meridian import (Reference, Surface, av, diff, dot, grid, kepler, maxabs,
                      rot)


class Eccentric(Reference):
    elongation = 1.
    e02 = 1/9
    use_shear = False

    def __init__(self, *args, ntheta=192, **kwargs):
        super().__init__(*args, **kwargs)
        self.ntheta = ntheta
        self.theta = grid(ntheta)
        self.C, self.S = np.cos(self.theta), np.sin(self.theta)

    def dt(self, x, order=1, modes=None):
        return diff(x[...,None], order, modes)[...,0]

    def fields(self, f, w):
        """Here f=q, w=g-1, L is the local part of Gamma_s including -2T.

        The nonzero angular modes of f and w are small at the join. Keep
        derivatives of q's mean out of the angular transform.
        """
        C, S = self.C, self.S
        K = self.elongation
        scale = np.longdouble(K) if K != 1 else K
        C0 = scale+1/scale
        e = np.sqrt(2*f/K)
        g = w+1
        r = 1+e*C
        R = r*r-2*f*K*S*S
        rq = C/(K*e)
        Rq = 2*r*rq-2*K*S*S
        b0 = r/R
        b1 = (rq-b0*Rq)/R
        B = S*(C*C-S*S)
        A = 2*C*S*S
        A0 = 1+(scale**-2-1)*S*S
        a = 2*f*K*(A0+A*e/r)
        b = K*((scale**-2-1)*C*S+e*B/r)
        c = K*(1+(scale**-2-1)*C*C-A*e/r)/(2*f)
        j = -b/f
        q = f-f.mean()
        # If supplied separately, take derivatives of the small displacement.
        if self.displacement is not None:
            q = self.displacement
        m, p, k = self.dt(q), self.dt(q, 2), self.dt(w)
        H = a-2*m*b+c*m*m
        T = g*g*g/H
        J = -C0*w-j*m-c*p
        L = (J*g*g-2*(b-c*m)*g*k)/H
        M = (b0*g).mean()
        den = M**3+(b0*T).mean()
        J0 = (C0*M**3-(b0*L+b1*g*g).mean())/den
        Bt = (r*T).mean()
        J1 = -Bt/den
        V = L+J0*T
        D = (r*V+rq*g*g).mean()
        Q = (r*T*(R+J1)).mean()
        G = V-D*g
        Az = T*(R+J1)-Q*g
        # Derivative in the G direction: df=g, dg=G.
        de = g/(K*e)
        dr = C*de
        dR = Rq*g
        drq = -rq*g/(2*f)
        dRq = 2*(dr*rq+r*drq)
        db0 = b1*g
        db1 = (drq-db0*Rq-b0*dRq-b1*dR)/R
        da = 2*g*K*(A0+A*e/r)+2*f*K*A*de/(r*r)
        db = K*B*de/(r*r)
        dc = (-K*A*de/(2*r*r)-c*g)/f
        dj = -(db+j*g)/f
        dm, dp, dk = k, self.dt(w, 2), self.dt(G)
        dH = da-2*m*db-2*dm*(b-c*m)+dc*m*m
        dT = (3*g*g*G-T*dH)/H
        dJ = -C0*G-dj*m-j*dm-dc*p-c*dp
        dL = (dJ*g*g+2*J*g*G-2*(db-dc*m-c*dm)*g*k
              -2*(b-c*m)*(G*k+g*dk)-L*dH)/H
        dM = (db0*g+b0*G).mean()
        dden = 3*M*M*dM+(db0*T+b0*dT).mean()
        dJ0 = (3*C0*M*M*dM-(db0*L+b0*dL+db1*g*g+2*b1*g*G).mean()-J0*dden)/den
        dBt = (dr*T+r*dT).mean()
        dJ1 = -(dBt+J1*dden)/den
        dV = dL+dJ0*T+J0*dT
        GD = (dr*V+r*dV+drq*g*g+2*rq*g*G).mean()
        GQ = ((dr*T+r*dT)*(R+J1)+r*T*(dR+dJ1)).mean()
        AD = GQ+D*Q
        if K != 1 or self.use_shear:
            # H_c keeps f fixed and changes only the time density.
            Theta = den/M**3
            h = (T-Bt*g)/(2*Theta)
            dT = 3*g*g*h/H
            dL = (-C0*h*g*g+2*J*g*h-2*(b-c*m)*(h*k+g*self.dt(h)))/H
            dM = (b0*h).mean()
            dden = 3*M*M*dM+(b0*dT).mean()
            dJ0 = (3*C0*M*M*dM-(b0*dL+2*b1*g*h).mean()-J0*dden)/den
            HD = (r*(dL+dJ0*T+J0*dT)+2*rq*g*h).mean()
            self.shear = h, HD, Bt/Theta
        return D, Q, GD, AD, G, Az, r, R, M

    def raw(self, s, y):
        f = y[:self.ntheta]
        w = y[self.ntheta:-2]
        self.displacement = f
        q = f+(self.elongation*self.e02/2+s)
        return self.fields(q, w)

    def velocities(self, s, raw):
        D, Q, GD, AD, G, A, *_ = raw
        F, Fp = self.profile(s)
        zeta = (Fp-GD)/AD
        return G+zeta*A, -F-zeta*Q, zeta

    def rhs(self, s, y):
        gs, beta, zeta = self.velocities(s, self.raw(s, y))
        dy = np.empty_like(y)
        dy[:self.ntheta] = y[self.ntheta:-2]
        dy[self.ntheta:-2] = self.dt(gs, 0, self.modes)
        dy[-2], dy[-1] = beta, np.exp(2*y[-2])*zeta
        return dy

    def solve(self, end, rtol=2.e-12, atol=1.e-16):
        self.end = end
        self.sol = solve_ivp(self.rhs, (self.start, end), np.zeros(2*self.ntheta+2),
                             method='DOP853', atol=atol, rtol=rtol,
                             max_step=self.delta/18, dense_output=True)
        if not self.sol.success:
            print("Graph integration failed", self.sol.message, self.sol.t[-1])
            sys.exit(3)
        return self

    def get(self, s):
        return self.at_time(s, self.t)

    def at_time(self, s, t):
        """Reconstruct X, T, T_t and the s derivatives in magnetic time.

        Derivatives X_s, T_s use the radial graph and angular quadratures,
        independently of the surface equations in magnetic time.
        """
        y = self.sol.sol(s)
        raw = self.raw(s, y)
        _,_,GD,AD,_,_,r,R,M = raw
        Kg = self.elongation
        gs,beta,zeta = self.velocities(s, raw)
        f = y[:self.ntheta]
        g = 1+y[self.ntheta:-2]
        gs = self.dt(gs, 0, self.modes)
        e = np.sqrt(self.e02+2*s/Kg+2*f/Kg)
        W = r*g
        Ws = self.C/(Kg*e)*g*g+r*gs
        Rs = (2*r*self.C/(Kg*e)-2*Kg*self.S**2)*g
        Ms = ((Ws-W*Rs/R)/R).mean()
        pt = W/(M*R)
        pst = (Ws-W*(Ms/M+Rs/R))/(M*R)
        even = np.stack((f, g-1, gs, W-1, Ws, pt-1, pst), axis=1)
        coeff = (2/self.ntheta)*fft.rfft(even, axis=0).real
        coeff[0] /= 2
        coeff[-1] /= 2
        ka = np.arange(1, len(coeff), dtype=float)
        coeff_int = coeff[1:, 3:]/ka[:,None]
        # Angle inversion and all angular primitives. Stellarator symmetry
        # makes the four primitive constants vanish at theta=0.
        th = np.asarray(t, dtype=float)
        for _ in range(7):
            K = th[...,None]*ka
            w = 1+np.cos(K) @ coeff[1:,3]
            dth = (th-t+np.sin(K) @ coeff_int[:,0])/w
            th = th-dth
            if maxabs(dth) < 6e-16:
                break
        K = th[...,None]*ka
        cosine, sine = np.cos(K), np.sin(K)
        c0 = coeff[0,:3]+cosine @ coeff[1:,:3]
        f, g, gs = np.moveaxis(c0, -1, 0)
        g = g+1
        m, k = np.moveaxis(-(sine*ka) @ coeff[1:,:2], -1, 0)
        p = -cosine @ (ka*ka*coeff[1:,0])
        _, ts, phase, ps = np.moveaxis(sine @ coeff_int, -1, 0)
        phase = phase+th
        C,S = np.cos(th), np.sin(th)
        e = np.sqrt(self.e02+2*s/Kg+2*f/Kg)
        m, p, k, g0 = m/Kg, p/Kg, k/Kg, g/Kg
        et, es, ett, est = m/e, g0/e, (p-m*m/(e*e))/e, (k-g0*m/(e*e))/e
        r, z = 1+e*C, -Kg*e*S
        rt, zt = et*C-e*S, Kg*(-et*S-e*C)
        rs, zs = es*C, -Kg*es*S
        rtt, ztt = (ett-e)*C-2*et*S, Kg*(-(ett-e)*S-2*et*C)
        rst, zst = est*C-es*S, Kg*(-est*S-es*C)
        R = r*r-z*z
        rho = np.sqrt(R)
        ht, hs = (r*rt-z*zt)/rho, (r*rs-z*zs)/rho
        htt = (rt*rt+r*rtt-zt*zt-z*ztt-ht*ht)/rho
        hst = (rs*rt+r*rst-zs*zt-z*zst-hs*ht)/rho
        W, Wt, Ws = r*g, rt*g+r*k*Kg, rs*g+r*gs
        pt = W/(M*R)
        ptt = (Wt-W*(2*ht/rho))/(M*R)
        pst = (Ws-W*(Ms/M+2*hs/rho))/(M*R)
        R0 = np.exp(1j*phase)
        def pack(A, B):
            V = R0*A
            return np.stack((V.real, V.imag, B), axis=-1)
        X = pack(rho, z)
        Xt = pack(ht+1j*rho*pt, zt)
        Xs = pack(hs+1j*rho*ps, zs)
        Xtt = pack(htt-rho*pt*pt+1j*(2*ht*pt+rho*ptt), ztt)
        Xst = pack(hst-rho*ps*pt+1j*(hs*pt+ht*ps+rho*pst), zst)
        T = Xt/W[...,None]
        Tt = (Xtt-T*Wt[...,None])/(W*W)[...,None]
        Xs = Xs-T*ts[...,None]
        Ts = (Xst-T*Ws[...,None])/W[...,None]-Tt*ts[...,None]
        res = Surface(T, rot(X), Tt, rot(T))
        res.X, res.Xs, res.Ts = X, Xs, Ts
        res.Tts = diff(Ts)
        res.GD, res.AD = np.array([[GD]]), np.array([[AD]])
        res.zeta, res.beta = np.array([[zeta]]), np.array([[beta]])
        res.b, res.p = np.exp(y[-2]), 1+y[-1]
        return res

    def residuals(self, points=(0., .01, .022)):
        for s in points:
            r = self.get(s)
            F,Fp = self.profile(s)
            err = r.Xs-r.G-r.zeta*r.A
            tang = dot(r.Tt,r.U)-dot(r.T,r.Ut)
            norm = dot(r.Tt,r.Xs)-dot(r.T,r.Ts)-r.beta*dot(r.T,r.T)-r.zeta
            det = dot(r.Xs,np.cross(r.T,r.U))
            print(f"{s: .5f} D-F={r.D.item()-F:+.3e} det={maxabs(det-1):.2e} "
                  f"tang={maxabs(tang):.2e} norm={maxabs(norm):.2e} "
                  f"err={maxabs(err):.2e} fft={maxabs(r.Ts-diff(r.Xs)):.2e}", flush=True)

    def summary(self, points=(0., .01, .022)):
        print(f"modes={self.modes} ntheta={self.ntheta} evaluations={self.sol.nfev}")
        for v in points:
            y = self.sol.sol(v)
            D,Q,GD,AD,G,A,r,R,M = self.raw(v, y)
            F,Fp = self.profile(v)
            zeta = (Fp-GD)/AD
            gs = G+zeta*A
            tail = fft.rfft(gs)[self.modes:]/self.ntheta
            c = fft.rfft(y[:self.ntheta])/self.ntheta
            print(f"{v:.5f} D-F={D-F:+.2e} AD={AD:.6f} zeta={zeta:+.10e} "
                  f"M={M:.10f} f1={c[1].real:.8e} f_tail={maxabs(c[self.modes-1:]):.1e} "
                  f"g'_tail={maxabs(tail):.1e}")
        print(flush=True)


class SpectralGraph(Eccentric):
    """Evolve small cosine coefficients instead of nodal values.

    DOP853 stores float64 coefficients, the angular operations use extended
    precision. No subtraction of large physical fields before mode extraction.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        pi = np.arccos(np.longdouble(-1))
        self.theta = (2*pi/self.ntheta)*np.arange(self.ntheta)
        self.t = (2*pi/self.n)*np.arange(self.n)
        self.C, self.S = np.cos(self.theta), np.sin(self.theta)

    def decode(self, y):
        c = np.array(y[:-2], dtype=np.longdouble).reshape(2, self.modes+1)
        fields = fft.irfft(c, n=self.ntheta, axis=-1)*self.ntheta
        return np.concatenate((fields.ravel(), y[-2:]))

    def rhs_coeff(self, s, y):
        q = self.rhs(s, self.decode(y))
        coeff = fft.rfft(q[:-2].reshape(2, self.ntheta), axis=-1).real/self.ntheta
        return np.concatenate((coeff[:,:self.modes+1].ravel(), q[-2:])).astype(float)

    def solve(self, end, rtol=2.e-13, atol=2.e-18):
        self.end = end
        self.sol = solve_ivp(self.rhs_coeff, (self.start, end), np.zeros(2*self.modes+4),
                             method='DOP853', atol=atol, rtol=rtol,
                             max_step=self.delta/24, dense_output=True)
        if not self.sol.success:
            print("Spectral graph integration failed", self.sol.message, self.sol.t[-1])
            sys.exit(3)
        dense = self.sol.sol
        self.sol.sol = lambda s: self.decode(dense(s))
        return self

if __name__ == "__main__":
    start = time.monotonic()
    for m in (40, 48, 56, 64):
        r = SpectralGraph(delta=1/72, a=3, c=3*18**4, n=192, modes=m).solve(.02464)
        r.summary()
        r.residuals()
    print(f"Completed in {time.monotonic()-start:.1f} s")
