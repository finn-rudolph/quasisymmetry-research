"""M65 s12: second engine for the certified E_T(R) point: "v(y) in Pi(y)" in JetSys (qslib.engines.jetsys, written
from the definition of the witness system, independent of M16 / M21 / M40's equation writers), following the recipe
of M56's referee (swarm/M56/REVIEW.md, verdict 1).

1. M40's jet map X0 (Taylor coefficients of (chi, u) of levels <= 8 as polynomials in the even kernel coordinates and
   (h, g, s)) is lifted to Q by CRT over a few 26-bit primes with a check prime (cached in work/x0_Q.pkl).  X0 only
   TRANSPORTS the jet: every JetSys residual below checks it.
2. The E_T point (runs/etcert_*.json) is re-polished on M56's Q-model at PREC bits (m65_et) and written as a JetSys
   jet X (chi by harmonic extension from the coefficients of the monomials with z-exponent <= 1).
3. Check A: all JetSys equations of level <= 8 vanish at X (level-9 unknowns are not in the model; they do not enter
   the Jacobian blocks used below).
4. Check B (parity transcription): at X the Jacobian has J[even row, odd column] = 0.
5. Check C: A_odd := J[:, odd unknowns of levels 3..9], c_P := J e_P, c_u := J e_u11 (e_P, e_u11: the normal-form
   directions of P and u11).  Gaussian elimination of A_odd (arb, PREC bits, numerical rank with a gap) leaves
   remainders r_P, r_u of the two columns on the non-pivot rows.  v in Pi  <=>  v_P r_P + v_u r_u = 0 while r_P, r_u
   are not 0 (then [A | c_P | c_u] has rank A + 1 and its kernel has (dP, du11)-part proportional to v).
usage: s12_jetsys.py ETCERT_JSON [PREC]
"""
import sys, os, json, time, pickle, math
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
import flint
from flint import fmpq, fmpz, arb, arb_mat
import m65_et as E
from qslib.engines.jetsys import JetSys

