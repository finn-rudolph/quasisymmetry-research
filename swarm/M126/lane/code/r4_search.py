"""
Numerical search for non-Killing points of (R4) over C (see r4_test.py for the set-up).
Square system: Phi_1 = ... = Phi_N = 0 and the normalisation (K Kb)'(0) = 1 (which excludes Killing points),
with K = 1, in the 15 complex unknowns x = (Kb, g, gb, Q, Qb, Q1, Qb1, J; hF, hFF, omF, omG, lFF, lFG, lGG).
For N = 14 solutions are generically isolated; a point on a genuine solution also has Phi_k = 0 for k > N.
usage: python3 code/r4_search.py N nstarts seed [real|complex] [K|Q]     (run several seeds in parallel from the shell)
"""
import sys, time, os
import numpy as np
import r4_test
from r4_test import STATE, CONST, Phi, load

RHO = 0.5
XN = ['Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J'] + CONST


def unpack(x):
    st = {'K0': 1.0 + 0j}
    for k, v in enumerate(XN[:8]):
        st[v] = x[k]
    cs = {v: x[8 + k] for k, v in enumerate(CONST)}
    return st, cs


def resid(polys, x, N, norm='K', extra=0):
    st, cs = unpack(x)
    ph, S = Phi(polys, st, cs, N + extra)
    r = ph[1:N + extra + 1] * RHO ** np.arange(1, N + extra + 1)
    if norm == 'K':
        nr = st['Kb0'] * (st['g0'] - 2 * st['Kb0'] * st['Q0']) + st['K0'] * (st['gb0'] - 2 * st['K0'] * st['Qb0']) - 1.0
    else:
        nr = st['Qb0'] * st['Q1'] + st['Q0'] * st['Qb1'] - 1.0
    return np.concatenate([r[:N], [nr]]), r[N:]


def jac(polys, x, N, norm, f0):
    n = len(x)
    Jm = np.zeros((len(f0), n), dtype=complex)
    for k in range(n):
        h = 1e-6 * (1 + abs(x[k]))
        xp = x.copy(); xp[k] += h
        fp, _ = resid(polys, xp, N, norm)
        xm = x.copy(); xm[k] -= h
        fm, _ = resid(polys, xm, N, norm)
        Jm[:, k] = (fp - fm) / (2 * h)
    return Jm


def newton(polys, x, N, norm, maxit=60, tol=1e-10):
    f, _ = resid(polys, x, N, norm)
    nf = np.linalg.norm(f)
    for it in range(maxit):
        if not np.isfinite(nf):
            return x, np.inf, it
        if nf < tol:
            return x, nf, it
        Jm = jac(polys, x, N, norm, f)
        try:
            dx = np.linalg.lstsq(Jm, -f, rcond=1e-12)[0]
        except Exception:
            return x, np.inf, it
        t = 1.0
        ok = False
        while t > 1e-4:
            xn = x + t * dx
            with np.errstate(all='ignore'):
                fn, _ = resid(polys, xn, N, norm)
            nn = np.linalg.norm(fn)
            if np.isfinite(nn) and nn < (1 - 0.1 * t) * nf:
                ok = True
                break
            t *= 0.5
        if not ok:
            return x, nf, it
        x, f, nf = xn, fn, nn
    return x, nf, maxit


def worker(args):
    N, nstarts, seed, mode, norm = args
    polys = load()
    rng = np.random.default_rng(seed)
    out = []
    t0 = time.time()
    for s in range(nstarts):
        if mode == 'complex':
            x = rng.normal(size=15) + 1j * rng.normal(size=15)
        else:      # real section: Kb = conj K = 1, gb = conj g, Qb = conj Q, Qb1 = conj Q1, J real, constants real
            gg = rng.normal() + 1j * rng.normal(); qq = rng.normal() + 1j * rng.normal(); q1 = rng.normal() + 1j * rng.normal()
            x = np.array([1.0, gg, np.conj(gg), qq, np.conj(qq), q1, np.conj(q1), rng.normal()] + list(rng.normal(size=7)), dtype=complex)
        x[8:] *= rng.choice([0.3, 1.0, 3.0])
        with np.errstate(all='ignore'):
            xs, nf, it = newton(polys, x, N, norm)
        if np.isfinite(nf) and nf < 1e-9:
            with np.errstate(all='ignore'):
                f, ex = resid(polys, xs, N, norm, extra=4)
            out.append((xs, nf, np.abs(ex)))
    return seed, nstarts, out, time.time() - t0


if __name__ == '__main__':
    # one worker per OS process (the sandbox forbids the sockets used by multiprocessing); start several with the shell
    N = int(sys.argv[1]); nst = int(sys.argv[2]); seed = int(sys.argv[3])
    mode = sys.argv[4] if len(sys.argv) > 4 else 'complex'
    norm = sys.argv[5] if len(sys.argv) > 5 else 'K'
    seed_, tot, sols, dt = worker((N, nst, seed, mode, norm))
    print("N=%d mode=%s norm=%s seed=%d: %d starts, %d converged (|F| < 1e-9), %.0fs" % (N, mode, norm, seed, tot, len(sols), dt))
    for xs, nf, ex in sols:
        print("  |F|=%.1e  scaled |Phi_{N+1..N+4}| = %s   |x|max=%.2g  hF=%s" % (nf, np.array2string(ex, precision=2), np.abs(xs).max(), np.round(xs[8], 3)))
    np.save(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'r4_sols_N%d_%s_%s_%d.npy' % (N, mode, norm, seed)), np.array([s_[0] for s_ in sols]))
