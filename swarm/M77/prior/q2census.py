"""M77 prior-art check (I48): the stage-10 second-order class at the nine normalized resonant backgrounds, mod p.

At each F_p-rational point y* = (h0, g0, a2..a6) of X41's constructed degree-9 family (P(a2) = 0, a3 = -V/U, a4..a6 by
the pivots of swarm/X41/runs/candidate_presentation.json; P, U, V from runs/quadratic_elimination.json; equal to the
full normalized Sigma10 over Q(h0, g0), fact 90646929), with a7 random (a product coordinate, X41 REVIEW verdict 12):
    J = J10(y*) (55 x 19), v its kernel vector with v_s0 = 1, b = Q(v, v), DaJv = [d_(a_k) J v] (a2..a7),
    DhgJv = [d_h0 J v, d_g0 J v];
ranks r_J, r_Jb, r_fix = [J|DaJv], r_fixb (+ b), r_mov = [J|DaJv|DhgJv], r_movb (+ b): second.py's test, but with
the 1- and 2-jets tabulated once (q2build.py) and evaluated numerically.
'hit' = b in the span of [J|DaJv|DhgJv] (the class vanishes, (h0, g0) moving).

usage: q2census.py TABLE.pkl p MODE [args]
   MODE point h0 g0          all rational sheets over one (h0, g0)
   MODE plane [hmin hmax]    every (h0, g0) in F_p^2 off the guards (h0 in [hmin, hmax) if given)
   MODE line h0 g0 dh dg N   the points (h0 + t dh, g0 + t dg), t = 0..N-1
Prints one line per sheet (or per hit in plane mode) and a summary.
"""
import sys, os, json, pickle, time, random
import numpy as np
import sympy
from flint import nmod_mat, nmod_poly

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
X41 = os.path.join(ROOT, 'swarm', 'X41', 'runs')

tab, p, mode = sys.argv[1], int(sys.argv[2]), sys.argv[3]
D = pickle.load(open(tab, 'rb'))
yv, xs = D['yv'], D['xs']
NY, NX, NR = len(yv), len(xs), len(D['labels'])
rnd = random.Random(11)


def arr(terms, kind):
    if kind == 'J':
        I = np.array([t[0] for t in terms]); C1 = np.array([t[1] for t in terms]); C2 = None
        E = np.array([t[2] for t in terms], dtype=np.int64); C = np.array([t[3] % p for t in terms], dtype=np.int64)
    else:
        I = np.array([t[0] for t in terms]); C1 = np.array([t[1] for t in terms]); C2 = np.array([t[2] for t in terms])
        E = np.array([t[3] for t in terms], dtype=np.int64); C = np.array([t[4] % p for t in terms], dtype=np.int64)
    return I, C1, C2, E, C


JI, JC, _, JE, JK = arr(D['J'], 'J')
QI, QC1, QC2, QE, QK = arr(D['Q'], 'Q')
MAXE = int(max(JE.max(), QE.max())) + 1
# derivative tables of J in each y
DJ = []
for m in range(NY):
    sel = JE[:, m] > 0
    E2 = JE[sel].copy(); E2[:, m] -= 1
    DJ.append((JI[sel], JC[sel], E2, (JK[sel] * (JE[sel, m] % p)) % p))


def powtab(y):
    T = np.ones((NY, MAXE), dtype=np.int64)
    for k in range(NY):
        for e in range(1, MAXE):
            T[k, e] = (T[k, e - 1] * (y[k] % p)) % p
    return T


def monval(T, E, C):
    v = C.copy()
    for k in range(NY):
        v = (v * T[k, E[:, k]]) % p
    return v


def matJ(T, I, Cc, E, K):
    vals = monval(T, E, K)
    M = np.zeros((NR, NX), dtype=np.int64)
    np.add.at(M, (I, Cc), vals)
    return M % p


def parse(s, names):
    syms = sympy.symbols(names)
    P = sympy.Poly(sympy.sympify(s.replace('^', '**'), locals=dict(zip(names, syms))), *syms)
    out = []
    for mon, c in P.terms():
        c = sympy.Rational(c)
        out.append((mon, int(c.p), int(c.q)))
    return out


def ev(terms, vals):
    s = 0
    for mon, n, d in terms:
        t = n * pow(d, -1, p)
        for x, e in zip(vals, mon):
            t = t * pow(x, e, p)
        s += t
    return s % p


