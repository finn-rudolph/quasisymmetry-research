"""An illustrative float64 solve, independent of the Newton construction in proof.md.

Use physical azimuth t, a graph r=1+rho(s,t) in the reference disk of proof §1,
and a harmonic potential in the full interior. Freeze a right inverse at the circle
and iterate on projected Neumann and G residuals. The nonlinear evaluation uses the
ambient Hessian and the actual deformed boundary, without field-line coordinates.

SW_THREADS=1 swarm/sw run X141 swarm/X141/branch.py
"""
import argparse
import numpy as np


def radial_basis(a, m, n, terms):
    """Polynomials for sqrt(R) h, normalized to one at r=1.

    Expand the regular solution of (8)'s interior equation as
    r^m sum_k c_k r^(2k). 4k(m+k)c_k comes from the disk Laplacian.
    """
    b = a / (1 + np.sqrt(1 - a*a))
    c = np.ones((terms, len(m), len(n)))
    for k in range(1, terms):
        j = np.arange(1, k + 1)
        rhs = np.tensordot(j * b**(2*j), c[k-j], axes=1)
        c[k] = rhs * (n*n - .25)[None, :] / (k * (m[:, None]+k))
    c /= c.sum(axis=0)
    coeff = np.zeros((m[-1]+2*terms-1, len(m), len(n)))
    for k in range(terms):
        coeff[m+2*k, m] = c[k]
    return coeff


class Angles:
    """Projection uses midpoint quadrature on one parity cell. Tests can use new nodes."""
    def __init__(self, a, m, n, ns, nt, offset=.5, full=False):
        self.a = a
        self.d = np.sqrt(1 - a*a)
        self.b = a/(1+self.d)
        self.m, self.n = m, n
        self.s = (2 if full else 1)*np.pi * (np.arange(ns)+offset)/ns
        self.t = (2 if full else .5)*np.pi * (np.arange(nt)+offset)/nt
        self.C = np.cos(self.s[:, None]*m)
        self.Cs = -m*np.sin(self.s[:, None]*m)
        self.Css = -m*m*self.C
        self.Q = np.cos(n[:, None]*self.t)
        self.T = np.sin(n[:, None]*self.t)
        self.Tt = n[:, None]*self.Q
        self.Ttt = -n[:, None]**2*self.T
        self.Qc = -n[:, None]*self.T
        self.left = 2*self.C.T/ns
        self.left[0] *= .5
        self.right = 2*self.T.T/nt

    def graph(self, rho):
        return (1 + self.C@rho@self.Q,
                self.Cs@rho@self.Q, self.C@rho@self.Qc)

    def field(self, r, coef, basis):
        """Returns B and Hess chi in the orthonormal frame along (r,s,t)."""
        e = self.b*np.exp(1j*self.s[:, None])
        zeta = self.d*(1+r*e)/(1-r*e)
        wr = 2*self.d*e/(1-r*e)**2
        wrr = 4*self.d*e**2/(1-r*e)**3
        ws = 1j*r*wr
        wrs = 1j*(wr+r*wrr)
        wss = -r*wr-r*r*wrr
        R = zeta.real
        L = np.abs(wr)
        scale = (L, L*r, R)
        root = np.sqrt(R)
        powers = basis * coef[None, :, :]
        j = np.arange(len(powers))[:, None, None]

        def value(left, right, order=0):
            poly = left @ powers @ right
            for k in range(order):
                poly = j[1:len(poly)]*poly[1:]
            result = np.zeros_like(r)
            for term in poly[::-1]:
                result *= r
                result += term
            return result

        u = value(self.C, self.T)
        du = [value(self.C, self.T, 1), value(self.Cs, self.T), value(self.C, self.Tt)]
        ddu = [[value(self.C, self.T, 2), value(self.Cs, self.T, 1), value(self.C, self.Tt, 1)],
               [None, value(self.Css, self.T), value(self.Cs, self.Tt)],
               [None, None, value(self.C, self.Ttt)]]
        Ri = [wr.real, ws.real, 0.]
        wij = [[wrr, wrs, 0j], [0j, wss, 0j], [0j, 0j, 0j]]
        grad = [(du[i] - .5*u*Ri[i]/R)/root + (i == 2) for i in range(3)]
        B = np.stack([grad[i]/scale[i] for i in range(3)], axis=-1)
        BRZ = (B[..., 0]+1j*B[..., 1])*wr/L
        H = np.empty(r.shape+(3, 3))
        for i in range(3):
            for k in range(i, 3):
                d2 = (ddu[i][k] - .5*(du[i]*Ri[k]+du[k]*Ri[i]+u*wij[i][k].real)/R
                      + .75*u*Ri[i]*Ri[k]/R**2)/root
                # chi_ij = x_i^T Hess(chi) x_j + B . x_ij
                if k < 2:
                    dot = (BRZ.conj()*wij[i][k]).real
                elif i < 2:
                    dot = B[..., 2]*Ri[i]
                else:
                    dot = -BRZ.real*R
                H[..., i, k] = H[..., k, i] = (d2-dot)/(scale[i]*scale[k])
        return B, H, zeta, wr

    def residuals(self, coef, rho, basis):
        r, rs, rt = self.graph(rho)
        B, H, zeta, wr = self.field(r, coef, basis)
        L = np.abs(wr)
        normal = np.stack([np.ones_like(r), -rs/r, -L*rt/zeta.real], axis=-1)
        N = (B*normal).sum(axis=-1)
        G = 2*np.einsum("...i,...ij,...j->...", B, H, B)
        return (N*L, G, N/np.linalg.norm(normal, axis=-1),
                np.linalg.norm(B, axis=-1), H.trace(axis1=-1, axis2=-2))

    def killing(self, coef, basis):
        """Field-only bracket matrix in Cartesian coordinates on three inner tori."""
        rows = []
        for radius in (.25, .6, .9):
            r = np.full((len(self.s), len(self.t)), radius)
            B, H, zeta, wr = self.field(r, coef, basis)
            er = np.stack((np.cos(self.t), np.sin(self.t), 0*self.t), axis=-1)
            et = np.stack((-np.sin(self.t), np.cos(self.t), 0*self.t), axis=-1)
            ez = np.array([0., 0., 1.])
            x = zeta.real[..., None]*er+zeta.imag[..., None]*ez
            ca, sa = (wr/abs(wr)).real[..., None], (wr/abs(wr)).imag[..., None]
            U = np.stack((ca*er+sa*ez, -sa*er+ca*ez, np.broadcast_to(et, x.shape)), axis=-1)
            B = np.einsum("...ij,...j->...i", U, B)
            H = U @ H @ U.swapaxes(-1, -2)
            rot = [np.einsum("...ij,...j->...i", H, np.cross(ax, x))-np.cross(ax, B)
                   for ax in np.eye(3)]
            rows.append(np.concatenate((H, np.stack(rot, axis=-1)), axis=-1).reshape(-1, 6))
        sv = np.linalg.svd(np.vstack(rows), compute_uv=False)
        return sv[-1]/sv[0]


