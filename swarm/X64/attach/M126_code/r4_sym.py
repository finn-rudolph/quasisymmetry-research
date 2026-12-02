"""
(R4) test on the stellarator-symmetric slice.  At a symmetry point of a stellarator-symmetric germ (half-turn about
e_1(0)):  K real, g imaginary, Q imaginary, Q' real, J = Im(Qb Q'') = 0, and h, w are even in G: omG = lFG = 0.
Unknowns: y = (k, gamma, beta, rho; hF, hFF, omF, lFF, lGG),  K = k, g = i gamma, Q = i beta, Q' = rho.
Xi4(s) is then even in s, so only Phi_2, Phi_4, ... are conditions.
Square system: Phi_2 = ... = Phi_16 = 0 and the normalisation m = sigma (sigma = +-1), where
    m = rho + 2 beta (gamma - 2 k beta)/k     vanishes exactly on the Killing symmetric jets (Q' = 2 i tau Q)
and scales like 1/length^2, so the normalisation fixes the scale and excludes the Killing jets.
A solution of a genuine level-<=4 germ must also satisfy Phi_18 = Phi_20 = ... = 0.
usage: python3 code/r4_sym.py seed nstarts [real|complex] [sigma]
"""
import sys, time, os
import numpy as np
from r4_test import load
from r4_fast import Phi_b

M = 8
NTOP = 2 * M + 6          # compute Phi up to order 22


def to_x(Y):
    """Y: (Bt, 9) -> (Bt, 16)"""
    Bt = Y.shape[0]
    X = np.zeros((Bt, 16), dtype=complex)
    k, ga, be, rho = Y[:, 0], Y[:, 1], Y[:, 2], Y[:, 3]
    X[:, 0] = k; X[:, 1] = k; X[:, 2] = 1j * ga; X[:, 3] = -1j * ga
    X[:, 4] = 1j * be; X[:, 5] = -1j * be; X[:, 6] = rho; X[:, 7] = rho; X[:, 8] = 0
    X[:, 9] = Y[:, 4]; X[:, 10] = Y[:, 5]; X[:, 11] = Y[:, 6]; X[:, 12] = 0
    X[:, 13] = Y[:, 7]; X[:, 14] = 0; X[:, 15] = Y[:, 8]
    return X


def mfun(Y):
    k, ga, be, rho = Y[:, 0], Y[:, 1], Y[:, 2], Y[:, 3]
    return rho + 2 * be * (ga - 2 * k * be) / k


