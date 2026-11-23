# Last updated 2026-11-23 08:52 by M76 (Claude Opus 5.5)
"""M76 helpers: the v_s0 = 0 half of J11 on X41's line reductions swarm/X41/runs/guard11_<line>.json.gz
((h0, g0) = (tau, c tau), or (0, tau) on h0 = 0), linearised as in K77 (swarm/M75/theorem.md Sec. 0-1), and
additionally linearised in A2 = a2v by Macaulay rows A2^k * row (k = 0..K): a one-parameter (tau) linear system.

N: list of rows, each {(hi_monomial_exponents over a3v..a8v, u_index): {(i_tau, j_A2): Fraction}}.
The Macaulay matrix A_K has rows (k, i) = A2^k * row_i and columns (e, key) = coefficient of A2^e * mu(key) * u(key).
"""
import sys, gzip, json
from fractions import Fraction
sys.path.insert(0, 'swarm/M75')
import m75lib

def load_line(line, lmax=11, src=None):
    d = json.loads(gzip.open(src or 'swarm/X41/runs/guard11_%s.json.gz' % line).read())
    par = d['par']
    assert par[:2] == ['tau', 'a2v'], par
    res = [r for r in d['residual'] if r['st'] <= lmax]
    ucols = sorted(set(c for r in res for c in r['r'] if c != 's0'))
    N = []; seen = set()
    for r in res:
        row = {}
        for j, c in enumerate(ucols):
            if c not in r['r']: continue
            for mon, co in m75lib.parse(r['r'][c], par).items():
                key = (tuple(mon[2:]), j)
                dd = row.setdefault(key, {})
                dd[(mon[0], mon[1])] = dd.get((mon[0], mon[1]), 0) + co
        row = {k: {m: v for m, v in dd.items() if v} for k, dd in row.items()}
        row = {k: v for k, v in row.items() if v}
        if not row: continue
        key = str(sorted((k, sorted(v.items())) for k, v in row.items()))
        if key in seen: continue
        seen.add(key); N.append(row)
    return d, ucols, N

def columns(N):
    keys = set(k for r in N for k in r)
    ukeys = sorted(k for k in keys if not any(k[0]))
    hkeys = sorted(k for k in keys if any(k[0]))
    return hkeys, ukeys

def a2deg(N):
    return max(m[1] for r in N for f in r.values() for m in f)

def tdeg(N):
    return max(m[0] for r in N for f in r.values() for m in f)

LINES = {'g_m16': (1, -16), 'g_m8': (1, -8), 'g_2': (1, 2), 'g_8': (1, 8), 'hzero': (0, 1)}
RAW = 'swarm/X41/prior/runs/J_L11.json.gz'

def load_raw(line, lmax=11, merge_tail=True):
    """qexp's raw J (swarm/X41/prior/runs/J_L11.json.gz) on the line (h0, g0) = (hf tau, gf tau), s0 dropped,
    linearised: rows {((a3..a8 exponents), j): {(i_tau, j_A2): Fraction}}, j indexing ucols (all normals but s0).
    On h0 = 0 (merge_tail): checks exactly that -8*col(mu, s7v) + col(mu, ni8) = 0 for every mu (the tail
    -8 e_s7 + e_ni8 is in the kernel at every background), then drops the ni8 columns; the s7v column is then the
    column of v_s7 + 8 v_ni8 (coordinates v' = v + v_ni8 * tail)."""
    hf, gf = LINES[line]
    d = json.loads(gzip.open(RAW).read())
    names = d['names']; av = d['avars']
    allowed = {'h0', 'g0'} | set(av)
    slots = [names.index(v) for v in av]
    forbidden = [i for i, v in enumerate(names) if v not in allowed]
    ih, ig = names.index('h0'), names.index('g0')
    cols = [c for c in d['cols'] if c != 's0']
    rows = []
    for st, lab, orig in d['rows']:
        if st > lmax: continue
        row = {}
        for c, terms in orig.items():
            if c == 's0': continue
            for pw, co in terms.items():
                ee = list(map(int, pw.split(',')))
                assert all(ee[i] == 0 for i in forbidden)
                if hf == 0 and ee[ih]: continue
                co = Fraction(co) * Fraction(hf) ** ee[ih] * Fraction(gf) ** ee[ig]
                if not co: continue
                ae = [ee[i] for i in slots]           # a2..a8
                key = (tuple(ae[1:]), cols.index(c))
                dd = row.setdefault(key, {})
                m = (ee[ih] + ee[ig], ae[0])
                dd[m] = dd.get(m, 0) + co
        row = {k: {m: v for m, v in dd.items() if v} for k, dd in row.items()}
        row = {k: v for k, v in row.items() if v}
        if row: rows.append(row)
    if line == 'hzero' and merge_tail:
        js7, jn8 = cols.index('s7v'), cols.index('ni8')
        for row in rows:
            mus = set(k[0] for k in row if k[1] in (js7, jn8))
            for mu in mus:
                a = row.get((mu, js7), {}); b = row.get((mu, jn8), {})
                for m in set(a) | set(b):
                    assert -8 * a.get(m, 0) + b.get(m, 0) == 0, ('tail identity fails', mu, m)
        rows = [{k: v for k, v in row.items() if k[1] != jn8} for row in rows]
        rows = [r for r in rows if r]
    N = []; seen = set()
    for row in rows:
        key = str(sorted((k, sorted(v.items())) for k, v in row.items()))
        if key in seen: continue
        seen.add(key); N.append(row)
    if line == 'hzero' and merge_tail:
        cols = cols[:]
    return d, cols, N