def reference_solver(grid, basis):
    """Frozen Jacobian. One amplitude per toroidal sine mode is left out of the solve."""
    a, d, m, n = grid.a, grid.d, grid.m, grid.n
    R = d*d/(1-a*np.cos(grid.s[:, None]))
    ca, sa = (R-1)/a, R/d*np.sin(grid.s[:, None])
    speed = a/d
    ur = np.tensordot(np.arange(len(basis)), basis, axes=1)
    inverses = []
    tangents = []
    for j, freq in enumerate(n):
        radial = grid.C*ur[:, j]
        tang = (radial-.5*speed*ca*grid.C)/np.sqrt(R)
        dg = -2/R**4.5*((ca*radial-sa*grid.Cs)/speed + (freq**2-.5)*grid.C)
        A = grid.left[:-1] @ dg
        u, s, vt = np.linalg.svd(A)
        inverses.append((vt[:-1].T/s) @ u.T)
        tangents.append(grid.left @ tang)
        if j == 0:
            seed = vt[-1]
            if seed[0] < 0:
                seed = -seed

    def solve(N, G):
        ng = grid.left@N@grid.right
        gg = grid.left[:-1]@G@grid.right
        c = np.column_stack([A@gg[:, j] for j, A in enumerate(inverses)])
        x = np.column_stack([A@c[:, j] for j, A in enumerate(tangents)])
        return c, (ng-x)/(speed**2*n)

    c = np.zeros((len(m), len(n)))
    c[:, 0] = seed
    rho = np.zeros_like(c)
    rho[:, 0] = -tangents[0]@seed/(speed**2*n[0])
    fixed_s = np.linspace(0, np.pi, 1025)
    norm = np.max(np.abs(np.cos(fixed_s[:, None]*m)@rho[:, 0]))
    return c/norm, rho/norm, solve


def run(a, amp, M, N, terms, steps):
    m, n = np.arange(M+1), np.arange(2, 2*N+1, 2)
    grid = Angles(a, m, n, 2*M+8, 2*N+6)
    basis = radial_basis(a, m, n, terms)
    c, rho, solve = reference_solver(grid, basis)
    c *= amp
    rho *= amp
    for _ in range(steps):
        T, G, *_ = grid.residuals(c, rho, basis)
        dc, dr = solve(T, G)
        c -= dc
        rho -= dr
    # New angles, more radial terms, and no projection for these checks.
    test = Angles(a, m, n, 4*M+21, 5*N+13, .317)
    check_basis = radial_basis(a, m, n, terms+10)
    _, G, neu, B, lap = test.residuals(c, rho, check_basis)
    defect = Angles(a, m, n, 37, 53, .43, full=True).killing(c, check_basis)
    vals = (np.max(np.abs(neu)), np.max(np.abs(G)), np.max(np.abs(lap)),
            B.min(), B.max(), defect, np.max(np.abs(test.graph(rho)[0]-1)))
    if not np.isfinite(vals).all():
        raise ArithmeticError("Non-finite branch")
    print(f"{a:.2f} {amp:.5f} {M:3d} {N:2d} "+" ".join(f"{v:.7e}" for v in vals), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=float, default=.2)
    parser.add_argument("--amp", type=float, default=.004)
    parser.add_argument("--terms", type=int, default=24)
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--sizes", type=int, nargs="+", default=[8, 2, 12, 4, 18, 6, 24, 8, 32, 10, 40, 12, 48, 14, 60, 18])
    args = parser.parse_args()
    if len(args.sizes) % 2:
        parser.error("sizes requires pairs M,N")
    print("float64. Harmonic radial terms", args.terms, "check", args.terms+10, "iterations", args.steps)
    print("a seed M N max|B.normal| max|G| max|div B| min|B| max|B| Killing_ratio max|rho|")
    for M, N in zip(args.sizes[::2], args.sizes[1::2]):
        run(args.a, args.amp, M, N, args.terms, args.steps)