qe = json.load(open(os.path.join(X41, 'quadratic_elimination.json')))
cp = json.load(open(os.path.join(X41, 'candidate_presentation.json')))
N4 = ['h0', 'g0', 'a2v', 'a3v']
Pt = parse(qe['P'], ['h0', 'g0', 'a2v'])
Ut = parse(qe['U'], ['h0', 'g0', 'a2v'])
Vt = parse(qe['V'], ['h0', 'g0', 'a2v'])
Ft = parse(qe['F'], N4)
Gt = parse(qe['G'], N4)
piv = {}
for pv in cp['pivots']:
    if pv['variable'] in ('a4v', 'a5v', 'a6v'):
        piv[pv['variable']] = (parse(pv['numerator'], N4), parse(pv['denominator'], N4))
low = {k: parse(s, N4 + ['a4v']) for k, s in cp['low_numerators'].items()}
Pdeg = max(m[2] for m, n, d in Pt)


def Pcoeffs(h, g):
    c = [0] * (Pdeg + 1)
    for (eh, eg, ea), n, d in Pt:
        c[ea] = (c[ea] + n * pow(d, -1, p) * pow(h, eh, p) * pow(g, eg, p)) % p
    return c


def rank(cols):
    M = nmod_mat(NR, len(cols), [int(cols[j][i]) for i in range(NR) for j in range(len(cols))], p)
    return M.rank()


def in_a3(terms, h, g, a2):
    c = [0, 0, 0, 0, 0]
    for (eh, eg, ea, eb), n, d in terms:
        c[eb] = (c[eb] + n * pow(d, -1, p) * pow(h, eh, p) * pow(g, eg, p) * pow(a2, ea, p)) % p
    return nmod_poly(c, p)


def a3_values(h, g, a2):
    """the a3 with F = G = 0 over (h, g, a2): -V/U, or (U = 0) the F_p-roots of gcd(F, G) in a3"""
    U, V = ev(Ut, [h, g, a2]), ev(Vt, [h, g, a2])
    if U != 0:
        return [(-V * pow(U, -1, p)) % p]
    gc = in_a3(Ft, h, g, a2).gcd(in_a3(Gt, h, g, a2))
    out = []
    for fac, e in gc.factor()[1]:
        if fac.degree() == 1:
            co = fac.coeffs()
            out.append((-int(co[0]) * pow(int(co[1]), -1, p)) % p)
    return out


def sheet(h, g, a2, mult, a3):
    """returns a dict of ranks at the sheet over (h, g) through (a2, a3), or a reason string"""
    if ev(Ft, [h, g, a2, a3]) or ev(Gt, [h, g, a2, a3]):
        return 'FG!=0'
    a = [a2, a3]
    for nm in ('a4v', 'a5v', 'a6v'):
        nu, de = piv[nm]
        dv = ev(de, [h, g, a2, a3])
        if dv == 0:
            return 'den=0'
        a.append(ev(nu, [h, g, a2, a3]) * pow(dv, -1, p) % p)
    a.append(rnd.randrange(p))                         # a7: product coordinate
    y = [h % p, g % p] + a
    T = powtab(y)
    J = matJ(T, JI, JC, JE, JK)
    if DROP is not None:                    # h0 = 0 modulo the tail: the slice x_DROP = 0 (column removed)
        J[:, DROP] = 0
        Jd = np.delete(J, DROP, axis=1)
        Jm = nmod_mat(NR, NX - 1, [int(c) for c in Jd.flatten()], p)
        Xd, nul = Jm.nullspace()
        rJ = Jm.rank()
        if nul != 1:
            return {'y': y, 'mult': mult, 'rJ': rJ, 'nul': nul, 'note': 'kernel dim %d (tail dropped)' % nul}
        vv = [int(Xd[i, 0]) for i in range(NX - 1)]
        vv.insert(DROP, 0)
        v = np.array(vv, dtype=np.int64)
        return finish(h, g, a, a2, a3, y, mult, T, J, v, rJ, nul)
    Jm = nmod_mat(NR, NX, [int(c) for c in J.flatten()], p)
    X, nul = Jm.nullspace()
    rJ = Jm.rank()
    if nul != 1:
        return {'y': y, 'mult': mult, 'rJ': rJ, 'nul': nul, 'note': 'kernel dim %d' % nul}
    v = np.array([int(X[i, 0]) for i in range(NX)], dtype=np.int64)
    return finish(h, g, a, a2, a3, y, mult, T, J, v, rJ, nul)


