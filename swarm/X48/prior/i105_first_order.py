# Last updated 2026-11-27 08:55 by the prior-art checker of X48 (Claude Opus 5.5)
"""I105 first test: the first-order (g^1) system along X45's residue family kappa_6 = W2 = 0, e3_3 = 0, e4_4 = h^3 s.

The exact system S in X45's two-link coordinates (theorem.md), polynomial and integral at 65521, equivalent to stage 9
and F1..F5 on g != 0:
  28 stage-9 rows   f(b) + U D + V [row = (9,(4,0,1))],              D = (dk1 f - kappa [LAST]) / g,
  F1..F4            F_i(b) + V B_i - U J_i / 30,                      B_i = dk0' F_i / (30 g),
  F5                H(b) + V B5 - U J5 / 30 - beta T / 30,            beta = 2240 3600 h s,
  T                 g T - U P5.
Unknowns x: the 14 low coordinates, b (the 12 short columns), V, U, T; parameters h, g, s.  S = S0 + g S1 + O(g^2).
At a point x of S over O with g in m whose residue xbar is a smooth point of V(S0) of local dimension m, Hensel gives
x = x_R + g y with x_R on V(S0), hence  J(xbar) ybar + S1(xbar) = 0,  J the Jacobian of S0 (here relative to the
parameters h, s, which are fixed numbers).  So at smooth points the first-order system is necessary, and it is
inconsistent where rank [J | S1] > rank J.
This script: random F_p points of the family at fixed (h, s); rank J, rank [J | S1], the dimension of the family.
Modes (--orders): k >= 1 rank test and the slice solved to order k at --points random points of the family, for each
(H, S) pair and both branches U = 0, P5 = 0; 0: is the family all of V(S0) with kappa = W2 = 0 (guards e3_3, e4_4 - h^3 s,
U, P5, each must give [1]); -1: the order-2 obstruction along a random line of the family at the first (H, S) (gcd of the
numerators of the eight non-pivot residuals, against the pivot determinant).
Usage: swarm/sw run X48 swarm/X48/prior/i105_first_order.py [H S ...] [--orders k] [--points N] [--prime p] [--seed n]"""
import sys, argparse, random, hashlib, pickle
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'swarm/X45'))
sys.path.insert(0, str(ROOT/'swarm/M40'))
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, nmod_mat, Ordering
from audit import FREE, LAST, PIVOTS, load, parts
from m40_red import reduce_ff

ap = argparse.ArgumentParser()
ap.add_argument('hs', nargs='*', type=int, default=[3, 7])
ap.add_argument('--points', type=int, default=4)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--orders', type=int, default=1, help='solve the slice through the point order by order in g')
ap.add_argument('--prime', type=int, default=65521)
args = ap.parse_args()
random.seed(args.seed)
P = args.prime
CACHE = ROOT/'swarm/X48/scratch/i105_S.pkl'

names, Q, rows, om = load()
v, F, kap, p3, p5, k0dg, k1d, cf = parts(names, Q, rows, om)
g, h, s = v['pg'], v['ph'], v['ps']
lows = [n for n in names if n.startswith('e') and int(n[1]) <= 5]
short = [n for _, n in PIVOTS]
X = ['ph', 'pg', 'ps'] + lows + short + ['V', 'U', 'T']
ctxX = fmpq_mpoly_ctx.get(X, Ordering.degrevlex)
ix = {n: i for i, n in enumerate(X)}
drop = set(FREE) | {'e6_2', 'e7_1'}

def tr(f, keep_high=True):
    """f over names -> over X; drop monomials with a dropped high coordinate (f is affine in the highs)."""
    out = {}
    for e, c in f.to_dict().items():
        if any(a and (n in drop or n.startswith('e9_')) for n, a in zip(names, e)):
            continue
        ee = [0]*len(X)
        for n, a in zip(names, e):
            if a:
                ee[ix[n]] = a
        out[tuple(ee)] = c
    return ctxX.from_dict(out)

