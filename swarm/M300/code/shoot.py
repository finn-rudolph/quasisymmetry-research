"""M300 engine B: symmetric periodic orbits of M126's level-<=4 flow X with Xi_4 constant, by shooting from Fix
(chart k = 1), in float64 batches with exact first derivatives (forward-mode dual numbers).

State (K, Kb, g, gb, Q, Qb, Q', Qb', J), with Kb, gb, Qb, Qb' carried as separate variables (= conjugates on real
orbits); the field is X64's export (r4_exact.json), K' = g - 2 Kb Q, g' = hF K - 2 gb Q, Q'' = Q2,
J' = Im(Qb' Q'') + ImQQ3.  Integrator: the 12 stages of DOP853 with a fixed number of steps on [0, T] (smooth in the
unknowns; accuracy is checked by doubling the steps).

Unknowns u = (gam, bet, rho, hF, hFF, omF, lFF, lGG, T) (9).  Residual (NS + 4 rows):
    Xi_4(x(t_i)) - Xi_4(x(0)),  t_i = i T / NS,  i = 1..NS;
    arrival at a rotated Fix at t = T: Re(Kb g), Re(Kb^2 Q), Im(Kb^2 Q'), J,
all divided by the Killing deflation kn2/(1 + kn2), kn2 = |X - om R|^2 at the start (Killing points solve every row
for every T).  Solver: Levenberg-Marquardt on the row-equilibrated system, steps by SVD.

Usage: swarm/sw run M300 swarm/M300/code/shoot.py conic
       swarm/sw run M300 swarm/M300/code/shoot.py basin <eps> <ntry> [seed] [deflate 0|1] [v]
       swarm/sw run M300 swarm/M300/code/shoot.py scan <box> <seed> <nbatch> <batchsize> <out.jsonl> [seconds]
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_v] = '1'
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from fractions import Fraction  # noqa: E402

import numpy as np  # noqa: E402
from scipy.integrate._ivp import dop853_coefficients as dc  # noqa: E402

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

NS = 16
NSTEP = 48
CAND = 1e-6
A_ = [[float(x) for x in row[:12]] for row in dc.A[:12]]
B_ = [float(x) for x in dc.B[:12]]
BOXES = {
    # gam, bet, rho, hF, hFF, omF, lFF, lGG, T
    'A': ([-1, -1, -1, -3, -8, -8, -8, -8, 0.5], [1, 1, 1, 0, 8, 8, 8, 8, 5]),
    'B': ([-0.3, -0.3, -0.3, -1, -3, -6, -6, -8, 0.5], [0.3, 0.3, 0.3, 0, 3, 6, 6, 8, 5]),
    'N': ([-0.1, -0.1, -0.05, -0.3, -1.5, 2, -6, -1, 2], [0, 0, 0.05, 0, 0, 6, -2, 1, 5]),     # around the conic
}


class D:
    """first-order jets, shape (1 + n, B): a[0] value, a[1:] partial derivatives in the n real unknowns"""
    __slots__ = ('a',)
    __array_ufunc__ = None

    def __init__(self, a):
        self.a = a

    def __add__(self, o):
        if isinstance(o, D):
            return D(self.a + o.a)
        out = self.a.copy()
        out[0] += o
        return D(out)
    __radd__ = __add__

    def __neg__(self):
        return D(-self.a)

    def __sub__(self, o):
        if isinstance(o, D):
            return D(self.a - o.a)
        out = self.a.copy()
        out[0] -= o
        return D(out)

    def __mul__(self, o):
        if isinstance(o, D):
            a, b = self.a, o.a
            out = a[0] * b
            if out.shape[0] > 1:
                out[1:] += b[0] * a[1:]
            return D(out)
        return D(self.a * o)
    __rmul__ = __mul__

    def inv(self):
        r = 1 / self.a[0]
        out = (-(r * r)) * self.a
        out[0] = r
        return D(out)

    def conj(self):
        return D(np.conj(self.a))

    def re(self):
        return D(self.a.real.astype(complex))

    def __pow__(self, e):
        out = self
        for _ in range(e - 1):
            out = out * self
        return out


def cpoly(terms):
    out = {}
    for num, den, mons in terms:
        c = complex(float(Fraction(num, den)))
        ex = [0] * len(eng.VARS)
        pe = [0] * len(eng.SYM)
        dead = False
        for v, e in mons:
            if v == 'I':
                c *= 1j**e
            elif v in ('omG', 'lFG'):
                dead = True
            elif v in eng.SYM:
                pe[eng.SYM.index(v)] += e
            else:
                ex[eng.VARS.index(v)] += e
        if dead:
            continue
        dd = out.setdefault(tuple(ex), {})
        dd[tuple(pe)] = dd.get(tuple(pe), 0) + c
    return out


HT = {k: eng.horner(cpoly(eng.DATA[k])) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi')}


class Consts:
    """values of the parameter polynomials (the 'c' nodes) for a batch, as jets"""
    def __init__(self, par, shape):
        self.par, self.shape = par, shape
        self.cache = {}
        self.mono = {}

    def val(self, pd):
        key = id(pd)
        if key not in self.cache:
            tot = D(np.zeros(self.shape, complex))
            for pe, c in pd.items():
                if not any(pe):
                    tot = tot + c
                    continue
                if pe not in self.mono:
                    v = None
                    for p, e in zip(self.par, pe):
                        if e:
                            v = p**e if v is None else v * p**e
                    self.mono[pe] = v
                tot = tot + self.mono[pe] * c
            self.cache[key] = tot
        return self.cache[key]


def ev(node, V, cs):
    if node[0] == 'c':
        return cs.val(node[1])
    if node[0] == 'm':
        return V[node[1]] * ev(node[2], V, cs)
    return ev(node[1], V, cs) + ev(node[2], V, cs)


def comps(Ya):
    """Ya (1+n, 5, B): K, g, Q, Q', J.  The unknowns are real, so the jets of the conjugates are the conjugate jets."""
    K, g, Q, Q1, J = (D(Ya[:, i]) for i in range(5))
    u, q = K.inv(), Q.inv()
    return [K, K.conj(), g, g.conj(), Q, Q.conj(), Q1, Q1.conj(), J, u, u.conj(), q, q.conj()]