def ukeys_raw(N, cols, line):
    """the targets: (zero mu, j) for every normal j but s0 (on h0 = 0 without ni8)"""
    nmu = len(next(iter(N[0]))[0])
    js = range(len(cols))
    if line == 'hzero': js = [j for j in js if cols[j] != 'ni8']
    return [((0,) * nmu, j) for j in js]

def load_chart_line(r0):
    """X41's chart (M75's scaled rows, swarm/M75/mac.py, stage <= 11) on the line r = r0 (rational, delta(r0) != 0):
    the parameter is z (= 1/h0^2, a unit on the chart), the Macaulay variable is A2. Same format as load_line:
    rows {((A3..A7 exponents), j): {(i_z, j_A2): Fraction}}, ucols = ['U1', 'U2', 'U3']."""
    sys.path.insert(0, 'swarm/M75')
    import mac
    r0 = Fraction(r0)
    assert r0 * (r0 + 8) * (r0 + 16) * (r0 - 2) * (r0 - 8) != 0, 'guard line'
    c3, order, Nc = mac.build(11)
    N = []; seen = set()
    for st, lab, row in Nc:
        out = {}
        for k, f in row.items():
            dd = {}
            for m, c in f.to_dict().items():
                m = tuple(int(x) for x in m)
                v = Fraction(int(c.p), int(c.q)) * r0 ** m[0]
                dd[(m[1], m[2])] = dd.get((m[1], m[2]), 0) + v
            dd = {mm: v for mm, v in dd.items() if v}
            if dd: out[(tuple(k[0]), k[1])] = dd
        if not out: continue
        key = str(sorted((k, sorted(v.items())) for k, v in out.items()))
        if key in seen: continue
        seen.add(key); N.append(out)
    return {'r0': str(r0)}, ['U1', 'U2', 'U3'], N

def load_chart_curve(zc):
    """X41's chart (M75's scaled rows) on the curve z = zc[0] + zc[1] r + zc[2] r^2 + .. (rational coefficients), with
    r as the parameter and A2 as the Macaulay variable. Same format as load_line (the 'tau' slot is r). On the chart
    the units are r, r+8, r+16, r-2, r-8 and z (here the polynomial zc(r))."""
    sys.path.insert(0, 'swarm/M75')
    import mac
    zc = [Fraction(c) for c in zc]
    c3, order, Nc = mac.build(11)
    def zpow(k):
        p = [Fraction(1)]
        for _ in range(k):
            q = [Fraction(0)] * (len(p) + len(zc) - 1)
            for i, a in enumerate(p):
                for j, b in enumerate(zc): q[i + j] += a * b
            p = q
        return p
    N = []; seen = set()
    for st, lab, row in Nc:
        out = {}
        for k, f in row.items():
            dd = {}
            for m, c in f.to_dict().items():
                m = tuple(int(x) for x in m)
                v = Fraction(int(c.p), int(c.q))
                for i, a in enumerate(zpow(m[1])):
                    if a: dd[(m[0] + i, m[2])] = dd.get((m[0] + i, m[2]), 0) + v * a
            dd = {mm: v for mm, v in dd.items() if v}
            if dd: out[(tuple(k[0]), k[1])] = dd
        if not out: continue
        key = str(sorted((k, sorted(v.items())) for k, v in out.items()))
        if key in seen: continue
        seen.add(key); N.append(out)
    return {'z': [str(c) for c in zc]}, ['U1', 'U2', 'U3'], N

