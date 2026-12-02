"""
(R4) test, batched version of r4_chain.py (same mathematics, much faster Jacobians).
Walk down I_1 > I_2 > ... from a random point or from a saved point.  Residuals are scaled:
    F_k = Phi_k r^k / |Phi_0|,   r = estimated radius of convergence of the solution series at the stage's start.
usage: python3 code/r4_fast.py seed [complex|real] [Nmax] [startfile.npy N0]
"""
import sys, time, os
import numpy as np
from r4_test import STATE, CONST, VARS, load
from r4_chain import nonkilling

VI = {v: k for k, v in enumerate(VARS)}
NV = len(VARS)


def bconv3(A, B):
    """A, B: (M, L) -> truncated products"""
    L = A.shape[1]
    C = np.zeros_like(A)
    for i in range(L):
        C[:, i:] += A[:, i:i + 1] * B[:, :L - i]
    return C


def evalpoly_b(cp, S):
    """S: (Bt, NV+1, L) -> (Bt, L)"""
    coef, idx = cp
    Bt, _, L = S.shape
    n = len(coef)
    acc = S[:, idx[:, 0], :].reshape(Bt * n, L).copy()
    for f in range(1, idx.shape[1]):
        acc = bconv3(acc, S[:, idx[:, f], :].reshape(Bt * n, L))
    return np.einsum('n,bnl->bl', coef, acc.reshape(Bt, n, L))


def sinv_b(a):
    Bt, L = a.shape
    b = np.zeros_like(a)
    b[:, 0] = 1 / a[:, 0]
    for k in range(1, L):
        b[:, k] = -b[:, 0] * np.einsum('bi,bi->b', a[:, 1:k + 1], b[:, k - 1::-1][:, :k])
    return b


def integrate_b(a, a0):
    L = a.shape[1]
    out = np.zeros_like(a)
    out[:, 0] = a0
    out[:, 1:] = a[:, :L - 1] / np.arange(1, L)
    return out


def Phi_b(polys, X, N):
    """X: (Bt, 16) points (state 9, constants 7).  Returns Taylor coefficients 0..N of Xi4 (Bt, N+1) and the Q series."""
    Bt = X.shape[0]
    L = N + 2
    S = np.zeros((Bt, NV + 1, L), dtype=complex)
    S[:, NV, 0] = 1.0
    for k, v in enumerate(STATE):
        S[:, VI[v], 0] = X[:, k]
    for k, v in enumerate(CONST):
        S[:, VI[v], 0] = X[:, 9 + k]
    hF = X[:, 9][:, None]
    init = {v: X[:, k].copy() for k, v in enumerate(STATE)}
    pairs = (('K0', 'u0'), ('Kb0', 'ub0'), ('Q0', 'q0'), ('Qb0', 'qb0'))
    with np.errstate(all='ignore'):
        for it in range(L):
            for a, b in pairs:
                S[:, VI[b]] = sinv_b(S[:, VI[a]])
            Kc, Kbc, gc, gbc, Qc, Qbc, P1, Pb1, Jc = (S[:, VI[v]].copy() for v in STATE)
            Q2 = evalpoly_b(polys['Q2'], S)
            Qb2 = evalpoly_b(polys['Qb2'], S)
            im3 = evalpoly_b(polys['ImQQ3'], S)
            rhs = {'K0': gc - 2 * bconv3(Kbc, Qc), 'Kb0': gbc - 2 * bconv3(Kc, Qbc),
                   'g0': hF * Kc - 2 * bconv3(gbc, Qc), 'gb0': hF * Kbc - 2 * bconv3(gc, Qbc),
                   'Q0': P1, 'Qb0': Pb1, 'Q1': Q2, 'Qb1': Qb2,
                   'J': (bconv3(Pb1, Q2) - bconv3(P1, Qb2)) / 2j + im3}
            for v in STATE:
                S[:, VI[v]] = integrate_b(rhs[v], init[v])
        for a, b in pairs:
            S[:, VI[b]] = sinv_b(S[:, VI[a]])
        ph = evalpoly_b(polys['Xi'], S)[:, :N + 1]
    return ph, S[:, VI['Q0']]