def field(Ya, cs, hF):
    """Ya: array (1+n, 5, B) -> array (1+n, 5, B)"""
    V = comps(Ya)
    Q2, E = ev(HT['Q2'], V, cs), ev(HT['ImQQ3'], V, cs)
    K, Kb, g, gb, Q, Qb, Q1, Qb1, J = V[:9]
    f = [g - (Kb*Q)*2, hF*K - (gb*Q)*2, Q1, Q2, D((Qb1*Q2).a.imag.astype(complex)) + E.re()]
    return np.stack([x.a for x in f], axis=1)


def hmul(h, acc):
    """jet h (1+n, B) times jet array acc (1+n, 5, B)"""
    out = h.a[0] * acc
    if acc.shape[0] > 1:
        out[1:] += acc[0][None] * h.a[1:][:, None, :]
    return out


def run(u, derivs, deflate=True, nstep=NSTEP, ns=NS, want_orbit=False):
    """u (B, 9) real.  Returns residual rows (B, NS+4), Jacobian (B, NS+4, 9) or None, |KC| (B,)."""
    u = np.asarray(u, float)
    B = u.shape[0]
    n = 9 if derivs else 0
    shape = (1 + n, B)
    U = []
    for j in range(9):
        a = np.zeros(shape, complex)
        a[0] = u[:, j]
        if derivs:
            a[1 + j] = 1.0
        U.append(D(a))
    gam, bet, rho, hF = U[0], U[1], U[2], U[3]
    cs = Consts(U[3:8], shape)
    one = np.zeros(shape, complex)
    one[0] = 1.0
    Ya = np.stack([one, (gam*1j).a, (bet*1j).a, rho.a, 0*one], axis=1)          # (1+n, 5, B)
    with np.errstate(all='ignore'):
        f0 = field(Ya, cs, hF)
        om = gam - bet*2
        Y = [D(Ya[:, i]) for i in range(5)]
        dl = [D(f0[:, 0]) - om*Y[0]*1j, D(f0[:, 1]) - om*Y[1]*1j, D(f0[:, 2]) - om*Y[2]*2j, D(f0[:, 3]) - om*Y[3]*2j]
        kn2 = D(f0[:, 4]) * D(f0[:, 4])
        for x in dl:
            kn2 = kn2 + (x * x.conj()).re()
        h = U[8] * (1.0 / nstep)
        every = nstep // ns
        samples = [Ya]
        for st in range(nstep):
            Ks = [f0 if st == 0 else field(Ya, cs, hF)]
            for s in range(1, 12):
                acc = 0
                for j in range(s):
                    if A_[s][j] != 0:
                        acc = acc + A_[s][j] * Ks[j]
                Ks.append(field(Ya + hmul(h, acc), cs, hF))
            acc = 0
            for s in range(12):
                if B_[s] != 0:
                    acc = acc + B_[s] * Ks[s]
            Ya = Ya + hmul(h, acc)
            if (st + 1) % every == 0:
                samples.append(Ya)
        Xi = [ev(HT['Xi'], comps(y), cs).re() for y in samples]
        K, g, Q, Q1, J = (D(Ya[:, i]) for i in range(5))
        Kb = K.conj()
        rows = [Xi[i] - Xi[0] for i in range(1, ns + 1)]
        rows += [(Kb*g).re(), (Kb*Kb*Q).re(), D((Kb*Kb*Q1).a.imag.astype(complex)), J.re()]
        if deflate:
            fac = kn2.inv() + 1.0
            rows = [r * fac for r in rows]
        R = np.stack([r.a for r in rows], axis=0).real          # (M, 1+n, B)
    kn = np.sqrt(np.abs(kn2.a[0].real))
    if want_orbit:
        return R[:, 0].T, kn, np.stack([s[0] for s in samples]), np.stack([x.a[0].real for x in Xi])
    return R[:, 0].T, (R[:, 1:].transpose(2, 0, 1) if derivs else None), kn


