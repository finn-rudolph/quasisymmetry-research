"""M300: the vacuum conic, exact mod p: is it rigid among ALL level-<=4 solutions (16 unknowns, as rigid_modp.py)?

Exact input (M277, vacuum_point.py / vacuum_point.txt): A is a root of q (degree 20, irreducible over Q), s = om/n the
common root of h(A, s) and g(A, s), n^2 = Nsol(A, s) (X31's pp = 0 solved for N = n^2), om = s n, J = (om - n) A,
e = sqrt(A^2 - 1).  At a prime p = 1 mod 4 where q has a simple root and the square roots of n^2, A^2 - 1, A + e and
-1 exist, every choice of signs (i, n, e, k = sqrt(A + e)) gives an F_p point.  Its symmetry point kappa^2 = A + e is
built from the axis series, kappa^2 = A + e cos(2 om t), tau = J - om/kappa^2, with M126 Theorem 3(b)'s dictionary
a = +sigma, om0 = -n, hF = -n^2 (the choice selected in swarm/M277/review/m126_conic.txt).  The constants are then
solved mod p, linearly, as in M277's referee (review/m126_conic.py): (hFF, omF, omG) from M126's level-3 condition C3
and (hFFF, lFF, lFG, lGG) from its level-4 residuals w11, e03, e12, on the axis series at every order (affinity
asserted term by term; omG and lFG are solved, not imposed).  X64's state J is 0 on Fix.  Then rigid_modp.py's test:
c_k = 0 for k <= NMAX (positive control: checks the data, the dictionary and the constants), the three kernel
vectors, and the rank of the Jacobian of c_1..c_n in the 16 unknowns, at all 16 sign choices above one root of q.
Usage: swarm/sw run M300 swarm/M300/code/conic_modp.py [NMAX] [nprimes]
"""
import json
import random
import sys
import time

import numpy as np
import sympy as sp
from flint import nmod_poly
from sympy.ntheory.residue_ntheory import sqrt_mod

T0 = time.time()
SRC = 'swarm/M300/code/rigid_modp.py'
src = open(SRC).read()
R = {'__name__': 'rigid_modp_head'}
exec(compile(src[:src.index("d = json.load(open('swarm/M132")], SRC, 'exec'), R)   # helpers only, no main
NMAX = R['N']
NPTS = int(sys.argv[2]) if len(sys.argv) > 2 else 1
eng = R['eng']
VARS, PARS = R['VARS'], R['PARS']
M = 14                                      # axis series length


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ 1. structure of the export
def structure(key):
    pars, deg_np, deg_J = set(), 0, 0
    per = []
    for num, den, mons in eng.DATA[key]:
        pe, dj = {}, 0
        for v, e in mons:
            if v in PARS:
                pe[v] = pe.get(v, 0) + e
            elif v == 'J':
                dj += e
        pars |= set(pe)
        deg_np = max(deg_np, sum(e for v, e in pe.items() if v != 'hF'))
        deg_J = max(deg_J, dj)
        per.append((pe, dj))
    return pars, deg_np, deg_J, per


