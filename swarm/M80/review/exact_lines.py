# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Referee: EXACT points of F' on the rational r-lines r = r0 of the undecided z-free linear factors of M76's eight
orders, decided directly over Q(z0), without M80's reduction argument.
For each such r0 (target U_m): H(z) = gcd over the orders s whose undecided set does not contain r - r0 of
prod_{f in S_s} f(r0, z) over Q (orders with a factor vanishing on the whole line skipped); the points of F' on the
line are among (r0, root of H) (exactly: a point of F' on the line has a factor of every order through it). Each
irreducible factor q of H (degree <= DMAX) gives the conjugate points z0 = roots of q; the rank of A_2(r0, z0) over
Q(z0) (own Macaulay rows from M75's N, K = 2, regular representation over Q, fmpq_mat) and the ranks of
[A_2; e_(0,U_m)], m = 1, 2, 3, are computed exactly. Chart: r0 not in {0, -8, -16, 2, 8}, z0 != 0.
usage: exact_lines.py U1 DMAX decided_file json_files..."""
import sys, json, time
sys.path.insert(0, 'swarm/M75')
from fractions import Fraction
from flint import fmpz_mpoly_ctx, fmpq_mpoly_ctx, Ordering, fmpq_poly, fmpq, fmpq_mat
T0 = time.time()
TG, DMAX, DFILE = sys.argv[1], int(sys.argv[2]), sys.argv[3]; FILES = sys.argv[4:]
Zc = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex); r, z = Zc.gens()
def parse(s):
    toks = s.strip().replace(' - ', ' + -').split(' + '); f = Zc.from_dict({})
    for t in toks:
        t = t.strip(); sg = 1
        if t.startswith('-'): sg, t = -1, t[1:]
        f = f + sg * eval(t.replace('^', '**'), {'r': r, 'z': z})
    return f
def canon(f):
    f = f.primitive()[1]; d = f.to_dict(); return f if int(d[max(d)]) > 0 else -f
def todict(f): return {tuple(int(t) for t in m): int(c) for m, c in f.to_dict().items()}
DEC = {str(canon(parse(l.split('#')[0]))) for l in open(DFILE) if l.split('#')[0].strip()}
runs = [rr for fn in FILES for rr in json.load(open(fn))['runs'] if rr['target'] == TG]
und = [[f for f in (canon(parse(s)) for s in rn['factors']) if str(f) not in DEC] for rn in runs]
lines = {}
for S in und:
    for f in S:
        d = todict(f)
        if all(m[1] == 0 for m in d) and max(m[0] for m in d) == 1:
            lines[str(f)] = Fraction(-d.get((0, 0), 0), d[(1, 0)])
import mac
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}; KM = 2
uks = [kidx[k] for k in order if not any(k[0])]
def on_line(f, r0):
    d = todict(f); dz = max(m[1] for m in d); cs = [Fraction(0)] * (dz + 1)
    for (a, b), c in d.items(): cs[b] += c * r0 ** a
    return fmpq_poly([fmpq(c.numerator, c.denominator) for c in cs])
def rank_at(r0, q):
    """exact ranks over K = Q[z]/(q) at r = r0 (regular representation over Q)."""
    dg = q.degree(); qm = q / q.coeffs()[-1]
    def red(p): return p % qm
    zpw = [fmpq_poly([1])]
    def zpow(n):
        while len(zpw) <= n: zpw.append(red(zpw[-1] * fmpq_poly([0, 1])))
        return zpw[n]
    def mulmat(x):  # columns = coords(x * z^j)
        cols = []
        for j in range(dg):
            y = red(x * zpow(j)); cs = y.coeffs() + [fmpq(0)] * dg
            cols.append(cs[:dg])
        return cols
    rows = []; dA = 0
    for st, lab, row in N:
        ent = {}
        for k, f in row.items():
            for m, c in f.to_dict().items():
                a, b, e = (int(t) for t in m); dA = max(dA, e)
                key = (e, kidx[k])
                ent[key] = ent.get(key, fmpq_poly([0])) + fmpq_poly([c * fmpq(r0.numerator, r0.denominator) ** a]) * zpow(b)
        rows.append({k: red(v) for k, v in ent.items()})
    ncol = (KM + dA + 1) * len(order)
    mrows = []
    for kA in range(KM + 1):
        for ent in rows: mrows.append({(e + kA) * len(order) + c: v for (e, c), v in ent.items() if not v.is_zero()})
    def regrank(rws):
        M = fmpq_mat(dg * len(rws), dg * ncol)
        for i, rw in enumerate(rws):
            for j, x in rw.items():
                cols = mulmat(x)
                for cc, col in enumerate(cols):
                    for rr_, v in enumerate(col):
                        if v != 0: M[dg * i + rr_, dg * j + cc] = v
        rk = M.rank(); assert rk % dg == 0; return rk // dg
    base = regrank(mrows)
    return base, [regrank(mrows + [{u: fmpq_poly([1])}]) for u in uks]
print('%s: undecided rational r-lines (z-free linear factors): %d' % (TG, len(lines)))
for name, r0 in sorted(lines.items(), key=lambda kv: kv[1]):
    if r0 in (0, -8, -16, 2, 8): print('  r = %s: not a chart line' % r0); continue
    H = None; used = 0
    for s, S in enumerate(und):
        if name in map(str, S): continue
        P = fmpq_poly([1]); skip = False
        for f in S:
            v = on_line(f, r0)
            if v.is_zero(): skip = True; break
            P = P * v
            if H is not None: P = P.gcd(H)
        if skip: continue
        used += 1
        H = P if H is None else H.gcd(P)
    if H is None: print('  r = %s: no order constrains z (LINE)' % r0); continue
    if H.degree() <= 0: print('  r = %s: orders used %d; no point of F\' on the line' % (r0, used)); continue
    fl = H.factor()[1]
    out = []
    for q, e in fl:
        if q.degree() > DMAX: out.append('deg-%d factor not decided here' % q.degree()); continue
        if q.degree() == 1 and q.coeffs()[0] == 0: out.append('z = 0 (not chart)'); continue
        t1 = time.time(); rk, rks = rank_at(r0, q)
        out.append('q = %s: rank %d, with e_U: %s (%.1fs)' % (str(q)[:60], rk, rks, time.time() - t1))
    print('  r = %s: orders used %d; H degree %d; %s' % (r0, used, H.degree(), '; '.join(out)), flush=True)
print('total %.1fs' % (time.time() - T0))
