# Last updated 2026-11-23 12:04 by M80 (Claude Opus 5.5)
# 11:18: integrality is now certified globally (tropint.py, infpar.py); the per-phi checks are reported only.
"""Locate Theorem B's finite set F (swarm/M76/theorem.md Sec. 5) modulo a prime l, COMPLETELY for the points that F's
points can reduce to, and check the rank of the A2-Macaulay matrix A_2 there.

Input: the final-row factor sets C_s of several pivot orders s (JSON of swarm/M76/chart2_elim.py), a target U_m, a
set D of decided factors (curves on which every chart point is known to pass, exactly). F' = {p in the chart, not on
D, with c_s(p) = 0 for every order s}. Every p in F' lies on some phi in S_b (S_s = C_s minus D; b = base order) and,
for every other order s, on some psi in S_s.

For each phi in S_b (exact statements in brackets; l a prime, P a prime of Q(p) above l):
 1. P_s(r) = prod_{psi in S_s} Res_z(phi, psi) mod l for the orders s with phi not in S_s; G = gcd_s P_s mod l.
    [p in F' n V(phi) => P_s(r_p) = 0 for every such s.]
 2. Integrality of r: an order s* such that every Res_z(phi, psi), psi in S_s*, has degree mod l equal to a proven upper
    bound (the maximal assignment of r-degrees in the Sylvester matrix; for z-free factors the power formula).
    [Then l does not divide the leading coefficient of P_s* over Z, every root of P_s* is integral at P, and the
    reduction of r_p is a root of G.]
 3. For each irreducible factor e of G over F_l (field F_q = F_l[r]/(e)), integrality of z: lc_z(phi)(r) != 0 in F_q
    (phi with z), or for z-free phi an order s1 whose psi all have their exact top z-coefficient on the line nonzero
    in F_q. [Then z_p is P-integral.] H(z) = gcd of phi(r, z) and prod_{psi in S_s} psi(r, z) over the orders s
    (z-free phi: only the products) in F_q[z]; its roots in F_l-bar contain the reduction of z_p.
 4. Every orbit (e, h), h an irreducible factor of H over F_q: rank of A_2 at the point over E = F_q[z]/(h), computed as
    the F_l-rank of the regular representation divided by [E : F_l].
If at every orbit the rank equals rho (the exact generic rank of A_2 over Q(r, z), rho.py), then at every p in F':
rank A_2(p) >= rho (reduction does not raise rank), so e_U is in the row space of A_2(p) for all three U (rank
[A_2(p); e_U] <= rho because e_U is in the Q(r, z)-row space), and Prop. 1 (M75) holds at p for every A2.
usage: floc.py U1|U2|U3 l rho decided_file json_files...   (decided_file: one factor per line, '#' comments)"""
import sys, json, time, re
sys.path.insert(0, 'swarm/M75')
from flint import (fmpz_mpoly_ctx, nmod_mpoly_ctx, Ordering, nmod_poly, nmod_mat, fmpz_mod_poly_ctx, fq_default_ctx,
                   fq_default_poly_ctx, fmpq_poly, fmpq)
import numpy as np
from scipy.optimize import linear_sum_assignment

TG = sys.argv[1]; L = int(sys.argv[2]); RHO = int(sys.argv[3]); DFILE = sys.argv[4]; FILES = sys.argv[5:]
MINOR_OPT = '--minor' in FILES; FILES = [f for f in FILES if f != '--minor']   # option added 11:55, see rank_at
T0 = time.time()

def parse(s):
    d = {}
    for sign, body in re.findall(r'([+-]?)\s*([^+-]+)', s.replace(' ', '')):
        co = -1 if sign == '-' else 1; er = ez = 0
        for fac in body.split('*'):
            if fac.startswith('r'): er += int(fac.split('^')[1]) if '^' in fac else 1
            elif fac.startswith('z'): ez += int(fac.split('^')[1]) if '^' in fac else 1
            else: co *= int(fac)
        d[(er, ez)] = d.get((er, ez), 0) + co
    return {k: v for k, v in d.items() if v}

def key(d):  # canonical up to sign
    t = tuple(sorted(d.items()))
    t2 = tuple(sorted((k, -v) for k, v in d.items()))
    return min(t, t2)

Cl = nmod_mpoly_ctx.get(['z', 'r'], modulus=L, ordering=Ordering.lex)
MP = fmpz_mod_poly_ctx(L)

