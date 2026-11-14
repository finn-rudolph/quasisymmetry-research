"""Exact (mod p) NON-SYMMETRIC class-(c) solution jets of low order, degree by degree.

Background: E, F (psi,s,t), b (psi,t), P = p'(psi), w = w0(psi) + int_0^t (b_psi + P) dt, Lambda (psi,s) with
Lambda(psi,0) = 0, c (psi,s) [form 'c'] or c = C(psi) [form 'B'];  W = w + Lambda.
Level l >= 0: the five second-order numerators at degree l and Raychaudhuri at degree l+1 are AFFINE in the
coefficients of degree D = l+2 (E,F,Lambda,c,b,w0) and of P at degree D-1; solved exactly mod p with random
choices for the free directions.  Level -1: Raychaudhuri at degree 0 (solved for one 1-jet coefficient).
Coefficients above the solved levels are random.  Returns the function series (S3) for m12lib.jets_from.
"""
import pickle
import numpy as np
import sympy as sp
from m12lib import S3, P, inv_mod, rref, kernel, monos3, monos2

_NUM = None


def load_num():
    global _NUM
    if _NUM is None:
        dat = pickle.load(open('swarm/M12/ext_sym.pkl', 'rb'))
        syms = sorted({str(x) for nm in dat['num'] for x in nm.free_symbols})
        f = sp.lambdify([sp.Symbol(s) for s in syms], dat['num'], modules=[{}], cse=True)
        _NUM = (syms, f)
    return _NUM


def assemble(cf, n):
    """cf: dict of coefficient dicts -> function series."""
    E = S3.zero(n); F = S3.zero(n); b = S3.zero(n); Pp = S3.zero(n); w0 = S3.zero(n); L = S3.zero(n); c = S3.zero(n)
    for (i, j, k), v in cf['E'].items():
        if i + j + k <= n:
            E.a[i, j, k] = v
    for (i, j, k), v in cf['F'].items():
        if i + j + k <= n:
            F.a[i, j, k] = v
    for (i, k), v in cf['b'].items():
        if i + k <= n:
            b.a[i, 0, k] = v
    for i, v in cf['P'].items():
        if i <= n:
            Pp.a[i, 0, 0] = v
    for i, v in cf['w0'].items():
        if i <= n:
            w0.a[i, 0, 0] = v
    for (i, j), v in cf['L'].items():
        if i + j <= n:
            L.a[i, j, 0] = v
    for (i, j), v in cf['c'].items():
        if i + j <= n:
            c.a[i, j, 0] = v
    wt = b.d(0) + Pp
    w = S3.zero(n)
    for k in range(n):
        w.a[:, :, k + 1] = wt.a[:, :, k] * inv_mod(k + 1) % P
    w.a[~S3.mask(n)] = 0
    W = w0 + w + L
    return {'E': E, 'F': F, 'b': b, 'W': W, 'C': c}


def residual(cf, n):
    from m12lib import jets_from
    syms, f = load_num()
    jets = jets_from(assemble(cf, n))
    return f(*[jets[s] for s in syms])


def top_vars(D, form):
    v = [('E', m) for m in monos3(D) if sum(m) == D] + [('F', m) for m in monos3(D) if sum(m) == D]
    v += [('b', (i, D - i)) for i in range(D + 1)] + [('w0', D), ('P', D - 1)]
    v += [('L', (i, D - i)) for i in range(D) if D - i >= 1]
    if form == 'c':
        v += [('c', (i, D - i)) for i in range(D + 1)]
    else:
        v += [('c', (D, 0))]
    return v


def eq_vector(res, l):
    """Taylor coefficients: second-order eqs at degree l, Raychaudhuri at degree l+1."""
    out = []
    for m in range(5):
        if l >= 0:
            out += [int(res[m].a[mo]) for mo in monos3(l) if sum(mo) == l]
    out += [int(res[5].a[mo]) for mo in monos3(l + 1) if sum(mo) == l + 1]
    return np.array(out, dtype=np.int64) % P


def setv(cf, var, val):
    nm, key = var
    cf[nm][key] = int(val) % P



def affine(cf, vars_, lev, nn):
    for var in vars_:
        setv(cf, var, 0)
    r0 = eq_vector(residual(cf, nn), lev)
    A = np.zeros((len(r0), len(vars_)), dtype=np.int64)
    for q, var in enumerate(vars_):
        setv(cf, var, 1)
        A[:, q] = (eq_vector(residual(cf, nn), lev) - r0) % P
        setv(cf, var, 0)
    return A, r0


def consistent(A, r0):
    aug = np.concatenate([A, (-r0 % P)[:, None]], axis=1)
    return rref(aug)[0] == rref(A)[0]


def solve_affine(A, r0, rng):
    aug = np.concatenate([A, (-r0 % P)[:, None]], axis=1)
    rk, piv, R = rref(aug)
    assert A.shape[1] not in piv
    x = np.zeros(A.shape[1], dtype=np.int64)
    for i, pc in enumerate(piv):
        x[pc] = R[i, -1]
    K = kernel(A)
    if K.shape[0]:
        coef = rng.integers(0, P, size=K.shape[0]).astype(np.int64)
        x = (x + coef @ K) % P
    return x, K


def apply(cf, vars_, x):
    for q, var in enumerate(vars_):
        setv(cf, var, x[q])