class Stage:
    def __init__(self, polys, x, N):
        self.polys, self.N = polys, N
        ph, q = Phi_b(polys, x[None, :], N + 4)
        q = np.abs(q[0])
        L = len(q)
        est = [(q[i] / q[i + 4]) ** 0.25 for i in range(max(0, L - 8), L - 4) if q[i + 4] > 0 and q[i] > 0]
        self.r = float(np.clip(np.median(est) if est else 1.0, 0.2, 5.0)) * 0.9
        self.s0 = max(abs(ph[0, 0]), 1e-3)
        self.w = self.r ** np.arange(1, N + 1) / self.s0

    def F(self, Xb):
        ph, _ = Phi_b(self.polys, Xb, self.N)
        out = ph[:, 1:self.N + 1] * self.w[None, :]
        out[~np.isfinite(out)] = 1e30
        return out

    def jac(self, x):
        n = len(x)
        h = 1e-5 * (1 + np.abs(x))
        Xb = np.repeat(x[None, :], 2 * n, axis=0)
        for k in range(n):
            Xb[2 * k, k] += h[k]; Xb[2 * k + 1, k] -= h[k]
        Fb = self.F(Xb)
        return np.stack([(Fb[2 * k] - Fb[2 * k + 1]) / (2 * h[k]) for k in range(n)], axis=1)

    def solve(self, x, maxit=120, tol=1e-10):
        f = self.F(x[None, :])[0]; nf = np.linalg.norm(f)
        lam = 1e-4
        ts = 2.0 ** -np.arange(0, 10)
        for it in range(maxit):
            if nf < tol:
                return x, nf, it
            Jm = self.jac(x)
            if not np.all(np.isfinite(Jm)):
                return x, nf, it
            cands = []
            try:
                dx = np.linalg.lstsq(Jm, -f, rcond=1e-13)[0]
                cands += [x + t * dx for t in ts]
            except Exception:
                pass
            JJ = Jm @ Jm.conj().T; sc = np.trace(JJ).real / self.N
            for l in lam * 10.0 ** np.arange(0, 8):
                try:
                    cands.append(x - Jm.conj().T @ np.linalg.solve(JJ + l * sc * np.eye(self.N), f))
                except Exception:
                    pass
            if not cands:
                return x, nf, it
            Fc = self.F(np.array(cands)); nc = np.linalg.norm(Fc, axis=1)
            j = int(np.argmin(nc))
            if not (nc[j] < nf):
                return x, nf, it
            x, f, nf = cands[j], Fc[j], nc[j]
        return x, nf, maxit


def chain(seed, mode='complex', Nmax=16, x=None, N0=0, tmax=1e9):
    polys = load()
    rng = np.random.default_rng(seed)
    if x is None:
        if mode == 'complex':
            x = rng.normal(size=16) + 1j * rng.normal(size=16)
        else:
            k = rng.normal() + 1j * rng.normal(); gg = rng.normal() + 1j * rng.normal()
            q = rng.normal() + 1j * rng.normal(); q1 = rng.normal() + 1j * rng.normal()
            x = np.array([k, np.conj(k), gg, np.conj(gg), q, np.conj(q), q1, np.conj(q1), rng.normal()] + list(rng.normal(size=7)), dtype=complex)
    t0 = time.time()
    outdir = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'r4')
    for N in range(N0 + 1, Nmax + 1):
        xprev = x.copy(); done = False; last = None
        for attempt in range(8):
            if time.time() - t0 > tmax:
                break
            if attempt > 0 and N > 1:
                stp = Stage(polys, xprev, N - 1)
                Jp = stp.jac(xprev)
                Vh = np.linalg.svd(Jp)[2]
                ker = Vh[N - 1:].conj().T
                cf = rng.normal(size=ker.shape[1]) + (1j * rng.normal(size=ker.shape[1]) if mode == 'complex' else 0)
                step = ker @ cf
                xs = xprev + (0.1 * attempt) * step / np.linalg.norm(step) * np.linalg.norm(xprev)
                xs, nf0, _ = stp.solve(xs)
                if not nf0 < 1e-9:
                    continue
            else:
                xs = xprev.copy()
            st = Stage(polys, xs, N)
            xt, nf, it = st.solve(xs)
            last = (xt, nf, it, st)
            if nf < 1e-9:
                x = xt; done = True; break
        if not done:
            if last is not None:
                xt, nf, it, st = last
                print("seed %d N=%2d: FAILED (last scaled |F|=%.2e after %d its; non-Killing measure there %.2e)  [%.0fs]" % (
                    seed, N, nf, it, nonkilling(xt), time.time() - t0), flush=True)
            else:
                print("seed %d N=%2d: time out  [%.0fs]" % (seed, N, time.time() - t0), flush=True)
            break
        st2 = Stage(polys, x, N + 4)
        F4 = st2.F(x[None, :])[0]
        Jm = st2.jac(x)
        sv = np.linalg.svd(Jm, compute_uv=False)
        np.save(os.path.join(outdir, 'fpt_%s_seed%d_N%d.npy' % (mode, seed, N)), x)
        print("seed %d N=%2d: on I_N (scaled |F|=%.1e, %3d its, attempt %d); nonK %.2f; r=%.2f; scaled |Phi_k|, k=N+1..N+4: %s; "
              "sing. values of d(Phi_1..N+4) rel. to largest: #%d: %.1e, #%d: %.1e, last: %.1e  [%.0fs]" % (
                  seed, N, nf, it, attempt, nonkilling(x), st2.r, np.array2string(np.abs(F4[N:]), precision=1),
                  N, sv[N - 1] / sv[0], N + 1, sv[N] / sv[0], sv[-1] / sv[0], time.time() - t0), flush=True)
    return x


if __name__ == '__main__':
    seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'complex'
    Nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 16
    x0 = None; N0 = 0
    if len(sys.argv) > 5:
        x0 = np.load(sys.argv[4]); N0 = int(sys.argv[5])
    chain(seed, mode, Nmax, x0, N0, tmax=float(os.environ.get('R4_TMAX', '1e9')))