PARAMS = {'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}
CACHE = os.path.join(HERE, 'work', 'x0_Q.pkl')


def lift_x0(nprimes=5):
    from m40_engine import Model
    from m40_crt import primes_below, rat_rec
    ps = primes_below(2 ** 26, nprimes + 1)
    data = []
    for p in ps:
        M = Model(p, 9, verbose=False)
        B = M.build(0, 0, 0, params=PARAMS, verbose=False)
        X0 = [{tuple(int(x) for x in m): int(c) for m, c in f.to_dict().items()} for f in B['X0']]
        data.append(dict(X0=X0, names=B['names'], cols=[tuple(int(a) if not isinstance(a, str) else a for a in c) for c in M.S.cols],
                         mons=[tuple(int(a) for a in m) for m in M.R.mons],
                         free=[tuple(int(a) for a in m) for m in M.R.harmonic_basis()[2]]))
        print('   X0 mod %d built' % p, flush=True)
    d0 = data[0]
    for d in data[1:]:
        assert d['names'] == d0['names'] and d['cols'] == d0['cols'] and d['mons'] == d0['mons'] and d['free'] == d0['free']
    use, chk, pchk = data[:-1], data[-1], ps[-1]
    N = 1
    for p in ps[:-1]:
        N *= p
    out = []
    hmax = 0
    for i in range(len(d0['X0'])):
        res = {}
        for mon in set().union(*[set(d['X0'][i]) for d in data]):
            x, m = 0, 1
            for p, d in zip(ps[:-1], use):
                t = ((d['X0'][i].get(mon, 0) - x) * pow(m, -1, p)) % p
                x += m * t; m *= p
            fr = rat_rec(x, N)
            if fr is None or fr.denominator % pchk == 0 or (fr.numerator * pow(fr.denominator, -1, pchk) - chk['X0'][i].get(mon, 0)) % pchk:
                raise ValueError('CRT failed (more primes needed) at unknown %d' % i)
            if fr:
                res[mon] = fr
                hmax = max(hmax, len(str(abs(fr.numerator))), len(str(fr.denominator)))
        out.append(res)
    Q = dict(X0=out, names=d0['names'], cols=d0['cols'], mons=d0['mons'], free=d0['free'], primes=ps, hmax=hmax)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    pickle.dump(Q, open(CACHE, 'wb'))
    return Q


def l10(a):
    m, e = a.mid().man_exp()
    m = int(m)
    return float('-inf') if m == 0 else math.log10(abs(m)) + int(e) * math.log10(2)


def main():
    path = sys.argv[1]
    PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 2400
    tag = os.path.basename(path)[7:-5]
    log = open(os.path.join(HERE, 'runs', 'jetsys_%s.txt' % tag), 'w')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()
    t0 = time.time()
    out('# s12_jetsys %s, PREC %d; %s' % (path, PREC, time.strftime('%Y-%m-%d %H:%M')))
    if os.path.exists(CACHE):
        Q = pickle.load(open(CACHE, 'rb'))
    else:
        Q = lift_x0()
    out('X0 over Q: %d unknowns, %d terms, largest coefficient %d digits, primes %s (last = check) (%.0fs)'
        % (len(Q['X0']), sum(len(d) for d in Q['X0']), Q['hmax'], Q['primes'], time.time() - t0))
    # the point, polished on M56's model
    d = json.load(open(path))
    Mo = E.Model()
    h = E.F2q(Fraction(d['h']))
    z = [E.F2q(Fraction(x)) for x in d['z']]
    fun = lambda zz: Mo.sys_ET(zz, arb(h))
    z, conv, its, err = E.newton(fun, z, prec=PREC, tol=1e-300, maxit=6)
    flint.ctx.prec = PREC
    R, J, info = fun([arb(x) for x in z])
    vP, vu = info['v']
    g, s = z[54], z[55]
    names = Q['names']
    assert names == Mo.QM.names, 'name order differs'
    val = [arb(0)] * len(names)
    for k, i in enumerate(Mo.U):
        val[i] = arb(z[k])
    val[names.index('ph')], val[names.index('pg')], val[names.index('ps')] = arb(h), arb(g), arb(s)
    maxdeg = [0] * len(names)
    for dct in Q['X0']:
        for mon in dct:
            for i, e in enumerate(mon):
                maxdeg[i] = max(maxdeg[i], e)
    pw = [[arb(1)] for _ in names]
    for i in range(len(names)):
        for _ in range(maxdeg[i]):
            pw[i].append(pw[i][-1] * val[i])
    xv = []
    for dct in Q['X0']:
        tot = arb(0)
        for mon, c in dct.items():
            t = arb(fmpq(c.numerator, c.denominator))
            for i, e in enumerate(mon):
                if e:
                    t = t * pw[i][e]
            tot += t
        xv.append(tot)
    # JetSys jet
    JS = JetSys(9)
    X = [arb(0)] * JS.n
    chi = {}
    for i, c in enumerate(Q['cols']):
        if c[0] == 'chi':
            chi[Q['free'][c[2]]] = xv[i]
        else:
            m = Q['mons'][c[3]]
            X[JS.iu[c[2]][m]] = xv[i]
    # harmonic extension: chi[a, b, c] for c >= 2
    for deg in range(1, 10):
        for cz in range(2, deg + 1):
            for a in range(deg - cz, -1, -1):
                b = deg - cz - a
                t = (a + 2) * (a + 1) * chi.get((a + 2, b, cz - 2), arb(0)) + (b + 2) * (b + 1) * chi.get((a, b + 2, cz - 2), arb(0))
                chi[(a, b, cz)] = -t / (cz * (cz - 1))
    for m, v in chi.items():
        if sum(m) >= 1:
            X[JS.ic[m]] = v
    P, T, u11, u12, u21, kk = JS.second_jet(X)
    out('second jet read from the JetSys jet: P = %s, T = %s, u11 = %s, u12 = %s, u21 = %s, k = %s  (expected 0, -h, 0, h - g/2, 2s - h + g/2, 1)'
        % (P.str(8, radius=False), T.str(12, radius=False), u11.str(8, radius=False), u12.str(12, radius=False), u21.str(12, radius=False), kk.str(8, radius=False)))
    out('   h - g/2 = %s, 2s - h + g/2 = %s' % (arb(h - g / 2).str(12, radius=False), arb(2 * s - h + g / 2).str(12, radius=False)))
    # residual
    r = [arb(0)] * JS.m
    for e, c in JS.con:
        r[e] += int(c)
    for e, i, c in JS.lin:
        r[e] += int(c) * X[i]
    for e, i1, i2, c in JS.bil:
        r[e] += int(c) * X[i1] * X[i2]
    scale = max(abs(x) for x in X)
    bylev = {}
    for e in range(JS.m):
        L = int(JS.rowlev[e])
        bylev[L] = max(bylev.get(L, float('-inf')), l10(r[e]))
    out('Check A: log10 max |residual| per level: %s   (max |X| = 1e%.1f; %d equations)' %
        (' '.join('%d: %.0f' % (L, bylev[L]) for L in sorted(bylev)), l10(scale), JS.m))
    # Jacobian (dense arb)
    Jm = [[arb(0)] * JS.n for _ in range(JS.m)]
    for e, i, c in JS.lin:
        Jm[e][i] += int(c)
    for e, i1, i2, c in JS.bil:
        Jm[e][i1] += int(c) * X[i2]
        Jm[e][i2] += int(c) * X[i1]

    def odd(col):
        m = col[-1]
        par = (m[1] + m[2]) % 2
        if col[0] == 'chi' or col[1] == 0:
            return par == 0
        return par == 1
    oddc = [i for i, c in enumerate(JS.cols) if odd(c)]
    evenc = [i for i, c in enumerate(JS.cols) if not odd(c)]
    # the jet is invariant: odd coefficients vanish
    out('invariance: log10 max |odd coefficient of X| = %.0f' % max(l10(X[i]) for i in oddc))
    rows_odd, rows_even, mixed = [], [], 0
    for e in range(JS.m):
        mo = max(l10(Jm[e][i]) for i in oddc)
        me = max(l10(Jm[e][i]) for i in evenc)
        if mo > -200 and me > -200:
            mixed += 1
        elif mo > -200:
            rows_odd.append(e)
        else:
            rows_even.append(e)
    out('Check B: rows with odd-column entries only: %d; with even-column entries only (or none): %d; mixed: %d (must be 0)'
        % (len(rows_odd), len(rows_even), mixed))
    lev = JS.collev
    cols = [i for i in oddc if lev[i] >= 3]
    eP = {JS.ic[(2, 0, 0)]: Fraction(-1, 2), JS.ic[(0, 2, 0)]: Fraction(1, 2)}
    eu = {JS.iu[0][(1, 0, 0)]: Fraction(1), JS.iu[1][(0, 1, 0)]: Fraction(-1)}
    A = []
    for e in rows_odd:
        cP = sum((Jm[e][i] * arb(fmpq(c.numerator, c.denominator)) for i, c in eP.items()), arb(0))
        cu = sum((Jm[e][i] * arb(fmpq(c.numerator, c.denominator)) for i, c in eu.items()), arb(0))
        A.append([Jm[e][i] for i in cols] + [cP, cu])
    nc = len(cols)
    out('A_odd: %d odd rows x %d odd unknowns of levels 3..9; eliminating (%.0fs so far)' % (len(A), nc, time.time() - t0))
    # column scaling and elimination with a rank gap (all comparisons on log10 of midpoints: comparisons of
    # overlapping balls are not used)
    colmax = [max((l10(row[j]) for row in A), default=float('-inf')) for j in range(nc)]
    piv_rows, rank, gaps, zero_cols = set(), 0, [], 0
    for j in range(nc):
        if colmax[j] == float('-inf'):
            zero_cols += 1
            continue
        best, bi = float('-inf'), -1
        for i, row in enumerate(A):
            if i in piv_rows:
                continue
            a = l10(row[j])
            if a > best:
                best, bi = a, i
        ratio = best - colmax[j]
        gaps.append(ratio)
        if ratio < -200:
            continue           # dependent column
        piv_rows.add(bi)
        rank += 1
        prow = A[bi]
        inv = 1 / prow[j]
        for i, row in enumerate(A):
            if i == bi or row[j].mid() == 0:
                continue
            f = row[j] * inv
            A[i] = [a if b.mid() == 0 else a - f * b for a, b in zip(row, prow)]
    dep = sorted(x for x in gaps if x < -200)
    indep = sorted(x for x in gaps if x >= -200)
    out('numerical rank of A_odd: %d of %d columns (%d zero columns); pivots, log10 relative to the column: smallest %.1f; '
        'dependent columns: %d, their largest remainder: 1e%.0f relative (gap between the two groups: %.0f orders)'
        % (rank, nc, zero_cols, indep[0] if indep else float('nan'), len(dep), dep[-1] if dep else float('nan'),
           (indep[0] - dep[-1]) if dep and indep else float('nan')))
    rest = [i for i in range(len(A)) if i not in piv_rows]
    # the A-part of the non-pivot rows must be numerically zero
    restA = max((l10(A[i][j]) - colmax[j] for i in rest for j in range(nc) if colmax[j] > float('-inf')), default=float('-inf'))
    rP = [A[i][nc] for i in rest]; ru = [A[i][nc + 1] for i in rest]
    lP = max(l10(x) for x in rP); lu = max(l10(x) for x in ru)
    sig = [i for i in range(len(rest)) if max(l10(rP[i]), l10(ru[i])) > max(lP, lu) - 200]
    out('Check C: non-pivot rows: %d (their A-part: 1e%.0f relative); log10 max |r_P| = %.1f, log10 max |r_u| = %.1f; rows where '
        '(r_P, r_u) is not numerically 0: %d' % (len(rest), restA, lP, lu, len(sig)))
    big = max(l10(vP) + lP, l10(vu) + lu)
    for i in sig:
        comb = vP * rP[i] + vu * ru[i]
        wrong = vu * rP[i] + vP * ru[i]
        out('   row %d: r_P = %s, r_u = %s;  log10 |v_P r_P + v_u r_u| - log10 max(|v_P r_P|, |v_u r_u|) = %.0f;  control with (v_u, v_P): %.1f'
            % (rest[i], rP[i].str(10, radius=False), ru[i].str(10, radius=False),
               l10(comb) - max(l10(vP * rP[i]), l10(vu * ru[i])), l10(wrong) - max(l10(vP * rP[i]), l10(vu * ru[i]))))
    worst = max((l10(vP * rP[i] + vu * ru[i]) for i in range(len(rest))), default=float('-inf'))
    out('   over all %d non-pivot rows: log10 max |v_P r_P + v_u r_u| - log10 max(|v_P| |r_P|, |v_u| |r_u|) = %.0f   (v = (%s, %s))'
        % (len(rest), worst - big, vP.str(12, radius=False), vu.str(12, radius=False)))
    # rank of (r_P, r_u): the 2 x 2 minors
    if len(sig) >= 2:
        i0, i1 = sig[0], sig[1]
        minor = rP[i0] * ru[i1] - rP[i1] * ru[i0]
        out('   2 x 2 minor of (r_P, r_u) on the rows %d, %d: 1e%.0f relative (rank 1: Pi is a line, as in M56 REVIEW verdict 1)'
            % (rest[i0], rest[i1], l10(minor) - l10(rP[i0]) - l10(ru[i1])))
    out('# done %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