def finish(h, g, a, a2, a3, y, mult, T, J, v, rJ, nul):
    if v[0] == 0:
        return {'y': y, 'mult': mult, 'rJ': rJ, 'nul': nul, 'note': 'v_s0 = 0'}
    v = (v * pow(int(v[0]), -1, p)) % p
    # sanity: X41's low-normal relations (C): 12 g0 v_x = low numerator
    for k, xn in (('s1v', 's1v'), ('nr2', 'nr2'), ('nr3', 'nr3')):
        lhs = (12 * g * int(v[xs.index(xn)])) % p
        rhs = ev(low[k], [h, g, a2, a3, a[2]])
        if lhs != rhs:
            return {'y': y, 'mult': mult, 'rJ': rJ, 'nul': nul, 'note': 'low relation %s fails' % k}
    qv = monval(T, QE, QK)
    b = np.zeros(NR, dtype=np.int64)
    np.add.at(b, QI, (qv * v[QC1] % p) * v[QC2] % p)
    b %= p
    Jcols = [J[:, j] for j in range(NX) if j != DROP]
    Dv = []
    for m in range(NY):
        I, Cc, E2, K2 = DJ[m]
        DM = matJ(T, I, Cc, E2, K2)
        Dv.append(DM.dot(v) % p)
    Da, Dhg = Dv[2:], Dv[:2]
    r = {'y': y, 'mult': mult, 'rJ': rJ, 'nul': nul,
         'rJb': rank(Jcols + [b]),
         'rfix': rank(Jcols + Da), 'rfixb': rank(Jcols + Da + [b]),
         'rmov': rank(Jcols + Da + Dhg), 'rmovb': rank(Jcols + Da + Dhg + [b])}
    r['hit'] = r['rmovb'] == r['rmov']
    r['hitfix'] = r['rfixb'] == r['rfix']
    r['note'] = ''
    if COMP:
        r['M'] = Jcols + Da
        r['b'] = b
    return r


COMP = os.environ.get('COMP', '') == '1'
COMPV = int(os.environ.get('COMPV', '0'))       # print the points with more than COMPV vanishing components
REF = {}


def greedy(cols, rows=None):
    """indices of a maximal independent subset of the columns (in order)"""
    keep = []
    for j in range(len(cols)):
        cand = keep + [j]
        M = nmod_mat(NR, len(cand), [int(cols[c][i]) for i in range(NR) for c in cand], p)
        if M.rank() == len(cand):
            keep = cand
    return keep


def components(r):
    """the residual of b modulo the columns C0 on the rows R0 (fixed at the first sheet): b - M_C0 M[R0,C0]^-1 b[R0]
    on the rows outside R0, or None where M[R0, C0] is singular"""
    M, b = r['M'], r['b']
    if not REF:
        C0 = greedy(M)
        rowsT = [np.array([M[c][i] for c in C0]) for i in range(NR)]
        R0 = []
        for i in range(NR):
            cand = R0 + [i]
            A = nmod_mat(len(cand), len(C0), [int(M[c][k]) for k in cand for c in C0], p)
            if A.rank() == len(cand):
                R0 = cand
        REF['C0'], REF['R0'] = C0, R0
        print('reference: C0 %s, R0 %s' % (C0, R0), flush=True)
    C0, R0 = REF['C0'], REF['R0']
    A = nmod_mat(len(R0), len(C0), [int(M[c][k]) for k in R0 for c in C0], p)
    if len(R0) != len(C0) or A.det() == 0:
        return None
    z = A.solve(nmod_mat(len(R0), 1, [int(b[k]) for k in R0], p))
    zz = [int(z[i, 0]) for i in range(len(C0))]
    res = []
    for i in range(NR):
        if i in R0:
            continue
        val = (int(b[i]) - sum(int(M[c][i]) * zz[t] for t, c in enumerate(C0))) % p
        res.append(val)
    return res


DROP = xs.index(os.environ['DROP']) if os.environ.get('DROP') else None    # e.g. DROP=ni7 on h0 = 0
NOGUARD = os.environ.get('NOGUARD', '') == '1'      # special lines: no chart guard, degree drops allowed


def guard(h, g):
    if NOGUARD:
        return g % p != 0
    return (h * g * (g + 8 * h) * (g + 16 * h) * (g - 2 * h) * (g - 8 * h) * (6 * h + g)) % p != 0