def gdiv(f):
    q, r = divmod(f, g)
    assert not r
    return q

if CACHE.exists():
    with CACHE.open('rb') as fh:
        S = [ctxX.from_dict(d) for d in pickle.load(fh)]
else:
    Vx, Ux, Tx, gx, hx, sx = (ctxX.gens()[ix[n]] for n in ('V', 'U', 'T', 'pg', 'ph', 'ps'))
    S = []
    for lab, f in rows.items():
        if lab[0] >= 10:
            continue
        D = gdiv(k1d(f) - (kap if lab == LAST else 0))
        S.append(tr(f) + Ux*tr(D) + (Vx if lab == LAST else 0))
    a, b_, c, d = (v['e3_%d' % i] for i in range(4))
    Xq = h*b_ + 5*h*c - 18*s*a - d - g*s
    om0 = cf(om)
    alpha = [0, 0, 1200, -4800*(h + 2*s), -400*om0]
    beta = 2240*3600*h*s
    for i, f in enumerate(F):
        q, r = divmod(k0dg(f), 30*g)
        assert not r
        delta = kap*k0dg(f) - 30*g*k1d(f)
        J, r = divmod(delta - g*cf(delta, 1), g*g)
        assert not r
        J = J + alpha[i]*Xq
        e = tr(f) + Vx*tr(q) - Ux*tr(J)/30
        if i == 4:
            e = e - tr(beta)*Tx/30
        S.append(e)
    S.append(gx*Tx - Ux*tr(p5))
    with CACHE.open('wb') as fh:
        pickle.dump([f.to_dict() for f in S], fh)
print('S:', len(S), 'equations; terms', [len(f) for f in S][-8:], flush=True)

# reduce mod p, split in g
ctxP = nmod_mpoly_ctx.get(X, P, Ordering.degrevlex)
def red(f):
    return ctxP.from_dict({e: int(c.p)*pow(int(c.q), -1, P) % P for e, c in f.to_dict().items()})
gi = ix['pg']
def gco(f, k):
    return ctxP.from_dict({e[:gi]+(0,)+e[gi+1:]: c for e, c in f.to_dict().items() if e[gi] == k})
Sp = [red(f) for f in S]
S0 = [gco(f, 0) for f in Sp]
S1 = [gco(f, 1) for f in Sp]
kapP = red(tr(kap)); p5P = red(tr(p5))
from wzero import coefficients
W2 = gco(red(tr(cf(coefficients()[2]))), 0)
xs = lows + short + ['V', 'U', 'T']
G = dict(zip(X, ctxP.gens()))
print('S0 nonzero', sum(1 for f in S0 if f), 'S1 nonzero', sum(1 for f in S1 if f), flush=True)

def at(f, vals):
    """evaluate f at a dict of numbers (all variables)"""
    if not f:
        return 0
    c = f.compose(*[ctxP.constant(vals[n]) for n in X])
    return int(c.coefficient(0)) if c else 0

