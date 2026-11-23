# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Referee: an EXACT point of F' (M80's F minus the decided curves) on a z-free base factor phi(r) of degree 2, decided
directly over K = Q(r0), phi(r0) = 0, without M80's reduction argument.
1. Mod two (or three) primes l: F_q = F_l[r]/(phi); H(z) = gcd over the orders s (phi not in S_s) of
   prod_{psi in S_s} psi(rbar, z); expect H linear, zbar = alpha + beta rbar (own code, python-flint fq_default).
2. CRT + rational reconstruction of alpha, beta; z0 = alpha + beta r0.
3. Exact check over Q: for every order s some factor f of C_s (undecided) has f(r, alpha + beta r) = 0 mod phi(r)
   (fmpq_mpoly composition, fmpq_poly remainder); the point is in the chart and on no decided curve.
4. Exact rank over K of A_2(r0, z0) (own Macaulay rows from M75's N = mac.build(11), K = 2, regular representation
   over Q, fmpq_mat), and rank of [A_2; e_(0,U_m)] for m = 1, 2, 3 (Prop. 1's hypothesis directly, every A2).
usage: exact_point.py U1 'phi' primes(comma) decided_file json_files..."""
import sys, json, time
sys.path.insert(0, 'swarm/M75')
from fractions import Fraction
from flint import (fmpz_mpoly_ctx, fmpq_mpoly_ctx, Ordering, fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx,
                   fmpq_poly, fmpq, fmpq_mat, fmpz)
T0 = time.time()
TG, PHI, PR, DFILE = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')], sys.argv[4]
FILES = sys.argv[5:]
Zc = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex); r, z = Zc.gens()
Qc = fmpq_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex); rq, zq = Qc.gens()
def parse(s):
    toks = s.strip().replace(' - ', ' + -').split(' + '); f = Zc.from_dict({})
    for t in toks:
        t = t.strip(); sg = 1
        if t.startswith('-'): sg, t = -1, t[1:]
        f = f + sg * eval(t.replace('^', '**'), {'r': r, 'z': z})
    return f
def canon(f):
    f = f.primitive()[1]; d = f.to_dict(); return f if int(d[max(d)]) > 0 else -f
DEC = [canon(parse(l.split('#')[0])) for l in open(DFILE) if l.split('#')[0].strip()]
DECS = {str(f) for f in DEC}
phi = canon(parse(PHI))
pd = {tuple(int(t) for t in m): int(c) for m, c in phi.to_dict().items()}
assert all(m[1] == 0 for m in pd) and max(m[0] for m in pd) == 2
mc = [pd.get((i, 0), 0) for i in range(3)]          # phi = mc0 + mc1 r + mc2 r^2
runs = [rr for fn in FILES for rr in json.load(open(fn))['runs'] if rr['target'] == TG]
orders = [[canon(parse(s)) for s in rn['factors']] for rn in runs]
und = [[f for f in S if str(f) not in DECS] for S in orders]
print('%s: phi = %s; orders %d; phi in order(s) %s' % (TG, phi, len(orders), [i for i, S in enumerate(und) if str(phi) in map(str, S)]))

def todict(f): return {tuple(int(t) for t in m): int(c) for m, c in f.to_dict().items()}
res = {}
for L in PR:
    MP = fmpz_mod_poly_ctx(L)
    inv = pow(mc[2], -1, L)
    em = MP([mc[0] * inv % L, mc[1] * inv % L, 1])
    Fq = fq_default_ctx(modulus=em, var='t', fq_type='FQ_NMOD'); PF = fq_default_poly_ctx(Fq); rb = Fq.gen()
    def at(f):
        d = todict(f); dz = max(m[1] for m in d); cs = [Fq(0)] * (dz + 1)
        for (a, b), c in d.items(): cs[b] = cs[b] + Fq(c % L) * rb ** a
        return PF(cs)
    H = None
    for s, S in enumerate(und):
        if str(phi) in map(str, S): continue
        P = PF([1])
        for f in S:
            v = at(f)
            if v.is_zero(): P = None; break
            P = P * v
            if H is not None: P = P.gcd(H)
        if P is None: continue
        H = P if H is None else H.gcd(P)
    fl = H.factor()[1]
    print('l = %d: H degree %d, factors over F_q: %s' % (L, H.degree(), [(h.degree(), e) for h, e in fl]))
    lin = [h for h, e in fl if h.degree() == 1]
    zb = [-(h.coeffs()[0]) / h.coeffs()[1] for h in lin]
    res[L] = [[int(c) for c in (x.to_list() + [0, 0])[:2]] for x in zb]
    print('   zbar = alpha + beta*rbar, (alpha, beta) mod l: %s' % res[L])

def crt_rr(vals, mods):
    M = 1; x = 0
    for v, m in zip(vals, mods):
        # x = v mod m, combine
        t = ((v - x) * pow(M, -1, m)) % m; x = x + M * t; M *= m
    r0, r1 = M, x % M; s0, s1 = 0, 1
    while r1 * r1 * 2 > M:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
    return Fraction(r1, s1)
# match roots across primes (single root expected)
assert all(len(v) == 1 for v in res.values()), 'not a single linear z: %s' % res
alpha = crt_rr([res[L][0][0] for L in PR], PR); beta = crt_rr([res[L][0][1] for L in PR], PR)
print('reconstructed z0 = %s + (%s) r0' % (alpha, beta))

# exact checks over Q(r0)
phq = fmpq_poly([mc[0], mc[1], mc[2]])
def onpt(f):
    g = Qc.from_dict({m: fmpq(c) for m, c in todict(f).items()})
    h = g.compose(rq, fmpq(alpha.numerator, alpha.denominator) + fmpq(beta.numerator, beta.denominator) * rq)
    hd = h.to_dict(); dr = max(int(m[0]) for m in hd) if hd else 0
    cs = [fmpq(0)] * (dr + 1)
    for m, c in hd.items(): cs[int(m[0])] = c
    return (fmpq_poly(cs) % phq).is_zero()
ok_all = True
for s, S in enumerate(orders):
    hits = [str(f)[:50] for f in S if onpt(f)]
    hits_und = [h for h in hits if h not in {str(d)[:50] for d in DEC}]
    print('  order %d: factors vanishing exactly at (r0, z0): %s' % (s, hits))
    ok_all &= bool(hits_und)
dec_hits = [str(d) for d in DEC if onpt(d)]
print('exact: every order has an undecided factor through the point: %s; decided factors through it: %s' % (ok_all, dec_hits or 'none'))
# chart: delta(r0) z0 != 0; r0 irrational quadratic so delta(r0) != 0; z0 != 0 unless alpha = beta = 0
print('chart: z0 != 0: %s (r0 is irrational, so delta(r0) != 0)' % (alpha != 0 or beta != 0))

# exact rank over K = Q(r0): regular representation in the basis (1, r0); r0^2 = -(mc0 + mc1 r0)/mc2
import mac
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}
KM = 2
p0, p1 = Fraction(mc[0], mc[2]), Fraction(mc[1], mc[2])
def kmul(x, y):  # (a + b r0)(c + d r0)
    a, b = x; c, d = y
    e0 = a * c; e1 = a * d + b * c; e2 = b * d
    return (e0 - e2 * p0, e1 - e2 * p1)
def kpow(x, n):
    out = (Fraction(1), Fraction(0))
    for _ in range(n): out = kmul(out, x)
    return out
R0 = (Fraction(0), Fraction(1)); Z0 = (alpha, beta)
rp = [kpow(R0, i) for i in range(80)]; zp = [kpow(Z0, i) for i in range(80)]
rows = []
dA = 0
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            a, b, e = (int(t) for t in m); dA = max(dA, e)
            v = kmul(rp[a], zp[b]); cq = Fraction(int(c.p), int(c.q))
            key = (e, kidx[k]); old = ent.get(key, (Fraction(0), Fraction(0)))
            ent[key] = (old[0] + cq * v[0], old[1] + cq * v[1])
    rows.append(ent)
ncolK = (KM + dA + 1) * len(order)
mac_rows = []
for kA in range(KM + 1):
    for ent in rows:
        mac_rows.append({((e + kA) * len(order) + c): v for (e, c), v in ent.items() if v != (0, 0)})
def regmat(rowsK, ncol):
    M = fmpq_mat(2 * len(rowsK), 2 * ncol)
    for i, rw in enumerate(rowsK):
        for j, (a, b) in rw.items():
            # multiplication by x = a + b r0 on basis (1, r0): 1 -> (a, b); r0 -> (-b p0, a - b p1)
            blk = [[a, -b * p0], [b, a - b * p1]]
            for u in range(2):
                for w in range(2):
                    if blk[u][w]: M[2 * i + u, 2 * j + w] = fmpq(blk[u][w].numerator, blk[u][w].denominator)
    return M
t1 = time.time()
rk = regmat(mac_rows, ncolK).rank()
print('rank over Q of the regular representation of A_2(r0, z0): %d -> rank over K = %s (%d x %d over K) [%.1fs]' % (
    rk, rk / 2, len(mac_rows), ncolK, time.time() - t1))
uks = [kidx[k] for k in order if not any(k[0])]
for m, u in enumerate(uks):
    t1 = time.time()
    rk2 = regmat(mac_rows + [{u: (Fraction(1), Fraction(0))}], ncolK).rank()
    print('  U%d: rank [A_2; e_(0,U%d)] over K = %s (e_U in the row space: %s) [%.1fs]' % (m + 1, m + 1, rk2 / 2, rk2 == rk, time.time() - t1))
print('total %.1fs' % (time.time() - T0))
