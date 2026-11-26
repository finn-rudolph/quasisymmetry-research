"""Referee of M104: lambda* by a second method, and a line restriction compared with a reference line input.
Last updated 2026-11-26 17:09 by the referee of M104 (Claude Opus 5.5)

usage: python3 swarm/M104/review/lamcheck.py lam IN.ms --par t[,u] --guard z[,z2]
         lambda_c of every row without guard variables (and with an unknown), by brute force: all breakpoints
         (P_i - P_j)/(U_j - U_i) of the row's (U, P) points are candidates; lambda_c = the least candidate (or 0) at
         which the top form of lambda U + P contains a term of U = U_max; the guard rows are skipped. Prints
         lambda* = max lambda_c and the rows that set it.
       python3 swarm/M104/review/lamcheck.py same A.ms B.ms
         A and B equal as sets of polynomials up to a non-zero scalar per polynomial (each made monic at its
         lexicographically largest exponent), zero polynomials ignored, the order of the polynomials ignored.
       python3 swarm/M104/review/lamcheck.py line PLANE.ms LINE.ms P1,P2 a,b,c,d
         LINE equals PLANE with (P1, P2) = (a + b t, c + d t) substituted (t in P1's slot, P2 dropped), exactly:
         polynomial by polynomial, zero polynomials of the substitution dropped (cal104.py's restriction).
Own parser (kcheck.py's), no qslib, no M104 code.
"""
import sys
from fractions import Fraction
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kcheck import parse


def lam_rows(path, par, guard):
    names, p, polys = parse(path)
    pj = [names.index(v) for v in par]
    gj = [names.index(v) for v in guard]
    uj = [j for j in range(len(names)) if j not in pj and j not in gj]
    out = []
    for i, f in enumerate(polys):
        if any(e[j] for e in f for j in gj):
            continue
        pts = {(sum(e[j] for j in uj), sum(e[j] for j in pj)) for e in f}
        if not any(u for u, _ in pts):
            continue
        um = max(u for u, _ in pts)
        cands = {Fraction(0)}
        for (u1, p1) in pts:
            for (u2, p2) in pts:
                if u2 > u1:
                    c = Fraction(p1 - p2, u2 - u1)
                    if c > 0:
                        cands.add(c)

        def top_has_umax(lam):
            d = max(lam * u + q for u, q in pts)
            return any(u == um and lam * u + q == d for u, q in pts)
        lc = min(c for c in cands if top_has_umax(c))
        # monotone check: from lc on, the U_max face stays in the top form
        assert all(top_has_umax(c) for c in cands if c >= lc)
        out.append((i, lc))
    return names, out


def monic(f, p):
    if not f:
        return None
    lead = max(f)
    inv = pow(f[lead], p - 2, p)
    return frozenset((e, c * inv % p) for e, c in f.items())


def main():
    if sys.argv[1] == 'lam':
        path = sys.argv[2]
        par = sys.argv[sys.argv.index('--par') + 1].split(',')
        guard = sys.argv[sys.argv.index('--guard') + 1].split(',')
        names, rows = lam_rows(path, par, guard)
        ls = max(lc for _, lc in rows)
        print('%s: %d rows without guard; lambda_c values %s; lambda* = %s set by rows %s'
              % (path.split('/')[-1], len(rows), sorted({str(lc) for _, lc in rows}, key=lambda s: Fraction(s)), ls,
                 [i for i, lc in rows if lc == ls]))
    elif sys.argv[1] == 'same':
        na, pa, A = parse(sys.argv[2])
        nb, pb, B = parse(sys.argv[3])
        assert na == nb and pa == pb, (na, nb, pa, pb)
        SA = {monic(f, pa) for f in A if f}
        SB = {monic(f, pb) for f in B if f}
        print('A %d polys (%d distinct up to scalars), B %d polys (%d distinct); common %d; only in A %d, only in B %d'
              % (len(A), len(SA), len(B), len(SB), len(SA & SB), len(SA - SB), len(SB - SA)))
        print('RESULT: %s' % ('SAME up to row scalars and order' if SA == SB else 'DIFFERENT'))
        sys.exit(0 if SA == SB else 1)
    elif sys.argv[1] == 'line':
        n, p, A = parse(sys.argv[2])
        nl, pl, L = parse(sys.argv[3])
        v1, v2 = sys.argv[4].split(',')
        a, b, c, d = (int(x) for x in sys.argv[5].split(','))
        i1, i2 = n.index(v1), n.index(v2)
        keep = [j for j in range(len(n)) if j != i2]
        assert nl == [n[j] for j in keep] and pl == p, (nl, n)
        memo = {}

        def lin_pow(x, y, k):   # (x + y t)^k as a dict t-degree -> coefficient, by the binomial theorem
            key = (x, y, k)
            if key not in memo:
                cf, out = 1, {}
                for r in range(k + 1):
                    out[r] = cf * pow(x, k - r, p) * pow(y, r, p) % p
                    cf = cf * (k - r) // (r + 1)
                memo[key] = out
            return memo[key]
        R = []
        for f in A:
            g = {}
            for e, co in f.items():
                for r1, c1 in lin_pow(a, b, e[i1]).items():
                    for r2, c2 in lin_pow(c, d, e[i2]).items():
                        e2 = [e[j] for j in keep]
                        e2[keep.index(i1)] = r1 + r2
                        e2 = tuple(e2)
                        g[e2] = (g.get(e2, 0) + co * c1 * c2) % p
            g = {k: v for k, v in g.items() if v}
            if g:
                R.append(g)
        same = len(R) == len(L) and all(x == y for x, y in zip(R, L))
        print('substituted %d polys (%d terms), LINE %d polys (%d terms)'
              % (len(R), sum(map(len, R)), len(L), sum(map(len, L))))
        print('RESULT: %s' % ('LINE == PLANE restricted, exactly' if same else 'DIFFERENT'))
        sys.exit(0 if same else 1)


if __name__ == '__main__':
    main()