ST = {k: structure(k) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi')}
for k, (pars, dn, dj, _) in ST.items():
    log('export %-5s: constants %s, max degree in constants other than hF %d, max degree in J %d'
        % (k, sorted(pars, key=PARS.index), dn, dj))
# Q2 contains X64's state J (unknown along the axis), and at the symmetry point Q2, Qb2 give one equation only (the
# reversor).  So the constants are solved as in M277's referee (review/m126_conic.py), from M126's own polynomials,
# which contain no J: the level-3 condition C3 (affine in hFF, omF, omG) and the level-4 residuals w11, e03, e12
# (affine in hFFF, lFF, lFG, lGG), on the axis series at the symmetry point, every order.  omG and lFG are solved,
# not imposed.  J = 0 on Fix (as in engine A and rigid_modp.py).
sys.path.insert(0, 'swarm/M126/lane/code')
import level4  # noqa: E402
D126 = level4.compute(3, verbose=False)
P126 = {k: D126[k] for k in ('C3', 'w11', 'e03', 'e12')}
U3, U4 = ['hFF', 'omF', 'omG'], ['hFFF', 'lFF', 'lFG', 'lGG']
log('M126 polynomials: ' + ', '.join('%s %d terms' % (k, v.nterms()) for k, v in P126.items()))

# ------------------------------------------------------------------ 2. M277's exact vacuum point
A, Jx, nu, om, s, Nn = sp.symbols("A J nu om s N")
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
f = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
pp = sp.fraction(sp.together(f["pp"]))[0]
ppv = sp.expand(pp.subs({Jx: (om - nu) * A}).subs(om, s * nu))


def in_N(e):                                 # as swarm/M277/vacuum_point.py
    out = 1
    for a, b in sp.factor_list(e)[1]:
        if a != nu:
            out *= a ** b
    P = sp.Poly(sp.expand(out), nu)
    return sp.expand(sum(c * Nn ** (m[0] // 2) for m, c in zip(P.monoms(), P.coeffs())))


Nsol = sp.factor(sp.solve(in_N(ppv), Nn)[0])
log('Nsol(A, s) =', Nsol, '(%.0f s)' % (time.time() - T0))
txt = open('swarm/M277/vacuum_point.txt').read().splitlines()
h = sp.sympify(next(x for x in txt if x.startswith('h(A, s) = ')).split(' = ', 1)[1], locals={'A': A, 's': s})
g = sp.sympify(next(x for x in txt if x.startswith('g(A, s) = ')).split(' = ', 1)[1], locals={'A': A, 's': s})
q = sp.sympify(next(x for x in txt if x.startswith('q(A) = ')).split(' = ', 1)[1], locals={'A': A})
assert 'q irreducible over Q: True' in '\n'.join(txt)
# real check of the inputs against the 50-digit point of vacuum_point.txt
A0 = sp.Float('3.7481243052488845431594708108093524855216698768213', 50)
S0 = sp.Float('1.0850227682025682316313461367627901927099744213521', 50)
N0 = sp.Float('1.0497682502201351982314051355478588395388693304764', 50)
log('check at the real point: q = %.1e, h = %.1e, g = %.1e, Nsol - n^2 = %.1e'
    % (abs(q.subs(A, A0)), abs(h.subs({A: A0, s: S0})), abs(g.subs({A: A0, s: S0})),
       abs(Nsol.subs({A: A0, s: S0}) - N0)))
numN, denN = sp.fraction(Nsol)


def polymod(expr, gens):
    P = sp.Poly(expr, *gens)
    return [(m, sp.Rational(c)) for m, c in P.terms()]


QT = polymod(q, (A,))
HT, GT = sp.Poly(h, s), sp.Poly(g, s)
HC = [polymod(c, (A,)) for c in reversed(HT.all_coeffs())]
GC = [polymod(c, (A,)) for c in reversed(GT.all_coeffs())]
NT_, DT_ = polymod(numN, (A, s)), polymod(denN, (A, s))


def ev_terms(terms, vals, p):
    tot = 0
    for m, c in terms:
        t = c.p * pow(c.q, -1, p)
        for v, e in zip(vals, m):
            t = t * pow(v, e, p)
        tot += t
    return tot % p


def roots_mod(coeffs_low, p):
    return [(int(r), int(mu)) for r, mu in nmod_poly([int(c) % p for c in coeffs_low], p).roots()]


# ------------------------------------------------------------------ 3. series mod p
def series_ops(p):
    inv = lambda a: pow(int(a) % p, -1, p)  # noqa: E731

    def smul(a, b):
        out = [0] * M
        for i, x in enumerate(a):
            if x:
                for j in range(M - i):
                    out[i + j] = (out[i + j] + x * b[j]) % p
        return out

    def sinv(a):
        out = [0] * M
        out[0] = inv(a[0])
        for k in range(1, M):
            out[k] = -sum(a[j] * out[k - j] for j in range(1, k + 1)) * out[0] % p
        return out

    def ssqrt(a, r0):
        out = [0] * M
        out[0] = r0 % p
        i2 = inv(2 * r0)
        for k in range(1, M):
            out[k] = (a[k] - sum(out[j] * out[k - j] for j in range(1, k))) * i2 % p
        return out

    def sder(a):
        return [(k + 1) * a[k + 1] % p for k in range(M - 1)] + [0]

    def sint(a):
        return [0] + [a[k] * inv(k + 1) % p for k in range(M - 1)]

    def sexp(a):
        assert a[0] % p == 0
        out = [0] * M
        out[0] = 1
        da = sder(a)
        for k in range(1, M):
            out[k] = sum(da[j] * out[k - 1 - j] for j in range(k)) * inv(k) % p
        return out

    sc = lambda c: [c % p] + [0] * (M - 1)                          # noqa: E731
    sadd = lambda *xs: [sum(v) % p for v in zip(*xs)]               # noqa: E731
    ssc = lambda a, c: [x * c % p for x in a]                       # noqa: E731
    return dict(inv=inv, smul=smul, sinv=sinv, ssqrt=ssqrt, sder=sder, sint=sint, sexp=sexp, sc=sc, sadd=sadd, ssc=ssc)


def conic_series(p, ii, Av, ev, kv, nv, omv):
    """Axis series at the symmetry point (kappa^2 = A + e there) -> series of the 13 variables (J = 0 placeholder)."""
    o = series_ops(p)
    inv, smul, sinv, sder, sadd, ssc, sc = o['inv'], o['smul'], o['sinv'], o['sder'], o['sadd'], o['ssc'], o['sc']
    Jax = (omv - nv) * Av % p
    w2 = 2 * omv % p
    fact = 1
    c2 = [0] * M
    for j in range(M):
        if j:
            fact = fact * j % p
        if j % 2 == 0:
            c2[j] = (-1) ** (j // 2) * pow(w2, j, p) * inv(fact) % p
    kap2 = sadd(sc(Av), ssc(c2, ev))
    kap = o['ssqrt'](kap2, kv)
    assert all(x == y for x, y in zip(smul(kap, kap), kap2))
    ik2 = sinv(kap2)
    tau = sadd(sc(Jax), ssc(ik2, -omv))
    theta = o['sint'](tau)
    E, Ei = o['sexp'](ssc(theta, ii)), o['sexp'](ssc(theta, -ii))
    K, Kb = smul(kap, E), smul(kap, Ei)
    r = smul(sder(kap), sinv(kap))                                  # kappa'/kappa; a = +sigma = r/om
    om0 = -nv % p
    reQ = ssc(r, -(1 + om0 * inv(omv)) * inv(2))
    imQ = ssc(sadd(ssc(ik2, om0), ssc(tau, -1)), inv(2))
    Qt, Qtb = sadd(reQ, ssc(imQ, ii)), sadd(reQ, ssc(imQ, -ii))
    Q, Qb = smul(Qt, smul(E, E)), smul(Qtb, smul(Ei, Ei))
    gg = sadd(sder(K), ssc(smul(Kb, Q), 2))
    gb = sadd(sder(Kb), ssc(smul(K, Qb), 2))
    Q1, Qb1 = sder(Q), sder(Qb)
    hF = -nv * nv % p
    l2 = sadd(sder(gg), ssc(K, -hF), ssc(smul(gb, Q), 2))          # (L2): g' = hF K - 2 gb Q
    l2b = sadd(sder(gb), ssc(Kb, -hF), ssc(smul(gg, Qb), 2))
    ok2 = not any(l2[:M - 2]) and not any(l2b[:M - 2])
    X = [K, Kb, gg, gb, Q, Qb, Q1, Qb1, [0] * M, sinv(K), sinv(Kb), sinv(Q), sinv(Qb)]
    return X, sder(Q1), sder(Qb1), hF, ok2


def leaf(pd, cj, p):
    """polynomial in the constants (dict param exps -> coeff) at jets cj (list of 7 arrays)"""
    tot = np.zeros(len(cj[0]), np.int64)
    for pe, c in pd.items():
        v = np.zeros(len(cj[0]), np.int64)
        v[0] = 1
        for qj, e in zip(cj, pe):
            for _ in range(e):
                v = R['jmul'](v, qj, p)
        tot = (tot + c * v) % p
    return tot


def tape_series(tape, X, cj, p, nord):
    nj = len(cj[0])
    regs = [[None] * nord for _ in tape]
    for n in range(nord):
        for r, op in enumerate(tape):
            if op[0] == 'm':
                srcr, xs = regs[op[2]], X[op[1]]
                acc = np.zeros(nj, np.int64)
                for k in range(n + 1):
                    xk = xs[k]
                    if isinstance(xk, np.ndarray):
                        acc = (acc + R['jmul'](xk, srcr[n - k], p)) % p
                    elif xk:
                        acc = (acc + xk * srcr[n - k]) % p
                regs[r][n] = acc
            elif op[0] == 'a':
                regs[r][n] = (regs[op[1]][n] + regs[op[2]][n]) % p
            else:
                regs[r][n] = leaf(op[1], cj, p) if n == 0 else np.zeros(nj, np.int64)
    return regs[-1]


def solve_mod(rows, rhs, p):
    """unique solution of rows x = rhs mod p, or None; returns (x, rank, consistent)"""
    m, n = len(rows), len(rows[0])
    Aug = [[int(v) % p for v in r] + [int(b) % p] for r, b in zip(rows, rhs)]
    piv, rk = [], 0
    for c in range(n):
        pr = next((r for r in range(rk, m) if Aug[r][c]), None)
        if pr is None:
            continue
        Aug[rk], Aug[pr] = Aug[pr], Aug[rk]
        iv = pow(Aug[rk][c], -1, p)
        Aug[rk] = [x * iv % p for x in Aug[rk]]
        for r in range(m):
            if r != rk and Aug[r][c]:
                fct = Aug[r][c]
                Aug[r] = [(x - fct * y) % p for x, y in zip(Aug[r], Aug[rk])]
        piv.append(c)
        rk += 1
    consistent = all(Aug[r][n] == 0 for r in range(rk, m))
    if rk < n or not consistent:
        return None, rk, consistent
    x = [0] * n
    for i, c in enumerate(piv):
        x[c] = Aug[i][n]
    return x, rk, consistent


def run_point(p, ii, Av, sv, nv, ev, kv, H, TP, label):
    omv = sv * nv % p
    X, Q2a, Qb2a, hF, ok2 = conic_series(p, ii, Av, ev, kv, nv, omv)
    if not ok2:
        log('   %s: level-2 identity g\' = hF K - 2 gb Q FAILS: not a conic point of this dictionary' % label)
        return None
    o = series_ops(p)
    # series of M126's variables at s0 + t: K0, Kb0, g0, gb0, u0 = 1/K, ub0 = 1/Kb, Q_j = d^j Q/dt^j, Qb_j
    Sv = {'K0': X[0], 'Kb0': X[1], 'g0': X[2], 'gb0': X[3], 'u0': X[9], 'ub0': X[10]}
    d, db = X[4], X[5]
    for j in range(6):
        Sv['Q%d' % j], Sv['Qb%d' % j] = d, db
        d, db = o['sder'](d), o['sder'](db)
    nord = M - 5                              # jets up to Q4: valid orders 0 .. M - 5

    def peval(poly, fixed, unknowns):
        nj = 1 + len(unknowns)
        out = [np.zeros(nj, np.int64) for _ in range(nord)]
        for mono, cf in poly.d.items():
            cf = cf.numerator % p * pow(cf.denominator, -1, p) % p
            jet = np.zeros(nj, np.int64)
            jet[0] = 1
            ser = [1] + [0] * (M - 1)
            for v, e in mono:
                if v == 'I':
                    cf = cf * pow(ii, e, p) % p
                elif v in fixed:
                    cf = cf * pow(fixed[v] % p, e, p) % p
                elif v in unknowns:
                    assert e == 1 and jet[0] == 1, 'not affine in the unknowns'
                    jet = np.zeros(nj, np.int64)
                    jet[1 + unknowns.index(v)] = 1
                else:
                    for _ in range(e):
                        ser = o['smul'](ser, Sv[v])
            for n in range(nord):
                if ser[n]:
                    out[n] = (out[n] + (ser[n] * cf % p) * jet) % p
        return out

    def solve_stage(polys, fixed, unknowns):
        rows, rhs = [], []
        for nm in polys:
            for jt in peval(P126[nm], fixed, unknowns):
                rows.append([int(v) for v in jt[1:]])
                rhs.append(-int(jt[0]) % p)
        return solve_mod(rows, rhs, p), len(rows)

    cvals = {'hF': hF}
    (c3, rk3, cons3), n3 = solve_stage(['C3'], cvals, U3)
    if c3 is None:
        log('   %s: level-3 constants not determined (rank %d, consistent %s)' % (label, rk3, cons3))
        return None
    cvals.update(dict(zip(U3, c3)))
    (c4, rk4, cons4), n4 = solve_stage(['w11', 'e03', 'e12'], cvals, U4)
    if c4 is None:
        log('   %s: level-4 constants not determined (rank %d, consistent %s)' % (label, rk4, cons4))
        return None
    cvals.update(dict(zip(U4, c4)))
    c = [cvals[k] for k in PARS]
    x0 = [X[v][0] for v in range(9)]
    log('   %s: C3 on %d orders: rank %d, consistent; w11, e03, e12 on %d rows: rank %d, consistent; '
        'omG = %d, lFG = %d, hFFF = %d' % (label, n3, rk3, n4, rk4, cvals['omG'], cvals['lFG'], cvals['hFFF']))
    t = time.time()
    xi, Xs = R['coeffs'](R['jets'](x0 + c, p)[:9], R['jets'](x0 + c, p)[9:], p, ii, H, TP)
    vals = [int(xi[k][0]) for k in range(1, NMAX + 1)]
    Jm = np.array([xi[k][1:] for k in range(1, NMAX + 1)])
    flow = [int(Xs[v][1][0]) for v in range(9)] + [0] * 7
    rot = [ii * x0[0], -ii * x0[1], ii * x0[2], -ii * x0[3], 2 * ii * x0[4], -2 * ii * x0[5], 2 * ii * x0[6],
           -2 * ii * x0[7], 0] + [0] * 7
    wst = [1, 1, 2, 2, 1, 1, 2, 2, 4]
    wpa = [2, 2, 0, -1, 0, -1, -2]
    sca = [w * v for w, v in zip(wst, x0)] + [w * v for w, v in zip(wpa, c)]
    kern = [int(np.max(Jm.dot(np.array(vec, dtype=object) % p) % p)) for vec in (flow, rot, sca)]
    ranks = {n: R['rank_mod'](Jm[:n], p) for n in range(13, NMAX + 1)}
    log('   %s: point %s' % (label, x0 + c))
    log('      level 2 holds; constants %s; omG = lFG = 0: %s' % (cvals, cvals['omG'] == 0 and cvals['lFG'] == 0))
    log('      c_k mod p, k = 1..%d: all zero = %s' % (NMAX, all(v == 0 for v in vals)))
    log('      kernel residues (flow, rotation, scaling): %s' % kern)
    log('      rank of the Jacobian of c_1..c_n: %s   (%.0f s)' % (ranks, time.time() - t))
    return all(v == 0 for v in vals), kern, ranks


# ------------------------------------------------------------------ 4. primes
log('\nprimes p = 1 mod 4 from 10^6 with an F_p conic point (all square roots in F_p):')
done, p, tested = 0, 1000000, 0
summary = []
while done < NPTS and tested < 3000:
    p = int(sp.nextprime(p))
    if p % 4 != 1:
        continue
    tested += 1
    qlow = [0] * (sp.Poly(q, A).degree() + 1)
    for m, c in QT:
        qlow[m[0]] = c.p * pow(c.q, -1, p) % p
    rts = roots_mod(qlow, p)
    pts = []
    for Av, mu in rts:
        if mu != 1:
            continue
        hl = [ev_terms(t, [Av], p) for t in HC]
        gl = [ev_terms(t, [Av], p) for t in GC]
        common = sorted(set(r for r, _ in roots_mod(hl, p)) & set(r for r, _ in roots_mod(gl, p)))
        if hl[-1] == 0 and gl[-1] == 0:          # then s could reduce to infinity: not usable
            continue
        for sv in common:
            dN = ev_terms(DT_, [Av, sv], p)
            if dN == 0:
                continue
            Nv = ev_terms(NT_, [Av, sv], p) * pow(dN, -1, p) % p
            nv, ev = sqrt_mod(Nv, p), sqrt_mod((Av * Av - 1) % p, p)
            if not nv or not ev:
                continue
            kv = sqrt_mod((Av + ev) % p, p)
            if not kv:
                continue
            pts.append((Av, sv, len(common), nv, ev))
    if not pts:
        continue
    i0 = sqrt_mod(p - 1, p)
    log('p = %d (%d primes tested): q has %d roots mod p, all simple: %s; usable (A, s, number of common roots of h, g): '
        '%s; leading coefficients in s of h, g at A nonzero (s integral)'
        % (p, tested, len(rts), all(mu == 1 for _, mu in rts), [(a, s_, nc) for a, s_, nc, _, _ in pts]))
    for Av, sv, nc, nv0, ev0 in pts[:1]:
        for si in (1, -1):
            ii = si * i0 % p
            try:
                H = {k: R['horner'](R['gpoly'](eng.DATA[k], p, ii)) for k in ('Q2', 'Qb2', 'ImQQ3', 'Xi')}
            except AssertionError:
                log('   p divides a denominator of the export: skipped')
                break
            TP = {}
            for k in ('Q2', 'Qb2', 'ImQQ3'):
                TP[k] = []
                R['flatten'](H[k], TP[k])
            for sn in (1, -1):
                for se in (1, -1):
                    nv, ev = sn * nv0 % p, se * ev0 % p
                    k0 = sqrt_mod((Av + ev) % p, p)
                    for sk in (1, -1):
                        kv = sk * k0 % p
                        label = 'A = %d, s = %d, i = %d, n = %d, e = %d, k = %d' % (Av, sv, ii, nv, ev, kv)
                        out = run_point(p, ii, Av, sv, nv, ev, kv, H, TP, label)
                        summary.append((p, label, out))
            if si == 1:
                rnd = random.Random(p)
                xr = [rnd.randrange(1, p) for _ in range(16)]
                xir, _ = R['coeffs'](R['jets'](xr, p)[:9], R['jets'](xr, p)[9:], p, ii, H, TP)
                log('   control, random point: c_1..c_4 = %s' % [int(xir[k][0]) for k in range(1, 5)])
        done += 1

log('\nSUMMARY (p, signs, (c_k all zero, kernel residues, ranks)):')
for p_, lab, out in summary:
    if out is None:
        log('  p = %d, %s: not a solution point of the dictionary (see above)' % (p_, lab))
    else:
        log('  p = %d, %s: c_k = 0 %s, kernel %s, rank at n = 16, 20, %d: %s'
            % (p_, lab, out[0], out[1], NMAX, [out[2].get(n) for n in (16, 20, NMAX)]))
log('time %.0f s' % (time.time() - T0))
