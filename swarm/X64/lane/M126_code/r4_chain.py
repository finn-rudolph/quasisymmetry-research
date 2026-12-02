"""
(R4) test, second design: walk down the chain of varieties  I_1 > I_2 > ... ,  I_N = {Phi_1 = ... = Phi_N = 0}
in the 16-dimensional complex space  (K, Kb, g, gb, Q, Qb, Q1, Qb1, J; hF, hFF, omF, omG, lFF, lFG, lGG).
Start at a random point; for N = 1, 2, ...: Gauss-Newton (minimal-norm steps) onto I_N from the point found on I_{N-1}.
At each point found: non-Killing measure, |Phi_{N+1}|, and the singular values of the Jacobian of (Phi_1..Phi_{N+1}):
if Phi_{N+1} were dependent on Phi_1..Phi_N near the point, the smallest one would vanish.
dim I_N = 16 - N at such points; a genuine non-Killing solution family has dimension >= 3 (parameter s, frame phase,
scaling), so it must show up as a component of I_13 on which Phi_14, Phi_15, ... vanish.
usage: python3 code/r4_chain.py seed [real|complex] [Nmax]
"""
import sys, time
import numpy as np
from r4_test import STATE, CONST, Phi, load

RHO = 0.5
XN = STATE + CONST


def unpack(x):
    return {v: x[k] for k, v in enumerate(STATE)}, {v: x[9 + k] for k, v in enumerate(CONST)}


def phis(polys, x, N):
    st, cs = unpack(x)
    with np.errstate(all='ignore'):
        ph, S = Phi(polys, st, cs, N)
    return ph[1:N + 1] * RHO ** np.arange(1, N + 1)


def jac(polys, x, N, f0=None):
    Jm = np.zeros((N, len(x)), dtype=complex)
    for k in range(len(x)):
        h = 1e-5 * (1 + abs(x[k]))
        xp = x.copy(); xp[k] += h
        xm = x.copy(); xm[k] -= h
        Jm[:, k] = (phis(polys, xp, N) - phis(polys, xm, N)) / (2 * h)
    return Jm


def nonkilling(x):
    st, _ = unpack(x)
    K, Kb, g, gb, Q, Qb, Q1, Qb1, J = (st[v] for v in STATE)
    dK = g - 2 * Kb * Q; dKb = gb - 2 * K * Qb
    m1 = (Kb * dK + K * dKb) / (K * Kb)                # (K Kb)'/(K Kb)
    m2 = (Qb * Q1 + Q * Qb1) / (Q * Qb)                # (Q Qb)'/(Q Qb)
    m3 = J / (Q * Qb)
    m4 = dK / K - Q1 / (2 * Q)                         # rotation rate of K minus that of Q^(1/2)
    sc = abs(dK / K) + abs(Q1 / Q) + 1e-30
    return max(abs(m1), abs(m2), abs(m3), abs(m4)) / sc


def gn_backtrack(polys, x, N, maxit=40, tol=1e-11):
    """Gauss-Newton with minimal-norm steps and backtracking (fast when it works)"""
    f = phis(polys, x, N); nf = np.linalg.norm(f)
    for it in range(maxit):
        if not np.isfinite(nf):
            return x, np.inf, it
        if nf < tol:
            return x, nf, it
        Jm = jac(polys, x, N)
        if not np.all(np.isfinite(Jm)):
            return x, np.inf, it
        dx = np.linalg.lstsq(Jm, -f, rcond=1e-13)[0]
        t = 1.0; ok = False
        while t > 1e-3:
            xn = x + t * dx
            fn = phis(polys, xn, N); nn = np.linalg.norm(fn)
            if np.isfinite(nn) and nn < (1 - 0.1 * t) * nf:
                ok = True; break
            t *= 0.5
        if not ok:
            return x, nf, it
        x, f, nf = xn, fn, nn
    return x, nf, maxit


def solve_stage(polys, x, N):
    xt, nf, it = gn_backtrack(polys, x, N)
    if np.isfinite(nf) and nf < 1e-9:
        return xt, nf, it
    x2 = xt if np.isfinite(nf) else x
    xt2, nf2, it2 = gauss_newton(polys, x2, N, maxit=60)
    return xt2, nf2, it + it2