def solve_jets(levels, n, rng, form='c', base=None, sdep=True):
    """base: optional dict of initial coefficient dicts (e.g. from a seed) for degrees <= 1."""
    cf = {k: {} for k in ('E', 'F', 'b', 'P', 'w0', 'L', 'c')}
    r = lambda: int(rng.integers(1, P))
    # random everything up to degree n (higher degrees stay random = irrelevant for solved levels)
    for D in range(0, n + 1):
        for var in top_vars(D, form) if D >= 1 else [('E', (0, 0, 0)), ('F', (0, 0, 0)), ('b', (0, 0)),
                                                      ('w0', 0), ('c', (0, 0)), ('P', 0)]:
            if var[0] == 'P' and var[1] < 0:
                continue
            setv(cf, var, r())
        if not sdep:
            for nm in ('E', 'F'):
                for key in list(cf[nm]):
                    if key[1] > 0:
                        cf[nm][key] = 0
            for key in list(cf['L']):
                cf['L'][key] = 0
            for key in list(cf['c']):
                if key[1] > 0:
                    cf['c'][key] = 0
    if base:
        for nm, d in base.items():
            cf[nm].update(d)
    # level -1: Raychaudhuri at degree 0, affine in E_p (coefficient (1,0,0))?  solve by 3-point test
    for lev in range(-1, levels + 1):
        D = lev + 2
        nn = D + 1
        if lev == -1:
            var = ('E', (1, 0, 0))
            vals = []
            for x in (0, 1, 2):
                setv(cf, var, x)
                vals.append(int(eq_vector(residual(cf, nn), -1)[0]))
            a0, a1, a2 = vals
            assert (a2 - 2 * a1 + a0) % P == 0, 'Ray_0 not affine in E_p'
            slope = (a1 - a0) % P
            setv(cf, var, (-a0) * inv_mod(slope))
            assert eq_vector(residual(cf, nn), -1)[0] == 0
            continue
        vars_ = top_vars(D, form)
        A, r0 = affine(cf, vars_, lev, nn)
        rkA = rref(A)[0]
        ncond = len(r0) - rkA
        if not consistent(A, r0) and lev >= 1:
            # fix the obstruction with the free directions of the previous level (phi quadratic in them)
            Y = kernel(A.T.copy())                 # left kernel of A: obstruction functionals
            pv, pK, px = prev
            ok = False
            for attempt in range(40):
                coef = rng.integers(0, P, size=pK.shape[0]).astype(np.int64)
                if Y.shape[0] == 1:
                    j = int(rng.integers(0, pK.shape[0]))
                    vals = []
                    for lam in (0, 1, 2, 3):
                        cc = coef.copy(); cc[j] = lam
                        apply(cf, pv, (px + cc @ pK) % P)
                        for var in vars_:
                            setv(cf, var, 0)
                        vals.append(int(Y[0] @ eq_vector(residual(cf, nn), lev) % P))
                    f0, f1, f2, f3 = vals
                    assert (f3 - 3 * f2 + 3 * f1 - f0) % P == 0, 'obstruction not quadratic'
                    a2 = (f2 - 2 * f1 + f0) * inv_mod(2) % P
                    a1 = (f1 - f0 - a2) % P
                    a0 = f0
                    if a2 == 0:
                        if a1 == 0:
                            continue
                        lam = (-a0) * inv_mod(a1) % P
                    else:
                        disc = (a1 * a1 - 4 * a2 * a0) % P
                        sq = pow(disc, (P + 1) // 4, P)
                        if sq * sq % P != disc:
                            continue
                        lam = (-a1 + sq) * inv_mod(2 * a2) % P
                    cc = coef.copy(); cc[j] = lam
                    apply(cf, pv, (px + cc @ pK) % P)
                    A, r0 = affine(cf, vars_, lev, nn)
                    if consistent(A, r0):
                        ok = True
                        break
                else:
                    # k conditions, affine in the previous level's free coefficients (lev >= 2): solve linearly
                    m = pK.shape[0]

                    def phis(cc):
                        apply(cf, pv, (px + cc @ pK) % P)
                        for var in vars_:
                            setv(cf, var, 0)
                        return (Y @ eq_vector(residual(cf, nn), lev)) % P
                    z = np.zeros(m, dtype=np.int64)
                    f0 = phis(z)
                    G = np.zeros((Y.shape[0], m), dtype=np.int64)
                    for a in range(m):
                        e = z.copy(); e[a] = 1
                        G[:, a] = (phis(e) - f0) % P
                    tst = rng.integers(0, P, size=m).astype(np.int64)
                    assert not ((phis(tst) - f0 - G @ tst) % P).any(), 'obstruction not affine in previous level'
                    if not consistent(G, f0):
                        raise RuntimeError(f'level {lev}: {Y.shape[0]} conditions, rank {rref(G)[0]} in level-{lev - 1} freedom ({m}): stuck')
                    cc, _ = solve_affine(G, f0, rng)
                    apply(cf, pv, (px + cc @ pK) % P)
                    A, r0 = affine(cf, vars_, lev, nn)
                    ok = consistent(A, r0)
                    break
            if not ok:
                raise RuntimeError(f'level {lev}: could not fix the obstruction')
            print(f'  level {lev}: fixed {Y.shape[0]} obstruction condition using level {lev - 1} freedom', flush=True)
        x, K = solve_affine(A, r0, rng)
        apply(cf, vars_, x)
        prev = (vars_, K, x)
        chk = eq_vector(residual(cf, nn), lev)
        assert not chk.any(), 'level solve failed'
        print(f'  level {lev}: {len(r0)} eqs, {len(vars_)} unknowns, rank {rkA}, coker {ncond}, free {K.shape[0]}', flush=True)
    return cf


def background(levels, N, rng, form='c', sdep=True):
    n = N + 3
    cf = solve_jets(levels, n, rng, form, sdep=sdep)
    return assemble(cf, n), cf
