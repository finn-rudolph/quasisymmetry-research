# Last updated 2026-11-23 03:53 by the referee of M75 (Claude Opus 5.5)
"""Referee's second construction of M75's linearised matrix N (theorem.md Sec. 0-2), written without m75lib/mac.py:
X41's residual rows (swarm/X41/runs/reduced_L11.json.gz) are parsed with sympy, the s0 column is dropped, the chart
substitution g0 = r h0, a_n = A_n h0^(2n-1), (s1v, nr2, nr3) = (U1 h0^2, U2 h0, U3 h0^3) is made by sympy, every row is
written h0^W * (polynomial in r, z = 1/h0^2, A, U) (parity checked), and the row is split by the monomials
(A3..A8)^e * U_m into N(r, z, A2) with entries in Q[r, z, A2].

Checks: (1) shape, columns, generic ranks of N and N_hi mod p; (2) at rational points (r0, z0) with t = A2 free:
Singular module std over Q[t] and reduce(e_Um) for m = 1, 2, 3 (membership of e_Um in the Q[t]-module of the rows,
i.e. Prop. 2's conclusion at that (r0, z0): no kernel with v_s0 = 0 at ANY background over it). Negative control:
the stage <= 10 rows (rank difference 2: some e_Um must fail).
usage: indep_N.py Lmax 'r0,z0;r0,z0;...' [p]"""
import sys, gzip, json, random, subprocess, time
import sympy as sp
from fractions import Fraction

h0, g0, r, z, t = sp.symbols('h0 g0 r z t')
A = {n: sp.Symbol('A%d' % n) for n in range(2, 9)}
U = {1: sp.Symbol('U1'), 2: sp.Symbol('U2'), 3: sp.Symbol('U3')}
SRC = 'swarm/X41/runs/reduced_L11.json.gz'