def load_chart_line_alg(fc):
    """X41's chart on the lines r = r0, f(r0) = 0, f = sum fc[i] r^i irreducible over Q of degree d (all conjugate
    lines at once), z the parameter, A2 the Macaulay variable. Q(r0) = Q[r]/(f) is represented by coordinates in the
    basis 1, r0, .., r0^(d-1): every row R of M75's scaled N gives the d rows r0^a R (a < d) over Q[z, A2], whose
    entry in column (key, b) is the b-th coordinate of r0^a R_key. Keys: ((mu..., b), j); the targets (mu = 0, b = 0)
    are the coordinates of 1 * e_Um (the other coordinates of U_m are ordinary columns). Then c(z) e_(Um, b=0) in the
    Q[z]-span of these rows (and their A2-shifts) gives c(z) e_Um in the Q(r0)[z, A2]-row module of N(r0, z, A2)."""
    sys.path.insert(0, 'swarm/M75')
    import mac
    fc = [Fraction(c) for c in fc]; d = len(fc) - 1
    c3, order, Nc = mac.build(11)
    rmax = max(int(m[0]) for st, lab, row in Nc for f in row.values() for m in f.to_dict())
    # coordinates of r0^n, n <= rmax + d - 1
    coord = []
    v = [Fraction(1)] + [Fraction(0)] * (d - 1)
    for n in range(rmax + d):
        coord.append(v)
        # multiply by r0: shift, reduce r0^d = -sum fc[i]/fc[d] r0^i
        top = v[-1]; w = [Fraction(0)] + v[:-1]
        w = [w[i] - top * fc[i] / fc[d] for i in range(d)]
        v = w
    N = []; seen = set()
    for st, lab, row in Nc:
        for a in range(d):
            out = {}
            for k, f in row.items():
                for m, c in f.to_dict().items():
                    m = tuple(int(x) for x in m)
                    cv = Fraction(int(c.p), int(c.q))
                    for b, x in enumerate(coord[m[0] + a]):
                        if x:
                            key = (tuple(k[0]) + (b,), k[1])
                            dd = out.setdefault(key, {})
                            dd[(m[1], m[2])] = dd.get((m[1], m[2]), 0) + cv * x
            out = {k: {mm: v for mm, v in dd.items() if v} for k, dd in out.items()}
            out = {k: v for k, v in out.items() if v}
            if not out: continue
            key = str(sorted((k, sorted(v.items())) for k, v in out.items()))
            if key in seen: continue
            seen.add(key); N.append(out)
    return {'f': [str(c) for c in fc]}, ['U1', 'U2', 'U3'], N