for H, Sv in (zip(args.hs[0::2], args.hs[1::2]) if args.orders >= 1 else []):
    for branch in ('U', 'P5'):
        sub = [G[n] if n not in ('ph', 'pg', 'ps') else ctxP.constant({'ph': H, 'pg': 0, 'ps': Sv}[n]) for n in X]
        cut = [G['e3_3'], G['e4_4'] - H**3*Sv, kapP, W2, G['U'] if branch == 'U' else p5P]
        sysF = [f.compose(*sub) for f in S0 + cut]
        R = reduce_ff([f for f in sysF if f], ctxP, units=(), param_pivots=False, verbose=False)
        left = [f for f in R['polys'] if f]
        elimd = [e[0] for e in R['elim']]
        freev = [n for n in xs if n not in elimd]
        print('(h,s)=(%d,%d) branch %s: eliminated %d, remaining equations %d, free %s'
              % (H, Sv, branch, len(elimd), len(left), freev), flush=True)
        if left:
            print('  remaining', [(len(f), f.total_degree(), [n for n, d in zip(X, f.degrees()) if d]) for f in left[:6]], flush=True)
            continue
        for t in range(args.points):
            vals = {'ph': H, 'pg': 0, 'ps': Sv}
            for n in freev:
                vals[n] = random.randrange(P)
            for n, num, piv in reversed(R['elim']):
                vals[n] = at(num, {**{m: vals.get(m, 0) for m in X}}) * pow(at(piv, {m: vals.get(m, 0) for m in X}), -1, P) % P
            res = [at(f, vals) for f in S0 + cut]
            assert not any(res), 'not a point of the family'
            # Jacobian of S0 in x (relative) and in x, h, s (absolute); S1 at the point
            cols_rel = xs
            cols_abs = xs + ['ph', 'ps']
            def jac(cols):
                return [[at(f.derivative(ix[n]), vals) if f else 0 for n in cols] for f in S0]
            Jr = jac(cols_rel); Ja = jac(cols_abs)
            s1 = [at(f, vals) for f in S1]
            rk = lambda M: nmod_mat(M, P).rank()
            rr, ra = rk(Jr), rk(Ja)
            rr1 = rk([row + [c] for row, c in zip(Jr, s1)])
            ra1 = rk([row + [c] for row, c in zip(Ja, s1)])
            print('  point %d: n=%d, rank J_rel %d, rank [J_rel|S1] %d; rank J_abs %d, rank [J_abs|S1] %d; free dim %d'
                  % (t, len(xs), rr, rr1, ra, ra1, len(freev)), flush=True)

            if args.orders < 2:
                continue
            # The slice through the point: h, s and the free coordinates fixed; the 26 others as series in g.
            ctxg = nmod_mpoly_ctx.get(('g',), P, Ordering.lex)
            gg = ctxg.gens()[0]
            J26 = [[at(f.derivative(ix[n]), vals) if f else 0 for n in elimd] for f in S0]
            assert nmod_mat(J26, P).rank() == len(elimd)
            ys = []
            obstructed = None
            for k in range(1, args.orders + 1):
                subs = []
                for n in X:
                    if n == 'pg':
                        subs.append(gg)
                    elif n in elimd:
                        e = ctxg.constant(vals[n])
                        for i, y in enumerate(ys, 1):
                            e += y[n]*gg**i
                        subs.append(e)
                    else:
                        subs.append(ctxg.constant(vals[n]))
                Rk = []
                for f in Sp:
                    c = f.compose(*subs)
                    Rk.append(int(c.coefficient_dict().get((k,), 0)) if hasattr(c, 'coefficient_dict') else
                              int(dict(c.to_dict()).get((k,), 0)))
                M = nmod_mat([row + [(-r) % P] for row, r in zip(J26, Rk)], P)
                Rr, rank = M.rref()
                if rank > len(elimd):
                    obstructed = k
                    print('    order %d: OBSTRUCTED (rank [J|R] = %d > %d)' % (k, rank, len(elimd)), flush=True)
                    break
                y = {n: int(Rr[i, len(elimd)]) for i, n in enumerate(elimd)}
                ys.append(y)
                print('    order %d: consistent' % k, flush=True)

