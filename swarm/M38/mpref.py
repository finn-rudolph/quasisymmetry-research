"""M38 mpref: mixed-precision Levenberg-Marquardt for the stage-10 conditions in kernel coordinates.
The conditions q_4..q_10 are evaluated in mpmath (level solves by iterative refinement with the float LU as
preconditioner, residuals of the bilinear system in mpmath), the Jacobian in float64 (gen.Gen); the parameters are kept
in mpmath.  Purpose: decide whether a float near miss (LM stopped by round-off) is a zero or a positive minimum.
Fixed scaling: F_n = w_n lam^-(n-1) q_n (lam = dilation of the start jet), parameters scaled by lam^(level-1).
usage: sw run M38 mpref.py file.npz index [--dps 40] [--maxit 300] [--pin logw] [--out out.npz]
   --pin KIND: keep the invariant KIND (loga, logw, logg, logh) at its start value (extra row), so that the run measures
               the defect at fixed distance from the degenerate locus instead of sliding along the valley.
"""
import gen  # noqa
import sys, time
import numpy as np, mpmath as mp
from scipy.linalg import lu_solve
from gen import Gen
from solve import Solver
from rho import dilation


class MP:
    def __init__(self, G, sv, lam):
        self.G = G; self.sv = sv; self.lam = lam
        self.terms = {}
        A = G.A
        for n in range(3, 11):
            s, e = G.bstart[n], G.bstart[n + 1]
            r0, r1 = G.r0b[n], G.r0b[n + 1]
            rows = [[] for _ in range(r1 - r0)]
            for k in range(s, e):
                if G.bc[k] != 0:
                    rows[G.br[k] - r0].append((int(G.b1[k]), int(G.b2[k]), int(G.bc[k])))
            lin = [[] for _ in range(r1 - r0)]
            for j in range(r0, r1):
                nz = np.nonzero(A[j])[0]
                lin[j - r0] = [(int(i), int(A[j, i])) for i in nz]
            self.terms[n] = (rows, lin, [int(v) for v in G.c0[r0:r1]])
        self.Csp = {}
        for n in range(4, 11):
            C = G.C[n]
            self.Csp[n] = [[(int(j), int(C[k, j])) for j in np.nonzero(C[k])[0]] for k in range(C.shape[0])]
        self.w = {n: [mp.mpf(float(v)) * mp.mpf(lam) ** (-(n - 1)) for v in sv.w[n]] for n in range(4, 11)}

    def res_rows(self, X, n, which):
        rows, lin, c0 = self.terms[n]
        out = []
        for j in which:
            v = mp.mpf(c0[j])
            for i, c in lin[j]:
                v += c * X[i]
            for i1, i2, c in rows[j]:
                v += c * X[i1] * X[i2]
            out.append(v)
        return out

    def F(self, p):
        """p: list of 84 mpf (structural or current chart of G); returns list of mpf (scaled conditions)"""
        G = self.G
        X = [mp.mpf(0)] * G.N
        a, H11, H12, H13, H23, th, om = p[:7]
        s, t = mp.cos(th), mp.sin(th)
        H33 = -a * H13; H22 = -H11 - H33; v1 = a * H11 + H13; v2 = a * H12 + H23
        i2 = G.i2; iU = G.iU
        X[G.ic[(0, 0, 1)]] = mp.mpf(1); X[G.iu[2][(0, 0, 0)]] = mp.mpf(1); X[G.ia] = a
        X[i2['c200']] = H11 / 2; X[i2['c020']] = H22 / 2; X[i2['c002']] = H33 / 2
        X[i2['c110']] = H12; X[i2['c101']] = H13; X[i2['c011']] = H23
        U = [[s, t - om, v1], [t + om, -s, v2], [-v1, -v2, mp.mpf(0)]]
        for i in range(3):
            for j in range(3):
                X[iU[i][j]] = U[i][j]
        lus = G.lus(float(a), 9)
        out = []
        for n in range(3, 11):
            if n <= 9:
                sl = G.psl(n)
                for k, i in enumerate(G.free[n]):
                    X[int(i)] = p[sl.start + k]
                npv = G.npv[n]; dep = [int(i) for i in G.dep[n]]
                for itr in range(6):
                    r = self.res_rows(X, n, range(npv))
                    nr = max(abs(v) for v in r)
                    if nr == 0:
                        break
                    dx = lu_solve(lus[n], -np.array([float(v / nr) for v in r]), check_finite=False)
                    for k, i in enumerate(dep):
                        X[i] += nr * mp.mpf(float(dx[k]))
                    if itr >= 1 and nr < mp.mpf(10) ** (-(mp.mp.dps - 6)) * self.lam ** (n - 1):
                        break
            if n >= 4:
                rows, lin, c0 = self.terms[n]
                need = sorted({j for row in self.Csp[n] for j, _ in row})
                rv = dict(zip(need, self.res_rows(X, n, need)))
                for k, row in enumerate(self.Csp[n]):
                    out.append(self.w[n][k] * sum(c * rv[j] for j, c in row))
        return out, X