class Fac:
    def __init__(self, s):
        self.s = s; self.d = parse(s); self.k = key(self.d)
        self.dr = max(er for er, ez in self.d); self.dz = max(ez for er, ez in self.d)
        self.zc = {}  # z-power -> {r-power: c}
        for (er, ez), c in self.d.items(): self.zc.setdefault(ez, {})[er] = c
        self.zdeg = {j: max(v) for j, v in self.zc.items()}  # r-degree of each z-coefficient
        self.nm = Cl.from_dict({(ez, er): c % L for (er, ez), c in self.d.items() if c % L})
    def zcoef_modl(self, j):
        v = self.zc.get(j, {});
        if not v: return nmod_poly([], L)
        out = [0] * (max(v) + 1)
        for i, c in v.items(): out[i] = c % L
        return nmod_poly(out, L)
    def zcoef_Q(self, j):
        v = self.zc.get(j, {});
        if not v: return fmpq_poly([])
        out = [0] * (max(v) + 1)
        for i, c in v.items(): out[i] = c
        return fmpq_poly(out)

def rpoly(f):  # nmod_mpoly in (z, r) with z-degree 0 -> nmod_poly in r
    cs = {}
    for (ez, er), c in f.to_dict().items():
        assert ez == 0; cs[er] = int(c)
    out = [0] * (max(cs) + 1 if cs else 1)
    for i, v in cs.items(): out[i] = v
    return nmod_poly(out, L)

def sylvester_ub(phi, psi):
    n, m = phi.dz, psi.dz; N_ = m + n
    W = np.full((N_, N_), -10**6, dtype=np.int64)
    for i in range(m):
        for t in range(n + 1):
            j = n - t
            if j in phi.zdeg: W[i, i + t] = phi.zdeg[j]
    for i in range(n):
        for t in range(m + 1):
            j = m - t
            if j in psi.zdeg: W[m + i, i + t] = psi.zdeg[j]
    ri, ci = linear_sum_assignment(-W)
    tot = int(W[ri, ci].sum())
    assert tot > -10**5, 'Sylvester matrix structurally singular'
    return tot

def res_modl(phi, psi):
    """(Res_z(phi, psi) mod l as nmod_poly in r, proven upper bound on its degree over Q)."""
    if phi.dz == 0 and psi.dz == 0: return nmod_poly([1], L), 0
    if phi.dz == 0:
        a0 = phi.zcoef_modl(0); return a0 ** psi.dz, phi.zdeg[0] * psi.dz
    if psi.dz == 0:
        b0 = psi.zcoef_modl(0); return b0 ** phi.dz, psi.zdeg[0] * phi.dz
    assert not phi.zcoef_modl(phi.dz).is_zero() and not psi.zcoef_modl(psi.dz).is_zero()
    return rpoly(phi.nm.resultant(psi.nm, 'z')), sylvester_ub(phi, psi)

# ---------------- the matrix A_2 (M75's scaled N, A2-Macaulay K = 2), entries mod l -----------------
import mac
c3, order, Nc = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}
KM = 2
BASE = []; dA = 0
for st, lab, row in Nc:
    out = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            v = (int(c.p) % L) * pow(int(c.q) % L, -1, L) % L
            if v: out.setdefault((m[2], kidx[k]), {})[(m[0], m[1])] = v
            dA = max(dA, m[2])
    BASE.append(out)
NCOL = (KM + dA + 1) * len(order)
NROW = (KM + 1) * len(BASE)

MINOR = None
if MINOR_OPT:
    # rows and columns of a RHO x RHO minor that is nonzero at a random F_l-point (so not identically zero)
    import random as _rnd
    _g = _rnd.Random(7); _pt = (_g.randrange(1, L), _g.randrange(1, L))
    A0 = nmod_mat(NROW, NCOL, L)
    for kA in range(KM + 1):
        for bi, b in enumerate(BASE):
            for (ea, c), poly in b.items():
                v = sum(cc * pow(_pt[0], a_, L) * pow(_pt[1], b_, L) for (a_, b_), cc in poly.items()) % L
                if v: A0[kA * len(BASE) + bi, (ea + kA) * len(order) + c] = v
    def _pivots(M):
        R, rk = M.rref(); piv = []
        for i in range(rk):
            for j in range(M.ncols()):
                if int(R[i, j]): piv.append(j); break
        return piv
    Rsel = _pivots(A0.transpose())
    A1 = nmod_mat(len(Rsel), NCOL, L)
    for ii, i in enumerate(Rsel):
        for j in range(NCOL):
            v = int(A0[i, j])
            if v: A1[ii, j] = v
    Csel = _pivots(A1)
    assert len(Rsel) == RHO and len(Csel) == RHO
    MINOR = ({i: n for n, i in enumerate(Rsel)}, {j: n for n, j in enumerate(Csel)})

