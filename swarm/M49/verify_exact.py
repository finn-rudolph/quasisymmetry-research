"""M49 generator, step G4: exact verification over Q (python-flint fmpq_mpoly) of a certificate written by
interp_crt.py.  It uses only the certificate, the symbolic stage-10 core (cluster file, through m46lib.load_core) and
flint; not the modular engine m49lib.

Objects.  Chart nr2 = 1 at O*(p) = (S1, S2, N3, I2) = (-32/g0, 0, 0, 32/g0); local variables
x = (sig, y1, y2, y3, y4), S = O* + y; Phi_j(p; x), j = 0..18: the 19 chart polynomials (m46lib.chart_nr2) of the
core, truncated at degree 7; R = Q(p)[x]/m^8 with the 792 monomials of degree <= 7 (order monos(5, 7)).
Certificate: 38 functionals Lam_s on R, s in FREE (38 monomials in sig, y2, y4), by their non-zero values
Lam_s(m) = N_{m,s}(p) / (g0^a (16 h0 + g0)^b), N a polynomial over Q.
Checked as identities of polynomials in p:
 (n) Lam_s(s') = delta_{s,s'} for s, s' in FREE                      (so the 38 functionals are independent);
 (a) closedness: for the five variables x_i, all s and all monomials m of degree <= 7:
        Lam_s(x_i m) = sum_{s'} Lam_s(x_i s') Lam_{s'}(m)            (Lam of a monomial of degree 8 is 0),
     i.e. x_i . Lam_s lies in the span D of the 38 functionals (an element of D is determined by its values on FREE);
 (b) Lam_s(Phi_j) = 0 for all j and s.
(a) and (b) give Lam_s(x^beta Phi_j) = (x^beta . Lam_s)(Phi_j) = 0 for all beta, j: D kills I(p) + m^8, so
dim D_7(I(p)) >= 38 over Q(p)  [mode '3d'], resp. over Q(t) on the line p0 + t v  [mode 'line'].
At p0 (t = 0 in line mode) the certificate is regular (g0 = -2, 16 h0 + g0 = 14), and the script also prints the exact
dimensions of D_e(I(p0)) n D for e = 0..7 (rank over Q of the rows of degree > e).

usage: verify_exact.py cert.json [--control]     (--control: also a run with one coefficient changed; must FAIL)"""
import sys, os, json, time
from fractions import Fraction
from math import comb
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpq_mat
import m46lib

T = 7
B = (2, 4, 1, 3, 2)
t0 = time.time()


def monos(n, e):
    out = []

    def rec(i, left, cur):
        if i == n:
            out.append(tuple(cur))
            return
        for a in range(left + 1):
            rec(i + 1, left - a, cur + [a])
    rec(0, e, [])
    return out


M5 = monos(5, T)
I5 = {m: i for i, m in enumerate(M5)}
ctx = fmpq_mpoly_ctx.get(('x0', 'x1', 'x2'), Ordering.degrevlex)
X0, X1, X2 = ctx.gens()
ONE = ctx.from_dict({(0, 0, 0): 1})
ZERO = ctx.from_dict({})