def scaled_rows(Lmax):
    d = json.loads(gzip.open(SRC).read())
    assert d['par'] == ['h0', 'g0', 'a2v', 'a3v', 'a4v', 'a5v', 'a6v', 'a7v', 'a8v']
    loc = {'h0': h0, 'g0': g0}
    loc.update({'a%dv' % n: sp.Symbol('a%dv' % n) for n in range(2, 9)})
    sub = {g0: r * h0}
    sub.update({loc['a%dv' % n]: A[n] * h0 ** (2 * n - 1) for n in range(2, 9)})
    ucol = {'s1v': U[1] * h0 ** 2, 'nr2': U[2] * h0, 'nr3': U[3] * h0 ** 3}
    out = []
    for row in d['residual']:
        if row['st'] > Lmax:
            continue
        e = 0
        for c, s in row['r'].items():
            if c == 's0':
                continue
            e += sp.sympify(s, locals=loc).subs(sub) * ucol[c]
        P = sp.Poly(sp.expand(e), h0)
        degs = [m[0] for m in P.monoms()]
        W = max(degs)
        assert all((W - w) % 2 == 0 for w in degs), row['lab']
        f = sp.expand(sum(c * z ** ((W - m[0]) // 2) for m, c in zip(P.monoms(), P.coeffs())))
        out.append((row['st'], row['lab'], f))
    return out


def split(rows):
    """rows -> list of {(e3..e8, m): poly in r, z, A2}; distinct up to rational scaling"""
    gens = [A[n] for n in range(3, 9)] + [U[1], U[2], U[3]]
    N, seen = [], set()
    for st, lab, f in rows:
        P = sp.Poly(f, *gens)
        ent = {}
        for mon, c in zip(P.monoms(), P.coeffs()):
            ex, um = mon[:6], mon[6:]
            assert sum(um) == 1, (lab, mon)
            key = (ex, um.index(1) + 1)
            ent[key] = sp.expand(ent.get(key, 0) + c)
        lead = None
        for k in sorted(ent):
            lead = sp.Poly(ent[k], r, z, A[2]).LC()
            break
        ent = {k: sp.expand(v / lead) for k, v in ent.items()}
        key = tuple(sorted((k, str(v)) for k, v in ent.items()))
        if key in seen:
            continue
        seen.add(key)
        N.append(ent)
    return N


def ranks_modp(N, cols, p, pts=5, seed=7):
    from flint import nmod_mat
    rnd = random.Random(seed)
    res = []
    for _ in range(pts):
        b = {r: rnd.randrange(1, p), z: rnd.randrange(1, p), A[2]: rnd.randrange(1, p)}
        M = nmod_mat(len(N), len(cols), p)
        for i, ent in enumerate(N):
            for k, v in ent.items():
                q = sp.Rational(v.subs(b))
                M[i, cols.index(k)] = (int(q.p) * pow(int(q.q), -1, p)) % p
        hi = [j for j, k in enumerate(cols) if any(k[0])]
        Mh = nmod_mat(len(N), len(hi), p)
        for i in range(len(N)):
            for jj, j in enumerate(hi):
                Mh[i, jj] = int(M[i, j])
        res.append((M.rank(), Mh.rank()))
    return res


def sing_poly(v):
    """univariate polynomial in t -> Singular string with every coefficient in parentheses (Singular reads
    112*t^2/185 as t^(2/185))"""
    if v == 0:
        return '0'
    P = sp.Poly(v, t)
    return '+'.join('(%s)*t^%d' % (sp.Rational(c), m[0]) for m, c in zip(P.monoms(), P.coeffs()))


def singular_membership(N, cols, r0, z0, tag, timeout=600):
    lines = ['ring R = 0,(t),(c,dp);', 'option(redSB);', 'module M;']
    for i, ent in enumerate(N):
        vec = []
        for k in cols:
            v = sp.expand(ent[k].subs({r: r0, z: z0, A[2]: t})) if k in ent else sp.Integer(0)
            vec.append(sing_poly(v))
        lines.append('M[%d] = [%s];' % (i + 1, ','.join(vec)))
    lines.append('module G = std(M);')
    for m in (1, 2, 3):
        j = cols.index(((0,) * 6, m)) + 1
        lines.append('print("REF m=%d " + string(size(reduce(gen(%d), G))));' % (m, j))
    lines.append('print("REF rank " + string(size(G)));')
    lines.append('quit;')
    path = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/indepN_%s.sing' % tag
    open(path, 'w').write('\n'.join(lines) + '\n')
    t0 = time.time()
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout)
    assert '?' not in out.stdout + out.stderr, (out.stdout + out.stderr)[:500]
    return [l for l in out.stdout.splitlines() if l.startswith('REF')], time.time() - t0


if __name__ == '__main__':
    Lmax = int(sys.argv[1])
    pts = [tuple(sp.Rational(x) for x in s.split(',')) for s in sys.argv[2].split(';')] if len(sys.argv) > 2 and sys.argv[2] else []
    p = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
    t0 = time.time()
    rows = scaled_rows(Lmax)
    N = split(rows)
    cols = sorted({k for ent in N for k in ent}, key=lambda k: (sum(k[0]) > 0, k))
    names = ['%s*U%d' % ('*'.join('A%d^%d' % (i + 3, e) for i, e in enumerate(k[0]) if e) or '1', k[1]) for k in cols]
    print('Lmax=%d: %d residual rows, %d distinct scaled rows, %d columns (%.0f s)' % (Lmax, len(rows), len(N), len(cols), time.time() - t0))
    print('  columns:', names)
    print('  A8 occurs:', any(k[0][5] for k in cols))
    print('  max A2-degree of an entry:', max(sp.Poly(v, A[2]).degree() for ent in N for v in ent.values()))
    print('  ranks (N, N_hi) at 5 random points mod %d:' % p, ranks_modp(N, cols, p))
    for (r0, z0) in pts:
        res, sec = singular_membership(N, cols, r0, z0, 'L%d_%s_%s' % (Lmax, str(r0).replace('/', 'o'), str(z0).replace('/', 'o')))
        print('  (r, z) = (%s, %s), A2 = t free, Singular module std over Q[t] (%.1f s): %s   [size(reduce(e_Um)) = 0 means e_Um in the module]' % (r0, z0, sec, res), flush=True)