def main():
    src, ix = sys.argv[1], int(sys.argv[2])
    mp.mp.dps = int(sys.argv[sys.argv.index('--dps') + 1]) if '--dps' in sys.argv else 40
    maxit = int(sys.argv[sys.argv.index('--maxit') + 1]) if '--maxit' in sys.argv else 300
    pin = sys.argv[sys.argv.index('--pin') + 1] if '--pin' in sys.argv else ''
    mu0 = float(sys.argv[sys.argv.index('--mu0') + 1]) if '--mu0' in sys.argv else 1e-18
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else ''
    d = np.load(src, allow_pickle=True)
    G = Gen(10); sv = Solver(G)
    aref = float(d['aref'][ix]); G.set_chart(aref if aref > 0 else None)
    pf = np.real(d['P'][ix]).copy()
    X0, _ = G.build(pf)
    lam = dilation(G, X0, 9)
    M = MP(G, sv, lam)
    lev = sv.levvec(10); plev = np.concatenate([np.full(7, 2.0)] + [np.full(n + 5, float(n)) for n in range(3, 10)])
    rsc = lam ** (-(lev - 1.0)); csc = lam ** (plev - 1.0)
    I0 = sv.invariant(pin, pf, X0)[0] if pin else None
    wpin = 1.0

    def jac(pfl):
        F, J, X = sv.fun(pfl, 10)
        Js = J * rsc[:, None] * csc[None, :]
        if pin:
            I, dI = sv.invariant(pin, pfl, X, G.build(pfl, jac=True)[2])
            Js = np.vstack([Js, wpin * dI * csc]); return Js, wpin * (I - I0)
        return Js, None

    p = [mp.mpf(float(v)) for v in pf]
    t0 = time.time()
    mpjac = '--mpjac' in sys.argv
    nproc = int(sys.argv[sys.argv.index('--proc') + 1]) if '--proc' in sys.argv else 3
    hfd = mp.mpf(10) ** (-(mp.mp.dps // 2))

    global fdcols

    def fdcols(args):
        pp, F0, cols_ = args
        out_ = []
        for j in cols_:
            q_ = list(pp); q_[j] = q_[j] + hfd * mp.mpf(float(csc[j]))
            Fj, _ = M.F(q_)
            out_.append([float((Fj[i] - F0[i]) / hfd) for i in range(len(F0))])
        return cols_, out_

    def jac_mp(pp, F0):
        """Jacobian w.r.t. the scaled parameters by forward differences of the mpmath residual (accurate to dps/2 digits)"""
        Js_ = np.zeros((len(F0), len(pp)))
        parts = [list(range(w, len(pp), nproc)) for w in range(nproc)]
        import multiprocessing as mpc
        with mpc.get_context('fork').Pool(nproc) as pool:
            for cols_, out_ in pool.map(fdcols, [(pp, F0, c) for c in parts]):
                for j, col in zip(cols_, out_):
                    Js_[:, j] = col
        return Js_
    Fm, Xm = M.F(p)
    f = mp.sqrt(sum(v * v for v in Fm))
    Ff, _, _ = sv.fun(pf, 10)
    print('start: scaled |F| mp %s, float %.3e (lam %.2f, %.1f s per mp evaluation)' % (mp.nstr(f, 6), np.linalg.norm(Ff * rsc), lam, time.time() - t0), flush=True)
    mu = None; nu = 2.0
    for it in range(1, maxit + 1):
        pfl = np.array([float(v) for v in p])
        Js, rpin = jac(pfl)
        if mpjac:
            Jm = jac_mp(p, Fm)
            if pin:
                Js = np.vstack([Jm, Js[-1:]])
            else:
                Js = Jm
        Fv = np.array([float(v / f) for v in Fm])                    # unit vector, exact direction to 16 digits
        if pin:
            Fv = np.concatenate([Fv, [rpin / float(f)]])
        U, s, Vh = np.linalg.svd(Js, full_matrices=False)
        g = U.T @ Fv
        grel = np.linalg.norm(s * g) / s[0]
        if mu is None:
            mu = mu0 * s[0] ** 2
        keep = s > 1e-13 * s[0]                                       # exact null directions (junk) are not moved
        ok = False
        for _ in range(40):
            dlt = -(Vh.T @ (np.where(keep, s / (s ** 2 + mu), 0.0) * g)) * csc
            pn = [p[j] + f * mp.mpf(float(dlt[j])) for j in range(len(p))]
            Fn, Xn = M.F(pn)
            fn = mp.sqrt(sum(v * v for v in Fn))
            if fn < f:
                ok = True; mu = max(mu / 5, 1e-28 * s[0] ** 2); nu = 2.0; break
            mu *= nu; nu *= 2
        if not ok:
            print('no decreasing step: stop'); break
        p, Fm, Xm, fold, f = pn, Fn, Xn, f, fn
        if it % 5 == 0 or it < 5 or mpjac or f < mp.mpf(10) ** (-(mp.mp.dps - 8)):
            inv = G.invariants(np.array([float(v) for v in Xm]))
            print('  it %3d: |F| = %s  grel %.1e  mu/s0^2 %.0e | a %.5f G0 %+.5f W0 %+.5g |H| %.3f (%.0f s)'
                  % (it, mp.nstr(f, 6), grel, mu / s[0] ** 2, inv['a'], inv['G0'], inv['W0'], inv['hnorm'], time.time() - t0), flush=True)
        if f < mp.mpf(10) ** (-(mp.mp.dps - 8)):
            print('ZERO to working precision'); break
        if grel < 1e-9:
            print('stationary (relative gradient %.1e)' % grel); break
    inv = G.invariants(np.array([float(v) for v in Xm]))
    print('final: |F| = %s after %d iterations; a %.8f G0 %+.8f W0 %+.8g |H| %.5f |Q| %.4f'
          % (mp.nstr(f, 10), it, inv['a'], inv['G0'], inv['W0'], inv['hnorm'], abs(inv['Q'])))
    if out:
        np.savez(out, p=np.array([mp.nstr(v, mp.mp.dps - 5) for v in p]), f=mp.nstr(f, 12), aref=aref)


if __name__ == '__main__':
    main()