def gauss_newton(polys, x, N, maxit=80, tol=1e-11):
    """Levenberg-Marquardt with minimal-norm steps (the system is underdetermined)"""
    f = phis(polys, x, N); nf = np.linalg.norm(f)
    lam = 1e-3
    for it in range(maxit):
        if not np.isfinite(nf):
            return x, np.inf, it
        if nf < tol:
            return x, nf, it
        Jm = jac(polys, x, N)
        if not np.all(np.isfinite(Jm)):
            return x, np.inf, it
        ok = False
        for _ in range(12):
            A = Jm @ Jm.conj().T + lam * np.eye(N) * (np.linalg.norm(Jm) ** 2 / N)
            dx = -Jm.conj().T @ np.linalg.solve(A, f)
            xn = x + dx
            fn = phis(polys, xn, N); nn = np.linalg.norm(fn)
            if np.isfinite(nn) and nn < nf:
                ok = True; lam = max(lam / 5, 1e-14); break
            lam *= 10
        if not ok:
            return x, nf, it
        x, f, nf = xn, fn, nn
    return x, nf, maxit


def chain(seed, mode='complex', Nmax=16, verbose=True):
    polys = load()
    rng = np.random.default_rng(seed)
    if mode == 'complex':
        x = rng.normal(size=16) + 1j * rng.normal(size=16)
    else:
        k = rng.normal() + 1j * rng.normal(); gg = rng.normal() + 1j * rng.normal()
        q = rng.normal() + 1j * rng.normal(); q1 = rng.normal() + 1j * rng.normal()
        x = np.array([k, np.conj(k), gg, np.conj(gg), q, np.conj(q), q1, np.conj(q1), rng.normal()] + list(rng.normal(size=7)), dtype=complex)
    log = []
    t0 = time.time()
    for N in range(1, Nmax + 1):
        xprev = x.copy()
        done = False
        for attempt in range(6):
            if attempt > 0 and N > 1:
                # random move inside I_{N-1}: tangent step, then correction onto I_{N-1}
                Jp = jac(polys, xprev, N - 1)
                _, _, Vh = np.linalg.svd(Jp)
                ker = Vh[N - 1:].conj().T
                step = ker @ (rng.normal(size=ker.shape[1]) + (1j * rng.normal(size=ker.shape[1]) if mode == 'complex' else 0))
                xs = xprev + 0.3 * step / np.linalg.norm(step) * np.linalg.norm(xprev) / 4
                xs, nf0, _ = solve_stage(polys, xs, N - 1)
                if not (np.isfinite(nf0) and nf0 < 1e-9):
                    continue
            else:
                xs = xprev.copy()
            xt, nf, it = solve_stage(polys, xs, N)
            if np.isfinite(nf) and nf < 1e-9:
                x = xt; done = True; break
            last = (xt, nf, it)
        if not done:
            xt, nf, it = last
            Jf = jac(polys, xt, N)
            sv = np.linalg.svd(Jf, compute_uv=False)
            if verbose:
                print("seed %d N=%2d: FAILED in 6 attempts (last |F|=%.2e after %d its; there: non-Killing measure %.2e, "
                      "rel. sing. values of d(Phi_1..N): last %.1e)  [%.0fs]" % (
                          seed, N, nf, it, nonkilling(xt), sv[-1] / sv[0], time.time() - t0), flush=True)
            log.append((N, 'FAILED', nf, it))
            break
        fN1 = phis(polys, x, N + 1)
        Jm = jac(polys, x, N + 1)
        sv = np.linalg.svd(Jm, compute_uv=False)
        nk = nonkilling(x)
        log.append((N, 'ok', nf, it, nk, abs(fN1[-1]), sv[-1] / sv[0], sv[-2] / sv[0]))
        import os
        np.save(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'r4', 'pt_%s_seed%d_N%d.npy' % (mode, seed, N)), x)
        if verbose:
            print("seed %d N=%2d: on I_N (|F|=%.1e, %2d its, attempt %d); non-Killing measure %.2e; |Phi_{N+1}|=%.2e; "
                  "rel. sing. values of d(Phi_1..N+1): last %.1e, previous %.1e; |x|max %.1f  [%.0fs]" % (
                      seed, N, nf, it, attempt, nk, abs(fN1[-1]), sv[-1] / sv[0], sv[-2] / sv[0], np.abs(x).max(), time.time() - t0), flush=True)
    return log, x


if __name__ == '__main__':
    seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'complex'
    Nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 16
    chain(seed, mode, Nmax)