def load_chart_curve_rat(Pc, Qc):
    """X41's chart on the curve z = P(r)/Q(r) (ascending rational coefficient lists), r the parameter, A2 the Macaulay
    variable: every row (polynomial in r, z, A2) is multiplied by Q(r)^dz (dz = its z-degree) and z replaced, which
    gives a polynomial row in (r, A2) with the same row space at every curve point with Q(r0) != 0."""
    sys.path.insert(0, 'swarm/M75')
    import mac
    Pc = [Fraction(c) for c in Pc]; Qc = [Fraction(c) for c in Qc]
    def pmul(a, b):
        out = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): out[i + j] += x * y
        return out
    def ppow(a, k):
        out = [Fraction(1)]
        for _ in range(k): out = pmul(out, a)
        return out
    c3, order, Nc = mac.build(11)
    N = []; seen = set()
    for st, lab, row in Nc:
        dz = max(int(m[1]) for f in row.values() for m in f.to_dict())
        out = {}
        for k, f in row.items():
            dd = {}
            for m, c in f.to_dict().items():
                m = tuple(int(x) for x in m)
                v = Fraction(int(c.p), int(c.q))
                poly = pmul(ppow(Pc, m[1]), ppow(Qc, dz - m[1]))
                for i, a in enumerate(poly):
                    if a: dd[(m[0] + i, m[2])] = dd.get((m[0] + i, m[2]), 0) + v * a
            dd = {mm: v for mm, v in dd.items() if v}
            if dd: out[(tuple(k[0]), k[1])] = dd
        if not out: continue
        key = str(sorted((k, sorted(v.items())) for k, v in out.items()))
        if key in seen: continue
        seen.add(key); N.append(out)
    return {'P': [str(c) for c in Pc], 'Q': [str(c) for c in Qc]}, ['U1', 'U2', 'U3'], N

def load_chart_curve_quad(c0, c1, c2):
    """X41's chart on the curve c2(r) z^2 + c1(r) z + c0(r) = 0 (ascending rational coefficient lists), r the parameter,
    A2 the Macaulay variable. w = c2 z satisfies w^2 + c1 w + c0 c2 = 0, monic over Q[r]; B = Q[r][w]/(that). Every row
    R = sum_k z^k R_k is replaced by c2^dz R = sum_k c2^(dz-k) w^k R_k and represented in the basis (1, w): the rows
    w^a c2^dz R (a = 0, 1), entry in column (key, b) = b-th coordinate. At r0 with c2(r0) != 0, B(r0) maps onto C by
    w -> c2(r0) z0 for every curve point (r0, z0), so membership of e_(Um, b=0) at r0 gives Prop. 1's hypothesis at
    every curve point over r0. Curve points with c2(r0) = 0 are NOT covered (finitely many; decide them separately)."""
    sys.path.insert(0, 'swarm/M75')
    import mac
    c0 = [Fraction(c) for c in c0]; c1 = [Fraction(c) for c in c1]; c2 = [Fraction(c) for c in c2]
    def add(a, b):
        out = [Fraction(0)] * max(len(a), len(b))
        for i, x in enumerate(a): out[i] += x
        for i, x in enumerate(b): out[i] += x
        return out
    def mul(a, b):
        out = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): out[i + j] += x * y
        return out
    def neg(a): return [-x for x in a]
    c0c2 = mul(c0, c2)
    c3_, order, Nc = mac.build(11)
    dzmax = max(int(m[1]) for st, lab, row in Nc for f in row.values() for m in f.to_dict())
    W = [([Fraction(1)], [Fraction(0)])]
    for n in range(dzmax + 2):
        al, be = W[-1]
        W.append((neg(mul(be, c0c2)), add(al, neg(mul(be, c1)))))
    c2p = [[Fraction(1)]]
    for _ in range(dzmax): c2p.append(mul(c2p[-1], c2))
    N = []; seen = set()
    for st, lab, row in Nc:
        dz = max(int(m[1]) for f in row.values() for m in f.to_dict())
        for a in range(2):
            out = {}
            for k, f in row.items():
                for m, c in f.to_dict().items():
                    m = tuple(int(x) for x in m)
                    v = Fraction(int(c.p), int(c.q))
                    for b in range(2):
                        poly = mul(c2p[dz - m[1]], W[a + m[1]][b])
                        key = (tuple(k[0]) + (b,), k[1])
                        for i, x in enumerate(poly):
                            if x:
                                dd = out.setdefault(key, {})
                                dd[(m[0] + i, m[2])] = dd.get((m[0] + i, m[2]), 0) + v * x
            out = {k: {mm: v for mm, v in dd.items() if v} for k, dd in out.items()}
            out = {k: v for k, v in out.items() if v}
            if not out: continue
            key = str(sorted((k, sorted(v.items())) for k, v in out.items()))
            if key in seen: continue
            seen.add(key); N.append(out)
    return {'c0': [str(x) for x in c0], 'c1': [str(x) for x in c1], 'c2': [str(x) for x in c2]}, ['U1', 'U2', 'U3'], N