def fq(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def load_cert(path):
    cert = json.load(open(path))
    line = cert['mode'] == 'line'
    if line:
        v = cert['v']
        Hh, Gg, Ss = 1 + v[0] * X0, -2 + v[1] * X0, fmpq(3, 2) + v[2] * X0
    else:
        Hh, Gg, Ss = X0, X1, X2
    free = [tuple(int(ch) for ch in s) for s in cert['free']]                # exponents of (sig, y2, y4)
    f5 = [I5[(f[0], 0, f[1], 0, f[2])] for f in free]
    K = {}
    for key, e in cert['entries'].items():
        m, s = (int(x) for x in key.split(','))
        dd = {}
        for mon, c in e['coef'].items():
            ex = tuple(int(x) for x in mon.split(','))
            dd[ex + (0,) * (3 - len(ex))] = fq(c)
        pol = ctx.from_dict(dd)
        if not pol.is_zero():
            K[(m, s)] = (pol, e['a'], e['b'])
    return cert, line, (Hh, Gg, Ss), free, f5, K


def build_phi(par, line):
    """-> list of 19 dicts {monomial index: polynomial}: g0^Nj * (coefficient of the monomial in Phi_j), degree <= 7"""
    Hh, Gg, Ss = par
    F = m46lib.load_core('stage10')
    out = []
    for q in F:
        d = max(sum(a * b for a, b in zip(B, e)) for e in q)
        acc = {}
        for e, cp in q.items():
            k = d - sum(a * b for a, b in zip(B, e))
            e0, e1, e3, e4 = e[0], e[1], e[3], e[4]
            rest = T - k - e1 - e3
            if rest < 0:
                continue
            for a1 in range(min(e0, rest) + 1):
                for a4 in range(min(e4, rest - a1) + 1):
                    qp = e0 - a1 + e4 - a4                    # power of 32/g0;  z1 = -32/g0, z4 = 32/g0
                    fac = comb(e0, a1) * comb(e4, a4) * (-1) ** (e0 - a1) * 32 ** qp
                    tg = acc.setdefault((I5[(k, a1, e1, e3, a4)], qp), {})
                    for key, val in cp.items():
                        tg[key] = tg.get(key, 0) + val * fac
        Nj = max(qp for _, qp in acc)
        pm = {}
        for (m, qp), dd in acc.items():
            tt = pm.setdefault(m, {})
            for (a_, b_, c_), val in dd.items():
                kk = (a_, b_ + Nj - qp, c_)
                tt[kk] = tt.get(kk, 0) + val
        row = {}
        for m, dd in pm.items():
            f = ctx.from_dict({k: v for k, v in dd.items() if v})
            if line and not f.is_zero():
                f = f.compose(Hh, Gg, Ss)
            if not f.is_zero():
                row[m] = f
        out.append(row)
    return out


class Pw:
    def __init__(self, base):
        self.t = [ONE, base]

    def __getitem__(self, k):
        while len(self.t) <= k:
            self.t.append(self.t[-1] * self.t[1])
        return self.t[k]


def verify(K, f5, Phi, par, only_cols=None, verbose=True, complete=None):
    """complete: set of columns whose entries are all present (partial certificates); identities that need another
    column are skipped and counted"""
    Hh, Gg, Ss = par
    GP, WP = Pw(Gg), Pw(16 * Hh + Gg)
    ns = len(f5)
    cols = list(range(ns)) if only_cols is None else only_cols
    if complete is not None:
        cols = [s for s in cols if s in complete]
    nskip = 0
    bycol = {s: {} for s in range(ns)}
    for (m, s), v in K.items():
        bycol[s][m] = v
    # (n)
    fail_n = 0
    for s in cols:
        for s2 in range(ns):
            v = K.get((f5[s2], s))
            if s == s2:
                fail_n += not (v is not None and v[1] == 0 and v[2] == 0 and v[0] == ONE)
            else:
                fail_n += v is not None
    # (b)
    nb = fail_b = 0
    for s in cols:
        A = max(v[1] for v in bycol[s].values()); Bx = max(v[2] for v in bycol[s].values())
        for j, row in enumerate(Phi):
            tot = ZERO
            for m, (N, a, b) in bycol[s].items():
                ph = row.get(m)
                if ph is not None:
                    tot = tot + ph * N * GP[A - a] * WP[Bx - b]
            nb += 1
            fail_b += not tot.is_zero()
    if verbose:
        print('  (n) violations %d;  (b) %d identities Lam_s(Phi_j) = 0, violations %d   %.0fs' % (fail_n, nb, fail_b, time.time() - t0), flush=True)
    # (a)
    na = fail_a = nprod = 0
    shift = []
    for i in range(5):
        sh = {}
        for k, m in enumerate(M5):
            mm = list(m); mm[i] += 1
            if tuple(mm) in I5:
                sh[k] = I5[tuple(mm)]
        shift.append(sh)
    for i in range(5):
        sh = shift[i]
        inv_sh = {v: k for k, v in sh.items()}
        for s in cols:
            Ai = {}                                           # s' -> entry Lam_s(x_i s')
            for s2 in range(ns):
                k2 = sh.get(f5[s2])
                if k2 is not None and (k2, s) in K:
                    Ai[s2] = K[(k2, s)]
            if complete is not None and any(s2 not in complete for s2 in Ai):
                nskip += 1
                continue
            ms = set(inv_sh[m] for m in bycol[s] if m in inv_sh)
            for s2 in Ai:
                ms |= set(bycol[s2])
            for m in ms:
                terms = []                                    # (polynomial, a, b), signs included
                k1 = sh.get(m)
                if k1 is not None and (k1, s) in K:
                    terms.append(K[(k1, s)])
                for s2, (N2, a2, b2) in Ai.items():
                    v = bycol[s2].get(m)
                    if v is not None:
                        terms.append((-(N2 * v[0]), a2 + v[1], b2 + v[2]))
                        nprod += 1
                if not terms:
                    continue
                A = max(tm[1] for tm in terms); Bx = max(tm[2] for tm in terms)
                tot = ZERO
                for N, a, b in terms:
                    tot = tot + N * GP[A - a] * WP[Bx - b]
                na += 1
                fail_a += not tot.is_zero()
        if verbose:
            print('  (a) variable %d done: %d identities so far, %d products, violations %d, (variable, column) pairs skipped (incomplete columns) %d   %.0fs' % (i, na, nprod, fail_a, nskip, time.time() - t0), flush=True)
    return fail_n, fail_b, fail_a, nb, na


def main():
    path = sys.argv[1]
    if not os.path.exists(path):
        path = os.path.join(m46lib.RUNS, path)
    cert, line, par, free, f5, K = load_cert(path)
    print('certificate %s: mode %s%s, %d non-zero entries, max total degree of a numerator %d, primes used %d   %.0fs' % (
        os.path.basename(path), cert['mode'], ' v = %s' % cert['v'] if line else '', len(K), max(v[0].total_degree() for v in K.values()),
        len(cert['primes']), time.time() - t0), flush=True)
    Phi = build_phi(par, line)
    print('Phi built: non-zero coefficients per row %s   %.0fs' % ([len(r) for r in Phi], time.time() - t0), flush=True)
    complete = None
    if cert.get('nmax') is not None:
        meta = json.load(open(os.path.join(m46lib.RUNS, 'k5lex_meta.json')))
        missing = set(int(k.split(',')[1]) for k in meta['entries'] if k not in cert['entries'])
        complete = set(range(len(f5))) - missing
        print('PARTIAL certificate (numerator degree <= %d): complete columns %s' % (cert['nmax'], sorted(complete)))
    fn, fb, fa, nb, na = verify(K, f5, Phi, par, complete=complete)
    ok = fn == 0 and fb == 0 and fa == 0
    if complete is not None:
        print('PARTIAL RESULT: %d complete functionals %s: (n) %d, (b) %d of %d, (a) %d of %d violations' % (
            len(complete), 'pass' if ok else 'FAIL', fn, fb, nb, fa, na))
        print('done %.0fs' % (time.time() - t0))
        return
    print('RESULT: %s  ((n) %d, (b) %d of %d, (a) %d of %d violations)' % ('CERTIFICATE VERIFIED: dim D_7(I(p)) >= 38 over Q(%s)' % ('t), on the line p0 + t*%s' % cert['v'] if line else 'h0, g0, s0)') if ok else 'FAILED', fn, fb, nb, fa, na))
    try:
        # exact filtration at p0 (regular point of the certificate)
        Hh, Gg, Ss = par
        p0 = (0, 0, 0) if line else (1, -2, fmpq(3, 2))
        den_g, den_w = fmpq(-2), fmpq(14)
        rows = {}
        for (m, s), (N, a, b) in K.items():
            val = N(*p0) if callable(N) else None
            rows.setdefault(m, {})[s] = val / (den_g ** a * den_w ** b)
        dims = []
        for e in range(T + 1):
            hi = [m for m in rows if sum(M5[m]) > e]
            if hi:
                Mx = fmpq_mat(len(hi), len(f5), [rows[m].get(s, fmpq(0)) for m in hi for s in range(len(f5))])
                dims.append(len(f5) - Mx.rank())
            else:
                dims.append(len(f5))
        print('at p0: dim of {elements of D supported in degree <= e}, e = 0..7: %s; differences %s' % (dims, [dims[0]] + [dims[i] - dims[i - 1] for i in range(1, len(dims))]))
    except Exception as exc:                      # the result above does not depend on this report
        print('report at p0 failed:', repr(exc))
    if '--control' in sys.argv:
        key = max(K, key=lambda k: K[k][0].total_degree())
        N, a, b = K[key]
        K2 = dict(K); K2[key] = (N + X0, a, b)
        fn, fb, fa, nb, na = verify(K2, f5, Phi, par, only_cols=[key[1]], verbose=False)
        print('negative control (entry %s: numerator + x0), column %d only: violations (n) %d, (b) %d, (a) %d -> %s' % (
            key, key[1], fn, fb, fa, 'detected' if fb + fa > 0 else 'NOT DETECTED'))
    print('done %.0fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