if args.orders == 0:
    # Is the family all of V(S0) with kappa = W2 = 0?  Residue system without the cuts e3_3, e4_4 - h^3 s, U, P5.
    from qslib import msolve
    for H, Sv in zip(args.hs[0::2], args.hs[1::2]):
        sub = [G[n] if n not in ('ph', 'pg', 'ps') else ctxP.constant({'ph': H, 'pg': 0, 'ps': Sv}[n]) for n in X]
        sysR = [f.compose(*sub) for f in S0 + [kapP, W2]]
        R = reduce_ff([f for f in sysR if f], ctxP, units=(), param_pivots=False, verbose=False)
        left = [f for f in R['polys'] if f]
        used = [n for i, n in enumerate(X) if any(f.degrees()[i] > 0 for f in left)]
        print('(h,s)=(%d,%d): V(S0) with kappa = W2 = 0: %d equations left in %s' % (H, Sv, len(left), used), flush=True)
        def image(f):
            for n, num, piv in R['elim']:
                i = ix[n]
                d = f.degrees()[i]
                if d > 0:
                    f = sum((c*num**k*piv**(d-k) for k, c in __import__('m40_red')._coeffs_in(f, i, ctxP).items()), ctxP.constant(0))
            return f
        for name, gpoly in [('e3_3', G['e3_3']), ('e4_4-h^3s', G['e4_4'] - H**3*Sv), ('U', G['U']), ('P5', p5P.compose(*sub)), ('V', G['V']), ('T', G['T'])]:
            gq = image(gpoly)
            if not gq:
                print('  %s vanishes identically after the eliminations' % name, flush=True)
                continue
            u2 = sorted(set(used) | {n for i, n in enumerate(X) if gq.degrees()[i] > 0}, key=X.index)
            path = ROOT/'swarm/X48/scratch'/('i105_cover_%d_%d_%s.ms' % (H, Sv, name.replace('^', '').replace('-', 'm')))
            w = msolve.write_input(path, left, P, u2, guards=[gq])
            r = msolve.run_msolve(path, mode='g2', linalg=2, threads=4, timeout=300, max_rss_gb=2.6)
            print('  guard %s != 0: %s' % (name, r.summary()), flush=True)