def rank_big(e, h, Fq, KE):
    """(with --minor, for large residue fields) the rank of A_2 at the orbit over the field F_(l^KE) itself:
    rbar = a root of e there, zbar = a root of h (coefficients mapped by gen -> rbar), Gaussian elimination with
    fq_default arithmetic, first on the RHO x RHO minor, then (if singular) on the whole matrix."""
    Fb = fq_default_ctx(L, KE, 'w', fq_type='FQ_NMOD'); Pb = fq_default_poly_ctx(Fb)
    rb = Pb([Fb(int(c)) for c in e.coeffs()]).roots()[0][0]
    def emb(c):  # element of F_q -> F_(l^KE)
        v = Fb(0); pw = Fb(1)
        for t in c.to_list(): v = v + Fb(int(t)) * pw; pw = pw * rb
        return v
    zb = Pb([emb(c) for c in h.coeffs()]).roots()[0][0]
    rp = [Fb(1)]; zpw = [Fb(1)]
    def val(poly):
        v = Fb(0)
        for (i, j), c in poly.items():
            while i >= len(rp): rp.append(rp[-1] * rb)
            while j >= len(zpw): zpw.append(zpw[-1] * zb)
            v = v + Fb(c) * rp[i] * zpw[j]
        return v
    def grank(rows, ncol):
        rows = [r for r in rows if r]; rk = 0
        for c in range(ncol):
            piv = next((i for i in range(rk, len(rows)) if c in rows[i]), None)
            if piv is None: continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            pr = rows[rk]; inv = pr[c].inverse()
            for i in range(rk + 1, len(rows)):
                if c in rows[i]:
                    f = rows[i][c] * inv; ri = rows[i]
                    for k2, v in pr.items():
                        nv = ri.get(k2, Fb(0)) - f * v
                        if nv.is_zero(): ri.pop(k2, None)
                        else: ri[k2] = nv
            rk += 1
        return rk
    def build(RS=None, CS=None):
        rows = {}
        for kA in range(KM + 1):
            for bi, b in enumerate(BASE):
                i = kA * len(BASE) + bi
                if RS is not None and i not in RS: continue
                row = {}
                for (ea, c), poly in b.items():
                    j = (ea + kA) * len(order) + c
                    if CS is not None and j not in CS: continue
                    x = val(poly)
                    if not x.is_zero(): row[CS[j] if CS is not None else j] = x
                rows[i] = row
        return list(rows.values())
    RS, CS = MINOR
    if grank(build(RS, CS), RHO) == RHO: return RHO, KE
    return grank(build(), NCOL), KE

