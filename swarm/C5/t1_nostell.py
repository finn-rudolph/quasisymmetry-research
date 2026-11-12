"""QS test of the two families of arXiv:2610.07304 (refs/equilibria_without_stellarator_symmetry.tex).
Cartesian fields; surfaces found by root-finding psi along rays from the axis."""
import numpy as np, jax, jax.numpy as jnp
from scipy.optimize import brentq
from qsdiag import make_diag, force_residual, qs_surface_metrics
jax.config.update("jax_enable_x64", True)

def fam1(eps, tau):
    a, b, Om2 = np.sqrt(1 + eps), np.sqrt(1 - eps), 1 - tau**2
    def B(x):
        s = x[0]**2 / a**2 + x[1]**2 / b**2
        F = jnp.sqrt(1 - (1 - s)**2 - 4 * x[2]**2 - 4 * tau * s * x[2])
        return jnp.array([((2*x[2] + tau*s)*x[0] - a*F*x[1]/b)/s, ((2*x[2] + tau*s)*x[1] + b*F*x[0]/a)/s,
                          1 - s - 2*tau*x[2]])
    def psi(x):
        Q = Om2/2*(x[0]**2 + x[1]**2 + 4*x[2]**2) + 2*tau*x[2]
        Bv = B(x)
        return Om2/2*(Q + 0.5*jnp.dot(Bv, Bv) - 1 + tau**2/(2*Om2) + Om2*eps**2/2)
    Om = np.sqrt(Om2); g = np.arcsin(tau); zc = -tau/(2*Om2)
    Ax = np.sqrt((1+eps)*(1-Om2*eps))/Om; Ay = np.sqrt((1-eps)*(1+Om2*eps))/Om
    axis = lambda z: np.array([Ax*np.cos(z), Ay*np.sin(z), zc + eps/2*np.sin(2*z + g)])
    return B, psi, axis, -2.0/Om2

def fam2(eps, S, lam, tau):
    def parts(x):
        om = x[0] + 1j*x[1]; ob = x[0] - 1j*x[1]
        K = ob*jnp.sqrt(1 + eps/ob**2)
        Xi = om*K + np.pi/2 - S + 1j*tau
        W = 1j*jnp.sin(Xi)/(2*K)
        return W, Xi
    def B(x):
        W, Xi = parts(x)
        h = jnp.exp(-1j*lam*x[2])*W
        return jnp.array([jnp.real(h), jnp.imag(h), jnp.real(jnp.exp(-1j*lam*x[2])*jnp.cos(Xi))/lam])
    def psi(x):
        Bz = B(x)[2]
        return 0.5*(jnp.sin(lam*x[2])**2 + lam**2*Bz**2)
    h = np.sqrt(4*S**2 + eps**2); ac, bc = np.sqrt((h-eps)/2), np.sqrt((h+eps)/2)
    axis = lambda z: np.array([ac*np.cos(z), bc*np.sin(z), 0.0])
    return B, psi, axis, -1.0/lam**2

def surface(psi, axis, psi0, nth=16, nz=40, rmax=0.6):
    psij = jax.jit(psi); pts = []
    for z in (np.arange(nz) + 0.21)*2*np.pi/nz:
        x0 = axis(z); er = np.array([x0[0], x0[1], 0.0]); er /= np.linalg.norm(er); ez = np.array([0, 0, 1.0])
        for th in (np.arange(nth) + 0.37)*2*np.pi/nth:
            d = np.cos(th)*er + np.sin(th)*ez
            f = lambda r: float(psij(jnp.asarray(x0 + r*d))) - psi0
            r1 = 1e-3
            while r1 < rmax and not (f(r1) > 0): r1 *= 1.3
            if r1 >= rmax or not np.isfinite(f(r1)): return None
            pts.append(x0 + brentq(f, 0.0, r1, xtol=1e-15)*d)
    return np.asarray(pts)

def run(name, B, psi, axis, dp, psi0):
    pts = surface(psi, axis, psi0)
    if pts is None: print(name, "surface not found"); return
    d = make_diag(B, psi)(jnp.asarray(pts)); m = qs_surface_metrics(d)
    print(f"{name} psi={psi0}: div={float(jnp.max(jnp.abs(d['div']))):.1e} force={force_residual(d, dp):.1e} "
          f"Bvar={m['Bvar']:.3f} two-term={m['two_term']:.3e} current={m['current']:.3e} triple={m['triple']:.3e}", flush=True)

if __name__ == "__main__":
    for eps, tau in [(0.3, 0.0), (0.3, 0.3), (0.1, 0.5), (0.5, -0.4), (0.02, 0.3), (0.3, 0.8)]:
        for psi0 in (0.002, 0.01):
            run(f"fam1 eps={eps} tau0={tau}", *fam1(eps, tau), psi0)
    for eps, S, lam, tau in [(1.2, 1.4, 1.6, 0.0), (1.2, 1.4, 1.6, 0.4), (1.2, 1.4, 1.6, -0.4), (0.3, 1.0, 1.0, 0.7), (0.05, 1.2, 0.7, 0.3), (0.3, 1.0, 1.0, 2.0)]:
        for psi0 in (0.005, 0.05):
            run(f"fam2 eps={eps} S={S} lam={lam} tau1={tau}", *fam2(eps, S, lam, tau), psi0)