if args.orders == -1:
    # The order-2 obstruction along a random line of the family at (h, s): is its zero set a hypersurface of F?
    import time
    H, Sv = args.hs[0], args.hs[1]
    sub = [G[n] if n not in ('ph', 'pg', 'ps') else ctxP.constant({'ph': H, 'pg': 0, 'ps': Sv}[n]) for n in X]
    cut = [G['e3_3'], G['e4_4'] - H**3*Sv, kapP, W2, G['U']]
    R = reduce_ff([f for f in (f.compose(*sub) for f in S0 + cut) if f], ctxP, units=(), param_pivots=False, verbose=False)
    elimd = [e[0] for e in R['elim']]
    freev = [n for n in xs if n not in elimd]
    f0 = {n: random.randrange(P) for n in freev}
    f1 = {n: random.randrange(P) for n in freev}
    ctxg = nmod_mpoly_ctx.get(('g',), P, Ordering.lex)
    gg = ctxg.gens()[0]
    def obstruction(t):
        vals = {'ph': H, 'pg': 0, 'ps': Sv}
        for n in freev:
            vals[n] = (f0[n] + t*f1[n]) % P
        for n, num, piv in reversed(R['elim']):
            vals[n] = at(num, {m: vals.get(m, 0) for m in X}) * pow(at(piv, {m: vals.get(m, 0) for m in X}), -1, P) % P
        J = [[at(f.derivative(ix[n]), vals) if f else 0 for n in elimd] for f in S0]
        s1 = [at(f, vals) for f in S1]
        JI = nmod_mat([J[i] for i in I], P)
        det = int(JI.det())
        if det == 0:
            return None
        y1 = JI.solve(nmod_mat([[(-s1[i]) % P] for i in I], P))
        r1 = [(s1[j] + sum(int(J[j][c])*int(y1[c, 0]) for c in range(len(elimd)))) % P for j in range(len(S0))]
        assert not any(r1), 'first order inconsistent on the line'
        subs = []
        for n in X:
            if n == 'pg':
                subs.append(gg)
            elif n in elimd:
                subs.append(ctxg.constant(vals[n]) + int(y1[elimd.index(n), 0])*gg)
            else:
                subs.append(ctxg.constant(vals[n]))
        R2 = []
        for f in Sp:
            c = f.compose(*subs)
            R2.append(int(dict(c.to_dict()).get((2,), 0)))
        y2 = JI.solve(nmod_mat([[(-R2[i]) % P] for i in I], P))
        res = [(R2[j] + sum(int(J[j][c])*int(y2[c, 0]) for c in range(len(elimd)))) % P for j in range(len(S0))]
        return [r*pow(det, 3, P) % P for r in res], det
    # choose the 26 pivot rows I at a random point
    vals = None
    t0 = random.randrange(P)
    tmp = {'ph': H, 'pg': 0, 'ps': Sv}
    for n in freev:
        tmp[n] = (f0[n] + t0*f1[n]) % P
    for n, num, piv in reversed(R['elim']):
        tmp[n] = at(num, {m: tmp.get(m, 0) for m in X}) * pow(at(piv, {m: tmp.get(m, 0) for m in X}), -1, P) % P
    J = [[at(f.derivative(ix[n]), tmp) if f else 0 for n in elimd] for f in S0]
    Rr, rank = nmod_mat([list(r) for r in zip(*J)], P).rref()     # pivot columns of J^T = independent rows of J
    I = []
    for i in range(rank):
        for c in range(len(S0)):
            if int(Rr[i, c]):
                I.append(c); break
    assert len(I) == 26
    others = [j for j in range(len(S0)) if j not in I]
    print('pivot rows', I, 'other rows', others, flush=True)
    clock = time.time()
    pts, dets, vals_by_row = [], [], {j: [] for j in others}
    N = args.points
    for k in range(N):
        t = random.randrange(P)
        o = obstruction(t)
        if o is None:
            continue
        pts.append(t)
        dets.append(o[1])
        for j in others:
            vals_by_row[j].append(o[0][j])
        if k == 0:
            print('one point: %.1f s' % (time.time() - clock), flush=True)
    # interpolate each row's numerator on all but the last 20 points; check on those
    from flint import nmod_poly
    def interp(xs_, ys_):
        # Newton form
        n = len(xs_)
        coef = list(ys_)
        for j in range(1, n):
            for i in range(n-1, j-1, -1):
                coef[i] = (coef[i]-coef[i-1])*pow(xs_[i]-xs_[i-j], -1, P) % P
        poly = nmod_poly([coef[-1]], P)
        for i in range(n-2, -1, -1):
            poly = poly*nmod_poly([(-xs_[i]) % P, 1], P) + coef[i]
        return poly
    polys = []
    for j in others:
        p_ = interp(pts[:-20], vals_by_row[j][:-20])
        ok = all(int(p_(x)) == y for x, y in zip(pts[-20:], vals_by_row[j][-20:]))
        polys.append(p_)
        print('row', j, 'degree', p_.degree(), 'verified on 20 extra points' if ok else 'NOT VERIFIED (more points needed)', flush=True)
    gcd = polys[0]
    for p_ in polys[1:]:
        gcd = gcd.gcd(p_)
    print('gcd of the obstruction numerators along the line: degree', gcd.degree(), flush=True)
    if gcd.degree() > 0:
        print('factors', [(f.degree(), e) for f, e in gcd.factor()[1]], flush=True)
    dp = interp(pts[:-20], dets[:-20])
    print('det J_I along the line: degree', dp.degree(), 'verified' if all(int(dp(x)) == y for x, y in zip(pts[-20:], dets[-20:])) else 'NOT VERIFIED',
          'factors', [(f.degree(), e) for f, e in dp.factor()[1]], flush=True)
    q = gcd
    for f, e in dp.factor()[1]:
        while q.degree() > 0:
            qq, rr = divmod(q, f)
            if rr.degree() >= 0 and int(rr.degree()) >= 0 and any(int(c) for c in rr.coeffs()):
                break
            q = qq
    print('gcd with the det(J_I) factors removed: degree', q.degree(), [(f.degree(), e) for f, e in q.factor()[1]] if q.degree() > 0 else '', flush=True)