def solve(U0, deflate=True, verbose=False):
    """two stages: 20 iterations with 48 steps, then 40 with 96 steps for the end points below 1e-3"""
    u, res, kn, alive = lm(U0, iters=20, deflate=deflate, verbose=verbose, nstep=48)
    ix = np.where(alive & (res < 1e-3))[0]
    if len(ix):
        u2, res2, kn2, alive2 = lm(u[ix], iters=40, deflate=deflate, verbose=verbose, nstep=96, lam0=1e-6)
        u[ix], res[ix], kn[ix], alive[ix] = u2, res2, kn2, alive2
    return u, res, kn, alive


def lm(u0, iters=40, deflate=True, verbose=False, nstep=NSTEP, lam0=1e-2):
    """Levenberg-Marquardt on the row-equilibrated system.  Returns u, scaled residual norm, |KC|, alive."""
    u = np.array(u0, float)
    B, n = u.shape
    r, J, kn = run(u, True, deflate, nstep)
    M = r.shape[1]
    alive = np.all(np.isfinite(r), axis=1) & np.all(np.isfinite(J.reshape(B, -1)), axis=1)
    alive &= np.max(np.abs(np.where(np.isfinite(r), r, 0.0)), axis=1) < 1e100
    J[~alive] = 0.0
    r[~alive] = 1.0
    D_ = 1 / np.maximum(np.sqrt(np.sum(J**2, axis=2)), 1e-300)
    cost = np.sum((r * D_)**2, axis=1)
    lam = np.full(B, lam0)
    done = ~alive
    for it in range(iters):
        act = np.where(~done)[0]
        if len(act) == 0:
            break
        Js = J[act] * D_[act][:, :, None]
        rs = r[act] * D_[act]
        U, s, Vt = np.linalg.svd(Js, full_matrices=False)
        c = np.einsum('bij,bi->bj', U, rs)
        la = lam[act][:, None] * s[:, :1]**2
        d = -np.einsum('bji,bj->bi', Vt, c * s / (s**2 + la))
        sc = np.max(np.abs(d) / (0.3 * (np.abs(u[act]) + 0.05)), axis=1)
        d = d / np.maximum(1.0, sc)[:, None]
        ut = u[act] + d
        ut[:, 8] = np.maximum(ut[:, 8], 0.05)
        rt, Jt, knt = run(ut, True, deflate, nstep)
        fin = np.all(np.isfinite(rt), axis=1) & np.all(np.isfinite(Jt.reshape(len(act), -1)), axis=1)
        fin &= np.max(np.abs(np.where(np.isfinite(rt), rt, 0.0)), axis=1) < 1e100
        ct = np.where(fin, np.sum((np.where(fin[:, None], rt, 0.0) * D_[act])**2, axis=1), np.inf)
        ok = ct < cost[act]
        a_ok = act[ok]
        u[a_ok] = ut[ok]
        r[a_ok] = rt[ok]
        J[a_ok] = Jt[ok]
        kn[a_ok] = knt[ok]
        D_[a_ok] = 1 / np.maximum(np.sqrt(np.sum(Jt[ok]**2, axis=2)), 1e-300)
        cost[a_ok] = np.sum((rt[ok] * D_[a_ok])**2, axis=1)
        lam[a_ok] = np.maximum(lam[a_ok] / 10, 1e-20)
        lam[act[~ok]] *= 6
        small = np.max(np.abs(d) / (np.abs(u[act]) + 0.05), axis=1) < 1e-11
        done[act[(lam[act] > 1e8) | (small & ok) | (np.sqrt(cost[act]) < 1e-12)]] = True
        done[act[np.any(np.abs(u[act]) > 80, axis=1)]] = True
        if verbose:
            print('  it %2d: active %d, median scaled residual %.2e, min %.2e' % (it, len(act), np.sqrt(np.median(cost[act])), np.sqrt(np.min(cost[act]))), flush=True)
    res = np.where(alive, np.sqrt(cost), np.inf)
    return u, res, kn, alive


