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