class Sys:
    def __init__(self, polys, sigma, r=1.0):
        self.polys, self.sigma, self.r = polys, sigma, r

    def allphi(self, Yb, ntop):
        ph, q = Phi_b(self.polys, to_x(Yb), ntop)
        return ph, q

    def set_scale(self, y):
        ph, q = self.allphi(y[None, :], 2 * M)
        q = np.abs(q[0]); L = len(q)
        est = [(q[i] / q[i + 4]) ** 0.25 for i in range(max(0, L - 8), L - 4) if q[i + 4] > 0 and q[i] > 0]
        self.r = float(np.clip(np.median(est) if est else 1.0, 0.2, 5.0)) * 0.9

    def F(self, Yb, full=False):
        ntop = NTOP if full else 2 * M
        ph, _ = self.allphi(Yb, ntop)
        s0 = np.maximum(np.abs(ph[:, 0]), 1e-3)[:, None]
        ks = np.arange(1, ntop + 1)
        sc = ph[:, 1:] * (self.r ** ks)[None, :] / s0
        ev = sc[:, 1::2]                      # Phi_2, Phi_4, ...
        od = sc[:, 0::2]                      # Phi_1, Phi_3, ... (should vanish identically)
        out = np.concatenate([ev[:, :M], (mfun(Yb) - self.sigma)[:, None]], axis=1)
        out[~np.isfinite(out)] = 1e30
        if full:
            return out, ev[:, M:], od
        return out

    def jac(self, y):
        n = len(y)
        h = 1e-5 * (1 + np.abs(y))
        Yb = np.repeat(y[None, :], 2 * n, axis=0)
        for k in range(n):
            Yb[2 * k, k] += h[k]; Yb[2 * k + 1, k] -= h[k]
        Fb = self.F(Yb)
        return np.stack([(Fb[2 * k] - Fb[2 * k + 1]) / (2 * h[k]) for k in range(n)], axis=1)

    def solve(self, y, maxit=60, tol=1e-10, real=True):
        f = self.F(y[None, :])[0]; nf = np.linalg.norm(f)
        ts = 4.0 ** -np.arange(0, 6)
        for it in range(maxit):
            if nf < tol:
                return y, nf, it
            Jm = self.jac(y)
            if not np.all(np.isfinite(Jm)):
                return y, nf, it
            if real:
                Jm = Jm.real; fr = f.real
            else:
                fr = f
            cands = []
            try:
                dx = np.linalg.lstsq(Jm, -fr, rcond=1e-13)[0]
                cands += [y + t * dx for t in ts]
            except Exception:
                pass
            JJ = Jm.conj().T @ Jm; sc = np.trace(JJ).real / len(y)
            for l in 10.0 ** np.arange(-4, 3, 2.0):
                try:
                    cands.append(y - np.linalg.solve(JJ + l * sc * np.eye(len(y)), Jm.conj().T @ fr))
                except Exception:
                    pass
            if not cands:
                return y, nf, it
            Fc = self.F(np.array(cands)); nc = np.linalg.norm(Fc, axis=1)
            j = int(np.argmin(nc))
            if not (nc[j] < nf):
                return y, nf, it
            y, f, nf = cands[j], Fc[j], nc[j]
        return y, nf, maxit


if __name__ == '__main__':
    seed = int(sys.argv[1]); nst = int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else 'real'
    sigma = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    polys = load()
    rng = np.random.default_rng(seed)
    t0 = time.time()
    if seed == 0:
        # checks: (1) odd coefficients vanish at a random symmetric point; (2) Killing symmetric jet: all vanish, m = 0
        S = Sys(polys, sigma)
        y = rng.normal(size=9).astype(complex)
        _, ev, od = S.F(y[None, :], full=True)
        print("random symmetric point: max scaled |Phi_odd| = %.2e ; |Phi_even| sample = %s" % (np.abs(od).max(), np.abs(S.F(y[None, :])[0][:4])))
        t1 = time.time(); S.jac(y); print("one Jacobian: %.1fs" % (time.time() - t1))
        sys.exit(0)
    nconv = 0
    for sidx in range(nst):
        if mode == 'real':
            y = rng.normal(size=9).astype(complex)
        else:
            y = rng.normal(size=9) + 1j * rng.normal(size=9)
        y[0] = abs(y[0].real) + 0.3 if mode == 'real' else y[0]
        y[4:] *= rng.choice([0.5, 1.0, 2.0])
        S = Sys(polys, sigma, r=1.0)
        with np.errstate(all='ignore'):
            S.set_scale(y)
            ys, nf, it = S.solve(y, real=(mode == 'real'))
        if nf < 1e-8:
            nconv += 1
            with np.errstate(all='ignore'):
                f, hi, od = S.F(ys[None, :], full=True)
            print("seed %d start %d: CONVERGED |F|=%.1e in %d its (r=%.2f); y=%s; scaled |Phi_18,20,22| = %s  [%.0fs]" % (
                seed, sidx, nf, it, S.r, np.array2string(ys.real if mode == 'real' else ys, precision=4, max_line_width=200),
                np.array2string(np.abs(hi[0]), precision=2), time.time() - t0), flush=True)
            np.save(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'r4', 'sym_%s_%d_%d.npy' % (mode, seed, sidx)), ys)
        else:
            print("seed %d start %d: no convergence (|F|=%.1e after %d its)  [%.0fs]" % (seed, sidx, nf, it, time.time() - t0), flush=True)
    print("seed %d: %d of %d starts converged" % (seed, nconv, nst))