def conic_u():
    import pts
    z, info = pts.conic()
    zf = [float(v) for v in z]
    k = zf[0]
    return np.array([zf[1]/k**2, zf[2]/k, zf[3]/k**2, zf[4]/k**2, zf[5]/k**2, zf[6], zf[7], zf[8]*k**2, float(info['T']) * k])


if __name__ == '__main__':
    mode = sys.argv[1]
    T0 = time.time()
    if mode == 'conic':
        uc = conic_u()
        print('conic, chart k = 1: u = (gam, bet, rho, hF, hFF, omF, lFF, lGG, T) =\n  %s' % np.array2string(uc, precision=10))
        for ns_ in (48, 96, 192):
            r, _, kn = run(uc[None], False, deflate=False, nstep=ns_)
            print('  %3d steps: max |Xi_4(t_i) - Xi_4(0)| = %.2e, arrival residuals %s, |KC| = %.4f' % (ns_, np.max(abs(r[0, :NS])), np.array2string(r[0, NS:], precision=2), kn[0]))
        t = time.time()
        run(np.repeat(uc[None], 200, axis=0), True)
        print('  200 orbits with Jacobians, %d steps: %.1f s' % (NSTEP, time.time() - t))
        # derivative check against central differences
        r, J, kn = run(uc[None], True, deflate=False, nstep=96)
        hh = 1e-6
        col = 5
        up, um = uc.copy(), uc.copy()
        up[col] += hh
        um[col] -= hh
        fd = (run(up[None], False, False, 96)[0][0] - run(um[None], False, False, 96)[0][0]) / (2 * hh)
        print('  dual-number column %d against central differences: max relative difference %.1e' % (col, np.max(abs(fd - J[0][:, col])) / np.max(abs(fd))))
        for ns_ in (96, 192):
            r, J, kn = run(uc[None], True, deflate=False, nstep=ns_)
            J = J[0]
            Dr = 1 / np.sqrt(np.sum(J**2, axis=1))
            Jrel = J * Dr[:, None] * np.abs(uc)[None, :]
            print('  %d steps, Jacobian %d x %d (dual numbers), rows scaled to norm 1, columns relative (d log u):' % ((ns_,) + J.shape))
            print('     all rows:              %s' % np.array2string(np.linalg.svd(Jrel, compute_uv=False), precision=3))
            print('     the %d Xi rows:         %s' % (NS, np.array2string(np.linalg.svd(Jrel[:NS], compute_uv=False), precision=3)))
            print('     the 4 arrival rows:    %s' % np.array2string(np.linalg.svd(Jrel[NS:], compute_uv=False), precision=3))
            Jn = Jrel[:, :8]
            print('     T fixed (8 columns):   %s' % np.array2string(np.linalg.svd(Jn, compute_uv=False), precision=3))
        U, s, Vt = np.linalg.svd(Jrel)
        print('  softest direction (d log of gam bet rho hF hFF omF lFF lGG T): %s' % np.array2string(Vt[-1], precision=3))
        print('  second softest: %s' % np.array2string(Vt[-2], precision=3))
        print('time %.0f s' % (time.time() - T0))
    elif mode == 'basin':
        eps, ntry = float(sys.argv[2]), int(sys.argv[3])
        seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        dfl = (sys.argv[5] != '0') if len(sys.argv) > 5 else True
        uc = conic_u()
        rng = np.random.default_rng(seed)
        U0 = uc[None] * (1 + eps * rng.normal(size=(ntry, 9)))
        u, res, kn, alive = solve(U0, deflate=dfl, verbose=len(sys.argv) > 6)
        dist = np.max(np.abs(u / uc[None] - 1), axis=1)
        back = (res < 1e-8) & (dist < 1e-2)
        print('basin of the conic, relative perturbation %g of all 9 unknowns, deflation %s: %d starts; end points with scaled '
              'residual < 1e-8 within 1e-2 of the conic: %d; other end points with scaled residual < %g: %d; dead %d   (%.0f s)'
              % (eps, dfl, ntry, back.sum(), CAND, ((res < CAND) & ~back).sum(), (~alive).sum(), time.time() - T0))
        for i in np.argsort(res):
            print('   res %.2e  |KC| %.3f  max relative distance to the conic %.2e  T %.4f' % (res[i], kn[i], dist[i], u[i, 8]))
    elif mode == 'scan':
        box, seed, nb, bs, outf = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        tmax = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9
        lo, hi = (np.array(v, float) for v in BOXES[box])
        rng = np.random.default_rng(seed)
        nstart = ncand = ndead = 0
        hist = np.zeros(16, int)
        with open(outf, 'a') as fh:
            for b in range(nb):
                U0 = lo + (hi - lo) * rng.random((bs, 9))
                u, res, kn, alive = solve(U0)
                nstart += bs
                ndead += int((~alive).sum())
                fin = res[np.isfinite(res)]
                hist += np.bincount(np.clip(np.floor(-np.log10(np.maximum(fin, 1e-15))), 0, 15).astype(int), minlength=16)
                for i in np.where(res < 1e-4)[0]:
                    ncand += 1
                    fh.write(json.dumps(dict(box=box, seed=seed, batch=b, u=u[i].tolist(), start=U0[i].tolist(), res=float(res[i]), kc=float(kn[i]))) + '\n')
                fh.flush()
                print('box %s seed %d batch %d: starts %d, dead %d, candidates %d, histogram of floor(-log10 res): %s  (%.0f s)'
                      % (box, seed, b + 1, nstart, ndead, ncand, hist.tolist(), time.time() - T0), flush=True)
                if time.time() - T0 > tmax:
                    print('time cap reached after %d batches; the counts above are what ran' % (b + 1))
                    break
        print('done: box %s seed %d starts %d dead %d candidates %d  %.0f s' % (box, seed, nstart, ndead, ncand, time.time() - T0))