def rank_at(e, h, Fq, PF):
    """F_l-rank of the regular representation of A_2 at the point(s) r = root of e, z = root of h (over F_q).
    With --minor: first the RHO x RHO minor (rows/columns MINOR); if it has full rank over E, rank A_2 >= RHO there
    (and = RHO); otherwise the full matrix."""
    k = e.degree(); d = h.degree(); KE = k * d
    rb = Fq.gen()
    zpow = {}
    def zp(j):  # z^j mod h, as fq_default_poly
        if j not in zpow: zpow[j] = (PF([0, 1]) ** j).divmod(h)[1] if j else PF([1])
        return zpow[j]
    rpw = [Fq(1)]
    for a in range(1, max(k, 64)): rpw.append(rpw[-1] * rb)
    def rpow(i):
        while i >= len(rpw): rpw.append(rpw[-1] * rb)
        return rpw[i]
    def elem(poly):  # dict (i, j) -> c  ==> element of E as fq_default_poly mod h
        acc = PF([0])
        byz = {}
        for (i, j), c in poly.items(): byz[j] = byz.get(j, Fq(0)) + Fq(c) * rpow(i)
        for j, v in byz.items(): acc = acc + zp(j) * v
        return acc.divmod(h)[1]
    def coords(x):  # E element -> list of KE coordinates over F_l (basis z^b r^a, index b*k + a)
        cs = x.coeffs() if not x.is_zero() else []
        out = [0] * KE
        for b, cb in enumerate(cs):
            lst = cb.to_list()
            for a, v in enumerate(lst): out[b * k + a] = int(v)
        return out
    def regmat(x):  # KE x KE: column (b, a) = coords(x * z^b * r^a)
        cols = []
        for b in range(d):
            y = (x * zp(b)).divmod(h)[1] if b else x
            for a in range(k):
                cols.append(coords(y * rpow(a) if a else y))
        return cols
    if MINOR is not None and KE > 12: return rank_big(e, h, Fq, KE)
    if MINOR is not None:
        RS, CS = MINOR
        M = nmod_mat(RHO * KE, RHO * KE, L)
        for bi, b in enumerate(BASE):
            for (ea, c), poly in b.items():
                rows_c = [(kA, RS[kA * len(BASE) + bi], CS[(ea + kA) * len(order) + c]) for kA in range(KM + 1)
                          if kA * len(BASE) + bi in RS and (ea + kA) * len(order) + c in CS]
                if not rows_c: continue
                x = elem(poly)
                if x.is_zero(): continue
                cols = regmat(x)
                for kA, pi, pj in rows_c:
                    for cc, col in enumerate(cols):
                        for rr, v in enumerate(col):
                            if v: M[pi * KE + rr, pj * KE + cc] = v
        if M.rank() == RHO * KE: return RHO, KE
    M = nmod_mat(NROW * KE, NCOL * KE, L)
    for bi, b in enumerate(BASE):
        for (ea, c), poly in b.items():
            x = elem(poly)
            if x.is_zero(): continue
            cols = regmat(x)
            for kA in range(KM + 1):
                i0 = (kA * len(BASE) + bi) * KE; j0 = ((ea + kA) * len(order) + c) * KE
                for cc, col in enumerate(cols):
                    for rr, v in enumerate(col):
                        if v: M[i0 + rr, j0 + cc] = v
    rk = M.rank()
    assert rk % KE == 0
    return rk // KE, KE

# ---------------- factor sets -----------------
DEC = [Fac(l.split('#')[0].strip()) for l in open(DFILE) if l.split('#')[0].strip()]
DECK = {f.k for f in DEC}
runs = [r for fn in FILES for r in json.load(open(fn))['runs'] if r['target'] == TG]
for r in runs: assert r['last_row_e_u'] in (True, None)
CACHE = {}
def fac(s):
    if s not in CACHE: CACHE[s] = Fac(s)
    return CACHE[s]
SETS = []
for r in runs:
    fs = [fac(s) for s in r['factors']]
    SETS.append([f for f in fs if f.k not in DECK])
print('%s mod l = %d: %d orders; undecided factors per order: %s; decided set: %d factors (%s)' % (
    TG, L, len(SETS), [len(S) for S in SETS], len(DEC), ', '.join(f.s for f in DEC)), flush=True)
