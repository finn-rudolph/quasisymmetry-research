"""Numerical pilot on M13's archived harmonic fields, using a new torus fit.
Run through swarm/sw run X166. See pilot.md for definitions and limitations.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import argparse
import ctypes
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback

import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from source_tables import source as read_source

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "M13"
POL, TOR = 14, 72
BASE = (18, 144)

# name: source field, reference launch (M13 rho), NFP, metadata from M13.
CASES = {
    "QA0": ("neu_precise_QA_40x26_o0.18", 0.30, 2, "spec_B2b"),
    "B2": ("B2_end", 0.30, 2, "spec_B2b"),
    "W15": ("W15b_end", 0.15, 2, "spec_W15b"),
    "W075": ("W075_end", 0.075, 2, "spec_W075end"),
    "W0375": ("W0375_end", 0.0375, 2, "spec_W0375end"),
    "QH0": ("neu_precise_QH_48x24_o0.12", 0.125, 4, "spec_QW125"),
    "H1": ("QH_H1_end", 0.125, 4, "spec_QH_H1"),
    "QW": ("QW125_end", 0.125, 4, "spec_QW125"),
}


def library():
    # The shared object exists only while loading, within the lane.
    with tempfile.TemporaryDirectory(dir=HERE) as temp:
        obj = str(Path(temp) / "sources.so")
        subprocess.run(["gcc", "-O3", "-fPIC", "-shared", "-march=native", "-fopenmp",
                        "-fno-math-errno", str(HERE / "sources.c"), "-lm", "-o", obj], check=True)
        c = ctypes.CDLL(obj).evaluate
        a = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
        c.argtypes = [ctypes.c_int]*2 + [ctypes.c_double]*2 + [a]*5
        c.restype = None
        return c


def modes(helicity, nfp):
    return np.array([(m, n*nfp) for m in range(POL+1) for n in range(-TOR, TOR+1)
                     if (m or n>0) and (m*helicity!=n*nfp)])


class Field:
    def __init__(self, case, kernel, fine=False,tables=False):
        name, self.edge, self.nfp, meta = CASES[case]
        path = INPUT / (name + ".npz")
        source,weight,self.G,self.digest=read_source(path,tables)
        field_sources, field_weights = [], []
        for l in range(self.nfp):
            angle = 2*np.pi*l/self.nfp
            c, s = np.cos(angle), np.sin(angle)
            rotation = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.]])
            for sign in (1, -1):
                field_sources.append((source * [1, sign, sign]) @ rotation.T)
                field_weights.append(sign * weight)
        self.src = np.ascontiguousarray(np.vstack(field_sources))
        self.weight = np.concatenate(field_weights)
        self.kernel = kernel
        with open(INPUT / (meta + ".jsonl")) as f:
            record = json.loads(next(f))
        self.helicity = record["nhel"] * self.nfp
        self.modes = modes(self.helicity, self.nfp)
        self.guess, self.delta = record["axis"][0], record["DEL"]
        self.T = np.pi / self.nfp
        self.order, self.nphi = (24, 200) if fine else BASE  # panels per half-period
        self.tol = 4e-14 if fine else 5e-13
        self.axis, self.zratio, self.iota = self.find_axis()
        self.coarse = self.space(2*self.order+1)
        self.dense = self.space(4*self.order+3)
        y, weights = leggauss(14 if fine else 9)
        self.y = (y+1)/2
        self.weights = weights/2

    def evaluate(self, phi, R, Z):
        out = np.empty((R.size, 10))
        self.kernel(R.size, self.weight.size, phi, self.G, np.ascontiguousarray(R),
                    np.ascontiguousarray(Z), self.src, self.weight, out)
        if np.min(out[:,2]) < 0.1 or not np.all(np.isfinite(out)):
            raise ValueError("Loss of monotone geometric longitude")
        return out.T.reshape((10,)+R.shape)

    def rate(self, phi, x):
        # R,Z and both columns of their first variations at fixed geometric longitude.
        R, Z, a, b, c, d = x.reshape(6, -1)
        _, u, v, w, ur, vr, wr, uz, vz, wz = self.evaluate(phi, R, Z)
        h = R/v
        ar, az = (1-h*vr)/v, -h*vz/v
        m11, m12 = h*ur+ar*u, h*uz+az*u
        m21, m22 = h*wr+ar*w, h*wz+az*w
        return np.stack([h*u, h*w, m11*a+m12*c, m11*b+m12*d, m21*a+m22*c, m21*b+m22*d]).ravel()

    def flow(self, R, Z, grid=None):
        e, o = np.ones_like(R), np.zeros_like(R)
        y0 = np.stack([R, Z, e, o, o, e]).ravel()
        sol = solve_ivp(self.rate, (0, self.T), y0, method="DOP853", t_eval=grid,
                        rtol=self.tol, atol=self.tol*0.02)
        if not sol.success or sol.t[-1] != self.T:
            raise ValueError(sol.message)
        if grid is None:
            return sol.y[:, -1].reshape(6, -1)
        return sol.y.reshape(6, -1, len(grid))

    def find_axis(self):
        r = self.guess
        for _ in range(9):
            _, z, a, b, c, d = self.flow(np.array([r]), np.zeros(1))[:,0]
            if abs(z) < 9e-14:
                break
            r -= z/c
        if abs(z)>1e-12:
            raise ValueError("Axis failed")
        tan = np.sqrt(-b*c/(a*d))
        if np.sign(a*tan/b)<0:
            raise ValueError("Expected positive transform in principal branch")
        return r, -a*tan/b, np.arctan(tan)/self.T

    def space(self, size):
        # Stellarator-symmetric section R even in theta, Z odd.
        th = (2*np.pi/size)*np.arange(size)
        m = np.arange(1, self.order+1)
        C, S = np.cos(np.outer(th, m)), np.sin(np.outer(th, m))
        r, z = np.zeros((2, size, 2*self.order+2))
        r[:,0], r[:,1:self.order+1], z[:,self.order+1:-1] = 1, C, S
        rt, zt = np.zeros_like(r), np.zeros_like(z)
        rt[:,1:self.order+1], zt[:,self.order+1:-1] = -S*m, C*m
        return th, m, r, z, rt, zt

    def flux(self, p):
        th, _, r, z, rt, zt = self.dense
        R, Z, a, b = r@p, z@p, rt@p, zt@p
        area = Z*a-(R-self.axis)*b
        if np.min(area)<=0:
            raise ValueError("Not star-shaped")
        y = self.y[:,None]
        Bp = self.evaluate(0., self.axis+y*(R-self.axis), y*Z)[2]
        psi = self.weights @ np.mean(y*area*Bp, axis=1)
        edge = self.evaluate(0., R, Z)[2]
        derivative = (edge*a)@z/len(th)-(edge*b)@r/len(th)
        return psi, derivative

    def residual(self, p, space, launch=None, flux=None, flow=None):
        th, m, r, z, *_ = space
        if flow is None:
            flow = self.flow(r@p, z@p)
        R, Z, a, b, c, d = flow
        shift = np.outer(m, th+p[-1]*self.T)
        S, C = (2/len(th))*np.sin(shift), (2/len(th))*np.cos(shift)
        rr, zz = R-R.mean(), Z
        F = np.r_[S@rr, Z.mean(), C@zz]
        Jr, Jz = a[:,None]*r + b[:,None]*z, c[:,None]*r + d[:,None]*z
        J = np.vstack([S@Jr, Jz.mean(axis=0), C@Jz])
        J[:,-1] = self.T*np.r_[m*(C@rr), 0., -m*(S@zz)]
        if launch is not None:
            err, dp = r[0]@p - self.axis - launch*self.delta, r[0]
        else:
            psi, grad = self.flux(p)
            err, dp = (psi-flux)/np.sqrt(2*flux), grad/np.sqrt(2*flux)
        return np.r_[F, err], np.vstack([J, dp])

    def solve(self, launch=None, flux=None, prev=None):
        # Solve the symmetric half-return by Newton's method, truncating the
        # test functions to order "order". Re-evaluate the full defect later.
        if (launch is None) == (flux is None):
            raise ValueError("Provide exactly one radial constraint")
        if prev is None:
            length = launch*self.delta
            p = np.zeros(2*self.order+2)
            p[0], p[-1] = self.axis, self.iota
            p[1], p[self.order+1] = length, length*self.zratio
        else:
            p, ps0 = prev
            factor = np.sqrt(flux/ps0)
            degree = np.arange(1, self.order+1)
            p = p.copy()
            p[0] = self.axis+(p[0]-self.axis)*factor**2
            p[-1] = self.iota+(p[-1]-self.iota)*factor**2
            p[1:-1] *= factor**np.tile(degree, 2)
        for i in range(9):
            f, J = self.residual(p, self.coarse, launch=launch, flux=flux)
            if np.max(np.abs(f)) < max(1.5e-13, self.tol):
                break
            p -= np.linalg.solve(J, f)
        else:
            raise ValueError(f"Newton failed. Largest residual {np.max(np.abs(f))}")
        ps, _ = self.flux(p)
        return p, ps


    def on_axis(self):
        """Limit where target derivative is simply d/d phi_B on the closed axis."""
        phi = np.linspace(0., self.T, self.nphi+1)
        R, Z = self.flow(np.array([self.axis]), np.zeros(1), grid=phi)[:2,0]
        B = np.stack([self.evaluate(ph, R[i:i+1], Z[i:i+1])[:,0] for i,ph in enumerate(phi)], axis=1)
        _, x, y, w, xr, yr, wr, xz, yz, wz = B
        b2 = x*x+y*y+w*w
        u = x*xr+y*yr+w*wr
        v = x*(y+R*yr)-y*(x+R*(xr+wz))+w*R*yz
        h = x*xz+y*yz+w*wz
        dlog = self.G*(x*u+w*h+y*v/R)/b2**2
        weight = R/(self.G*y)  # d phi_B normalized by b^2
        weight[[0,-1]] *= 0.5
        return np.sqrt(np.average(dlog**2, weights=weight))

    def analyze(self, p, psi, winding=False, projections=False, strengths=False):
        """Re-evaluate midpoint parity, the section area and the target derivative."""
        th, _, r, z, rt, zt = self.dense
        iota = p[-1]
        phi = np.linspace(0., self.T, self.nphi+1)
        sol = self.flow(r@p, z@p, grid=phi)
        R, Z, a, b, c, d = sol
        drum, jac = self.residual(p, self.dense, flux=psi, flow=sol[:,:, -1])
        # All angular modes at midpoint, including those above the Newton truncation.
        u = np.fft.rfft(R[:,-1])/len(th)
        v = np.fft.rfft(Z[:,-1])/len(th)
        phase = np.exp(-1j*np.arange(len(u))*iota*self.T)
        parity = 4*np.sum(np.hypot((phase*u).imag, (phase*v).real))
        dp = np.linalg.solve(jac, np.eye(len(p))[-1]/np.sqrt(2*psi))
        area = self.evaluate(0., r@p, z@p)[2]*((z@dp)*(rt@p)-(r@dp)*(zt@p))
        Jerr = np.max(abs(area-1))
        Br = np.stack([self.evaluate(ph, R[:,i], Z[:,i]) for i,ph in enumerate(phi)], axis=2)
        pot, x, y, w, xr, yr, wr, xz, yz, wz = Br
        b2 = x**2+y**2+w**2
        strength = np.sqrt(b2)
        thetaR = a * (rt@p)[:,None] + b * (zt@p)[:,None]
        thetaZ = c * (rt@p)[:,None] + d * (zt@p)[:,None]
        dbR = (x*xr+y*yr+w*wr)/strength
        dbZ = (x*xz+y*yz+w*wz)/strength
        # Cylindrical curl-free and divergence equations determine partial_phi B.
        dbphi = (x*(y+R*yr)-y*(x+R*(xr+wz))+w*R*yz)/strength
        along = self.G*(x*dbR+w*dbZ+y*dbphi/R)/b2
        dbth = thetaR * dbR + thetaZ * dbZ
        dphith = (thetaR*x + thetaZ*w)/self.G
        Kb = along + (self.helicity-iota)*(dbth - along*dphith)
        phiB = phi[None,:]+pot/self.G
        thetaB = th[:,None]+iota*phiB
        weight = R * b2/(self.G*y)       # d phi_B / d phi along each line
        weight[:,[0,-1]] *= 0.5
        weight /= self.nphi*len(th)
        err = abs(np.sum(weight)-1)
        weight /= np.sum(weight)
        scale = np.sqrt(np.sum(weight/b2))
        U = -Kb/b2/scale
        E = np.sqrt(np.sum(weight*U**2))
        B00 = np.sum(weight*strength)
        # Simultaneous harmonic projection. The field is stellarator symmetric.
        # Compare direct K with a spectral derivative of inverse strength.
        tw = 1./strength
        tor = np.arange(-TOR,TOR+1)*self.nfp
        pol = np.arange(POL+1)
        fp = np.exp(1j*pol[:,None]*thetaB.ravel())
        ft = np.exp(-1j*phiB.ravel()[:,None]*tor)
        m, n = self.modes.T
        def harmonics(field):
            return ((fp*(weight*field).ravel()) @ ft)[m, n//self.nfp+TOR]
        sines = np.sqrt(2.)*harmonics(U).imag
        derivative = np.sqrt(2.)*(n-m*self.helicity)*harmonics(tw-np.sum(weight*tw)).real/scale
        spec_err = np.linalg.norm(sines-derivative)/E
        geometric = 2*harmonics(strength-B00).real/B00
        low = (m<=8)&(np.abs(n)<=self.nfp*5)
        low_u = (m<=8)&(np.abs(n)<=self.nfp*12)
        tail = 1-np.sum(np.square(sines))/E**2
        values = dict(psi=psi, launch=(r[0]@p-self.axis)/self.delta, iota=iota, E=E,
                      B00=B00, rmsB=np.linalg.norm(geometric), maxB=np.max(np.abs(geometric)),
                      parity=parity, Jerr=Jerr, weightErr=err, tail=tail,
                      specErr=spec_err, lowB=np.linalg.norm(geometric[low]),
                      lowU=np.linalg.norm(sines[low_u]), residual=np.max(np.abs(drum)), vector=sines.tolist())
        if strengths:
            # Full real spectrum of B/B00 - 1, ordered by m and n/nfp.
            pos=((fp*(weight*(strength-B00)).ravel())@ft).real/B00
            pos[0,TOR]=0.
            values["strengths"]=np.concatenate([pos[:0:-1,::-1],pos])
        if winding:
            # The real Fourier coefficients v_(1,n) include the target mode.
            # Reconstruct f_1 over one field period. The second target is a control.
            other = 0 if self.helicity else self.nfp
            f = ((fp[1]*(weight*(tw-np.sum(weight*tw))).ravel()) @ ft).real
            omega = np.linspace(0., 2*np.pi/self.nfp, 1025)
            loop = f @ np.exp(-1j*np.outer(tor, omega))
            increments = np.angle(loop[1:]*np.conj(loop[:-1]))
            plot_guard = np.min(abs(loop)) - .5*omega[1]*np.dot(abs(tor), abs(f))
            # The guard is only for the truncated trigonometric polynomial.
            values.update(H1=np.sqrt(2.)*np.linalg.norm(f)/scale,
                          winding=self.nfp*np.sum(increments)/(2*np.pi),
                          min_loop=plot_guard/scale, loop_arg_step=np.max(abs(increments)),
                          second_target=other,
                          second_E=np.sqrt(np.sum(weight*((along+(other-iota)*
                                     (dbth-along*dphith))/b2/scale)**2)))
        if projections:
            # True Boozer derivatives include the change of the starting label
            # theta_0=theta-iota*phi_B when varying psi at fixed angles.
            psR = a * (r@dp)[:,None] + b * (z@dp)[:,None]
            psZ = c * (r@dp)[:,None] + d * (z@dp)[:,None]
            dtheta = -(dbth-along*dphith)/b2/scale
            dpsi = -(psR*dbR+psZ*dbZ-along*(psR*x+psZ*w)/self.G)/b2/scale
            dpsi -= dp[-1]*phiB*dtheta
            def spectrum(field, odd):
                raw = (fp*(weight*field).ravel()) @ ft
                pos = -1j*raw.imag if odd else raw.real.astype(complex)
                return np.concatenate([np.conj(pos[:0:-1, ::-1]), pos])
            values["projection"] = dict(U=spectrum(U,True), dt=spectrum(dtheta,True),
                                        dp=spectrum(dpsi,False), shear=dp[-1],
                                        Yv=spectrum(-along/b2/scale,True), scale=scale)
            if strengths:
                # Derivative of the physical strength divided by the
                # central B00, not the derivative of a normalized strength.
                values["projection"]["Bp"]=spectrum(-dpsi*b2*scale/B00,False).real
        if not np.all(np.isfinite(sines)) or E<=0:
            raise ValueError("Nonfinite spectrum or unresolved target")
        return values


def pilot(kernel, case, fine, radii):
    field = Field(case, kernel, fine)
    p, psi = field.solve(launch=field.edge)
    result = dict(case=case, sha256=field.digest, fine=fine, order=field.order, E0=field.on_axis(),
                  nphi=field.nphi, tol=field.tol, psi=psi, iota=field.iota, axis=field.axis,
                  helicity=field.helicity, modes=field.modes.tolist(), rows=[])
    print(f"{case} {'fine' if fine else 'base'} M={field.order} nphi={field.nphi} "
          f"axis={field.axis:.11f} iota0={field.iota:.11f} edge flux/2pi={psi:.11g}", flush=True)
    for x in sorted(set(radii), reverse=True):
        if x==1:
            pair = p, psi
        else:
            pair = field.solve(flux=psi*x**2, prev=(p,psi))
        row = field.analyze(*pair)
        row["x"] = x
        result["rows"].append(row)
        print("x={x:.7f} launch={launch:.7f} iota={iota:.10f} B00={B00:.9g} E={E:.6g} "
              "rmsB={rmsB:.5g} parity={parity:.2g} Jerr={Jerr:.2g} "
              "weightErr={weightErr:.2g} tail={tail:.3g} specErr={specErr:.2g}".format(**row), flush=True)
    return result


def main():
    global POL, TOR, BASE
    parser = argparse.ArgumentParser()
    parser.add_argument("cases", nargs="+", choices=CASES)
    parser.add_argument("--fine", action="store_true")
    parser.add_argument("--preliminary", action="store_true", help="replay the smaller smoke test")
    parser.add_argument("--radii", type=float, nargs="+")
    parser.add_argument("--out")
    args = parser.parse_args()
    if args.preliminary:
        if args.fine:
            parser.error("Choose one resolution")
        POL, TOR, BASE = 10, 32, (16, 80)
    nodes = np.sqrt((leggauss(3)[0]+1)/2)
    # Three fitting radii. Five interleaved controls and two larger radii.
    x = args.radii if args.radii else [*nodes, 0.12, 0.5, 0.8, 0.9, 1., 1.1, 1.2]
    kernel = library()
    results = []
    for name in args.cases:
        results.append(pilot(kernel, name, args.fine, x))
    if args.out:
        path = HERE / args.out
        if path.parent != HERE or path.suffix != ".json":
            raise ValueError("JSON output must be in this lane")
        path.write_text(json.dumps(results, allow_nan=False)+"\n")
    print("DONE", len(results), "case(s)", len(x), "radii each")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
