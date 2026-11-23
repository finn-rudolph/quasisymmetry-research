# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Referee's independent enumeration of M80's Step 3 (theorem.md Sec. 2), the other way round: eliminate r, not z.
For each undecided factor phi of the base order b (the order with the fewest undecided factors, as floc.py): for every
other order s whose undecided set does not contain phi, P_s(z) = prod_{psi in S_s} Res_r(phi, psi) mod l
(nmod_mpoly resultant in r); G = gcd_s P_s. For each irreducible factor e of G over F_l (F_q = F_l[z]/(e)):
H(r) = gcd of phi(r, zbar) and of prod_psi psi(r, zbar) over the orders, over F_q; each irreducible factor h of H is
one orbit (rbar, zbar). Rank of A_2 at the orbit: own Macaulay rows from M75's N (K = 2), evaluated in the field
F_(l^(k d)) itself (fq_default; zbar = a root of e there, rbar = a root of h there), own Gaussian elimination over that
field (not a regular representation). Orders with a zero resultant or a factor vanishing on the whole fibre are
skipped and listed (they only enlarge the candidate set). Prints per phi the orbits with [E : F_l], the rational
coordinates of degree-1 orbits, and the rank.
usage: ref_enum.py U1 l decided_file json_files..."""
import sys, json, time
sys.path.insert(0, 'swarm/M75')
from fractions import Fraction
from flint import (fmpz_mpoly_ctx, nmod_mpoly_ctx, Ordering, nmod_poly, fmpz_mod_poly_ctx, fq_default_ctx,
                   fq_default_poly_ctx)
T0 = time.time()
TG, L, DFILE = sys.argv[1], int(sys.argv[2]), sys.argv[3]; FILES = sys.argv[4:]
Zc = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex); r, z = Zc.gens()
Cl = nmod_mpoly_ctx.get(['r', 'z'], modulus=L, ordering=Ordering.lex)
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
keys = [set(map(str, S)) for S in und]
size = [sum(sum(f.degrees()) for f in S) for S in und]
B = min(range(len(und)), key=lambda s: size[s])
modl = {}
def red(f):
    k = str(f)
    if k not in modl: modl[k] = Cl.from_dict({m: c % L for m, c in todict(f).items() if c % L})
    return modl[k]
def zpoly(g):  # nmod_mpoly in z only -> nmod_poly
    d = {int(m[1]): int(c) for m, c in g.to_dict().items()}
    assert all(int(m[0]) == 0 for m in g.to_dict())
    return nmod_poly([d.get(i, 0) for i in range(max(d) + 1)] if d else [], L)
def res_r(f, g):
    F, G = red(f), red(g)
    if F.degrees()[0] == 0 and G.degrees()[0] == 0: return nmod_poly([1], L)   # no r: no common point unless equal
    if F.degrees()[0] == 0: return zpoly(F) ** G.degrees()[0]
    if G.degrees()[0] == 0: return zpoly(G) ** F.degrees()[0]
    return zpoly(F.resultant(G, 'r'))
# A_2 rows (own construction from M75's N)
import mac
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}; KM = 2
BASE = []
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            a, b, e = (int(t) for t in m)
            ent.setdefault((e, kidx[k]), []).append((a, b, int(c.p) * pow(int(c.q), -1, L) % L))
    BASE.append(ent)
def rank_over(Fb, rb, zb):
    rp = [Fb(1)]; zp = [Fb(1)]
    def pw(lst, x, n):
        while len(lst) <= n: lst.append(lst[-1] * x)
        return lst[n]
    vals = []
    for ent in BASE:
        row = {}
        for (e, c), terms in ent.items():
            v = Fb(0)
            for a, b, cc in terms: v = v + Fb(cc) * pw(rp, rb, a) * pw(zp, zb, b)
            if not v.is_zero(): row[(e, c)] = v
        vals.append(row)
    rows = []
    for kA in range(KM + 1):
        for row in vals: rows.append({(e + kA) * len(order) + c: v for (e, c), v in row.items()})
    rows = [rw for rw in rows if rw]; rk = 0
    cols = sorted(set(j for rw in rows for j in rw))
    for c in cols:
        piv = next((i for i in range(rk, len(rows)) if c in rows[i]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]; pr = rows[rk]; inv = pr[c].inverse()
        for i in range(rk + 1, len(rows)):
            if c in rows[i]:
                f = rows[i][c] * inv; ri = rows[i]
                for j, v in pr.items():
                    nv = ri.get(j, Fb(0)) - f * v
                    if nv.is_zero(): ri.pop(j, None)
                    else: ri[j] = nv
        rk += 1
    return rk
def rat(a):
    r0, r1 = L, a % L; s0, s1 = 0, 1
    while r1 * r1 * 2 > L:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
    return Fraction(r1, s1)
MP = fmpz_mod_poly_ctx(L)
print('%s mod %d: base order #%d (%d undecided factors); per order %s' % (TG, L, B, len(und[B]), [len(S) for S in und]), flush=True)
norb = 0; low = []; skipped = []
for phi in sorted(und[B], key=lambda f: (sum(f.degrees()), str(f))):
    others = [s for s in range(len(und)) if s != B and str(phi) not in keys[s]]
    G = None
    for s in others:
        P = nmod_poly([1], L); zero = False
        for psi in und[s]:
            R = res_r(phi, psi)
            if R.is_zero(): zero = True; break
            P = P * R
            if G is not None: P = P.gcd(G)
        if zero: skipped.append((str(phi)[:30], s, 'Res_r = 0')); continue
        G = P if G is None else G.gcd(P)
    if G is None or G.is_zero(): print('  phi %s: NO CONSTRAINT' % str(phi)[:50]); skipped.append((str(phi)[:30], 'all')); continue
    orbs = []
    if G.degree() > 0:
        for e, mult in G.factor()[1]:
            k = e.degree()
            Fq = fq_default_ctx(modulus=MP([int(c) for c in e.coeffs()]), var='z', fq_type='FQ_NMOD')
            PF = fq_default_poly_ctx(Fq); zb = Fq.gen()
            def at(f):
                d = todict(f); dr = max(m[0] for m in d); cs = [Fq(0)] * (dr + 1)
                for (a, b), c in d.items(): cs[a] = cs[a] + Fq(c % L) * zb ** b
                return PF(cs)
            H = at(phi) if phi.degrees()[0] > 0 else None
            if H is not None and H.is_zero(): H = None
            for s in others:
                P = PF([1]); zero = False
                for psi in und[s]:
                    v = at(psi)
                    if v.is_zero(): zero = True; break
                    P = P * v
                    if H is not None: P = P.gcd(H)
                if zero: skipped.append((str(phi)[:30], s, 'psi = 0 on fibre')); continue
                H = P if H is None else H.gcd(P)
            if H is None: print('  phi %s: fibre z = root(e) not cut' % str(phi)[:50]); skipped.append((str(phi)[:30], 'fibre')); continue
            if H.degree() <= 0: continue
            for h, hm in H.factor()[1]:
                d = h.degree(); KE = k * d
                Fb = fq_default_ctx(L, KE, 'w', fq_type='FQ_NMOD'); Pb = fq_default_poly_ctx(Fb)
                zr = Pb([Fb(int(c)) for c in e.coeffs()]).roots()[0][0]
                def emb(x):
                    v = Fb(0); p = Fb(1)
                    for t in x.to_list(): v = v + Fb(int(t)) * p; p = p * zr
                    return v
                rr_ = Pb([emb(c) for c in h.coeffs()]).roots()[0][0]
                rk = rank_over(Fb, rr_, zr)
                desc = '[E:F_l] = %d' % KE
                if KE == 1:
                    desc += ', (r, z) = (%s, %s)' % (rat(int(rr_.to_list()[0]) if rr_.to_list() else 0), rat(int(zr.to_list()[0]) if zr.to_list() else 0))
                orbs.append((KE, rk, desc)); norb += 1
                if rk < 96: low.append(desc + ' rank %d' % rk)
    print('  phi %s (deg %s): orders %d, G degree %d; orbits: %s' % (str(phi)[:50], phi.degrees(), len(others), G.degree(),
          ['%s rank %d' % (dsc, rk) for KE, rk, dsc in orbs]), flush=True)
print('%s mod %d: %d (phi, orbit) incidences; below 96: %s; skipped: %s; %.0fs' % (TG, L, norb, low, skipped, time.time() - T0))