KEYSETS = [{f.k for f in S} for S in SETS]
size = [sum(f.dr + f.dz for f in S) for S in SETS]
B = min(range(len(SETS)), key=lambda s: size[s])
print('base order: #%d (%d undecided factors)' % (B, len(SETS[B])), flush=True)
RANKCACHE = {}
summary = {'npts': 0, 'nfail': 0, 'flags': []}
for phi in sorted(SETS[B], key=lambda f: (f.dr + f.dz, f.s)):
    t1 = time.time()
    others = [s for s in range(len(SETS)) if s != B and phi.k not in KEYSETS[s]]
    if not others:
        summary['flags'].append(('COMMON', phi.s)); print('  phi %s: COMMON to all orders (decide it as a curve)' % phi.s[:80]); continue
    others.sort(key=lambda s: size[s])
    G = None; tight = None; zero_s = []
    for s in others:
        Ps = nmod_poly([1], L); ok = True; anyzero = False
        for psi in SETS[s]:
            R, ub = res_modl(phi, psi)
            if R.is_zero(): anyzero = True; ok = False; break
            if R.degree() != ub: ok = False
            Ps = Ps * R
            if G is not None: Ps = Ps.gcd(G)
        if anyzero: zero_s.append(s); continue
        if tight is None and ok: tight = s
        G = Ps if G is None else G.gcd(Ps)
        if tight is not None and G.degree() == 0: break
    tag = 'phi %s (deg_r %d, deg_z %d): orders used %d, tight order %s, zero-resultant orders %s; G degree %s' % (
        phi.s[:60] + ('...' if len(phi.s) > 60 else ''), phi.dr, phi.dz, len(others), tight, zero_s, None if G is None else G.degree())
    if tight is None: tag += ' [r-integrality from tropint.py/infpar.py]'
    if G is None or G.is_zero():
        summary['flags'].append(('NO_G', phi.s)); print('  ' + tag + '  ** no constraint'); continue
    if G.degree() == 0:
        print('  ' + tag + '; no point (%.1fs)' % (time.time() - t1), flush=True); continue
    print('  ' + tag, flush=True)
    for e, mult in G.factor()[1]:
        k = e.degree()
        em = MP([int(x) for x in e.coeffs()])
        Fq = fq_default_ctx(modulus=em, var='r', fq_type='FQ_NMOD'); PF = fq_default_poly_ctx(Fq); rb = Fq.gen()
        rpw = [Fq(1)]
        def at_r(f):  # f(rb, z) as fq_default_poly
            cs = []
            for j in range(f.dz + 1):
                v = Fq(0)
                for i, c in f.zc.get(j, {}).items():
                    while i >= len(rpw): rpw.append(rpw[-1] * rb)
                    v = v + Fq(c % L) * rpw[i]
                cs.append(v)
            return PF(cs)
        # z-integrality
        zint = None
        if phi.dz > 0:
            zint = 'lc_z(phi) != 0 in F_q' if at_r(phi).degree() == phi.dz else None
        else:
            phiQ = phi.zcoef_Q(0)
            for s in others:
                good = True
                for psi in SETS[s]:
                    js = [j for j in range(psi.dz, -1, -1) if not (psi.zcoef_Q(j) % phiQ).is_zero()]
                    jstar = js[0] if js else None
                    if jstar is None: good = False; break
                    if jstar == 0: continue
                    cval = Fq(0)
                    for i, c in psi.zc[jstar].items():
                        while i >= len(rpw): rpw.append(rpw[-1] * rb)
                        cval = cval + Fq(c % L) * rpw[i]
                    if cval.is_zero(): good = False; break
                if good: zint = 'order %d: top z-coefficients nonzero on the line' % s; break
        if zint is None: zint = 'z-integrality from tropint.py/infpar.py'
        H = at_r(phi) if phi.dz > 0 else None
        for s in others:
            if s in zero_s: continue
            Hs = PF([1])
            for psi in SETS[s]:
                Hs = Hs * at_r(psi)
                if H is not None and not Hs.is_zero(): Hs = Hs.gcd(H)
            if Hs.is_zero(): continue
            H = Hs if H is None else H.gcd(Hs)
        if H is None or H.is_zero():
            summary['flags'].append(('LINE', phi.s, str(e))); print('    e = %s (deg %d): ** the whole line r = root(e) is common mod l' % (str(e)[:60], k)); continue
        if H.degree() <= 0:
            print('    e = %s (deg %d, mult %d): no z (H constant) [%s]' % (str(e)[:60], k, mult, zint)); continue
        for h, hm in H.factor()[1]:
            ck = (str(e), str(h))
            if ck not in RANKCACHE: RANKCACHE[ck] = rank_at(e, h, Fq, PF)
            rk, KE = RANKCACHE[ck]
            summary['npts'] += 1; summary['nfail'] += rk < RHO
            rr = [int(x) for x in e.coeffs()]
            if rk < RHO: summary['flags'].append(('LOWRANK', rk, str(e), str(h)))
            rs = ('r = %d' % ((-rr[0]) % L)) if k == 1 else 'r: deg-%d root' % k
            zs = ('z = %s' % str(-h.coeffs()[0])) if h.degree() == 1 and k == 1 else 'z: deg-%d over F_q' % h.degree()
            print('    orbit %s, %s ([E:F_l] = %d, mult %d/%d): rank A_2 = %d%s [%s]' % (
                rs, zs, KE, mult, hm, rk, '' if rk >= RHO else '  ** BELOW rho', zint), flush=True)
    print('    (%.1fs)' % (time.time() - t1), flush=True)
print('%s mod %d: %d point orbits of F\' (mod l), rank below rho at %d; flags: %s; %.0fs' % (
    TG, L, summary['npts'], summary['nfail'], summary['flags'], time.time() - T0), flush=True)