def over(h, g):
    c = Pcoeffs(h, g)
    while c and c[-1] == 0:
        c.pop()
    if len(c) < Pdeg + 1 and not NOGUARD:
        return 'deg drop', []
    if not c:
        return 'P = 0', []
    f = nmod_poly(c, p)
    roots = []
    for fac, e in f.factor()[1]:
        if fac.degree() == 1:
            co = fac.coeffs()
            roots.append(((-int(co[0]) * pow(int(co[1]), -1, p)) % p, e))
    return 'ok', roots


def fmt(r):
    if isinstance(r, str):
        return r
    if 'rfix' not in r:
        return 'y=%s mult %d rJ %d nul %d %s' % (r['y'], r['mult'], r['rJ'], r['nul'], r['note'])
    return 'y=%s mult %d ranks J %d/%d fix %d/%d mov %d/%d %s%s' % (
        r['y'], r['mult'], r['rJ'], r['rJb'], r['rfix'], r['rfixb'], r['rmov'], r['rmovb'],
        'HIT' if r['hit'] else 'obstructed', ' (fixed: HIT)' if r['hitfix'] and not r['hit'] else '')


t0 = time.time()
if mode == 'point':
    h, g = int(sys.argv[4]) % p, int(sys.argv[5]) % p
    st, roots = over(h, g)
    print('(h0, g0) = (%s, %s) mod %d: %s, %d rational sheets' % (sys.argv[4], sys.argv[5], p, st, len(roots)))
    for a2, e in roots:
        for a3 in a3_values(h, g, a2):
            print('  ', fmt(sheet(h, g, a2, e, a3)), flush=True)
    print('%.1fs' % (time.time() - t0))
else:
    if mode == 'plane':
        lo, hi = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, p)
        pts = [(h, g) for h in range(lo, hi) for g in range(p)]
    else:
        h0, g0, dh, dg, N = map(int, sys.argv[4:9])
        pts = [((h0 + t * dh) % p, (g0 + t * dg) % p) for t in range(N)]
    stats = {'pairs': 0, 'guarded': 0, 'degdrop': 0, 'sheets': 0, 'simple': 0, 'multiple': 0, 'hit': 0,
             'hitfix': 0, 'odd': 0}
    prof = {}
    compzero = {}
    for h, g in pts:
        stats['pairs'] += 1
        if not guard(h, g):
            stats['guarded'] += 1
            continue
        st, roots = over(h, g)
        if st != 'ok':
            stats['degdrop'] += 1
            continue
        for a2, e, a3 in [(a2, e, a3) for a2, e in roots for a3 in a3_values(h, g, a2)]:
            stats['sheets'] += 1
            stats['simple' if e == 1 else 'multiple'] += 1
            r = sheet(h, g, a2, e, a3)
            if isinstance(r, str) or 'rfix' not in r:
                stats['odd'] += 1
                print('ODD (%d, %d) a2=%d a3=%d mult %d: %s' % (h, g, a2, a3, e, fmt(r)), flush=True)
                continue
            key = (e, r['rJ'], r['rJb'], r['rfix'], r['rfixb'], r['rmov'], r['rmovb'])
            prof[key] = prof.get(key, 0) + 1
            if r['hit'] or r['hitfix'] or e > 1:
                print('(%d, %d) %s' % (h, g, fmt(r)), flush=True)
            stats['hit'] += r['hit']
            stats['hitfix'] += r['hitfix']
            if COMP and e == 1:
                res = components(r)
                if res is None:
                    stats['singref'] = stats.get('singref', 0) + 1
                else:
                    zc = [i for i, x in enumerate(res) if x == 0]
                    if COMPV and len(zc) > COMPV:
                        print('COMP (%d, %d) a2=%d: zero components %s; nonzero %s' % (
                            h, g, a2, zc, [(i, x) for i, x in enumerate(res) if x]), flush=True)
                    stats['nzero_hist'] = stats.get('nzero_hist', {})
                    stats['nzero_hist'][len(zc)] = stats['nzero_hist'].get(len(zc), 0) + 1
                    stats['ncomp'] = len(res)
                    for i in zc:
                        compzero[i] = compzero.get(i, 0) + 1
    print('summary p=%d %s: %s; %.1fs' % (p, mode, stats, time.time() - t0))
    if COMP:
        print('components that vanish (index: count over simple sheets):', dict(sorted(compzero.items())))
    print('rank profiles (mult, J, J|b, fix, fix|b, mov, mov|b): count')
    for k in sorted(prof):
        print('  ', k, prof[k])
