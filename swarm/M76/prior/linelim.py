# Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5)
"""Prior-art test for M76 (I50): M75's Prop. 2 route (knowledge K77; swarm/M75/macelim.py, generic_verify.py) on
X41's line reductions swarm/X41/runs/guard11_<line>.json.gz ((h0, g0) = (tau, c tau), or (0, tau) on h0 = 0).

The residual rows with the s0 column dropped are bilinear in (monomial in a3..a8) x u_j with coefficients in
Q[tau, a2] (u = the remaining normal columns). N Y = 0 is the linearised system. Fraction-free eliminations
(higher monomial columns first, then the u columns with u_m last), every removed content factor recorded (units on
the punctured line: rational constants and tau). For each m and each elimination s the last row must be e_um; then a
kernel with u_m != 0 lies over V(c_s) for every s (M75 theorem.md, Lemma and Prop. 2).

Output per line: per elimination the content factors (A2-free = polynomials in tau; A2-dependent with degrees);
the A2-free factors common to all eliminations (for each m); a gcd check that no A2-dependent factor is common;
and, mod P = 65521, the candidate exceptional tau: the union over the factors phi of elimination 1 of gcd over k of
prod_{psi of elimination k} Res_A2(phi, psi) (a superset of the tau over which the eliminations cannot exclude a kernel).
usage: linelim.py line [seeds=11,12,13,14] [maxstage=11]   (seed 0: smallest pivot row; 1-9: random among the 3
smallest; 10-99: random order of the higher columns, random among the 6 smallest; >= 100: random among all rows)"""
import sys, gzip, json, random, time
sys.path.insert(0, 'swarm/M75')
import m75lib
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpq_poly, nmod_mpoly_ctx, nmod_poly, nmod_mat
P = 65521

line = sys.argv[1]
SEEDS = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [11, 12, 13, 14]
LMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 11
d = json.loads(gzip.open('swarm/X41/runs/guard11_%s.json.gz' % line).read())
par = d['par']
assert par[:2] == ['tau', 'a2v'], par
res = [r for r in d['residual'] if r['st'] <= LMAX]
ucols = sorted(set(c for r in res for c in r['r'] if c != 's0'))
ctx = fmpq_mpoly_ctx.get(['tau', 'A2'], ordering=Ordering.degrevlex)
cols = {}; N = []; seen = set()
for r in res:
    row = {}
    for j, c in enumerate(ucols):
        if c not in r['r']: continue
        for mon, co in m75lib.parse(r['r'][c], par).items():
            key = (tuple(mon[2:]), j)
            dd = row.setdefault(key, {})
            dd[(mon[0], mon[1])] = dd.get((mon[0], mon[1]), 0) + co
    row = {k: ctx.from_dict({m: fmpq(v.numerator, v.denominator) for m, v in dd.items() if v}) for k, dd in row.items()}
    row = {k: v for k, v in row.items() if not v.is_zero()}
    if not row: continue
    for k in row: cols.setdefault(k, len(cols))
    key = str(sorted((k, str(v)) for k, v in row.items()))
    if key in seen: continue
    seen.add(key); N.append(row)
order = sorted(cols, key=lambda k: (sum((2 * (i + 3) - 1) * e for i, e in enumerate(k[0])), k))
hi = [k for k in order if any(k[0])]
ulist = [k for k in order if not any(k[0])]
assert sorted(k[1] for k in ulist) == list(range(len(ucols))), (ulist, ucols)
print('line %s %s, stage <= %d: %d distinct rows, %d monomial columns (%d higher), u = %s' % (
    line, d['parameterization'], LMAX, len(N), len(order), len(hi), ucols), flush=True)
UNITS = {'tau'}

def run(perm, seed):
    rnd = random.Random(seed); C = {}
    def clean(row):
        row = {k: f for k, f in row.items() if not f.is_zero()}
        if not row: return row
        vals = sorted(row.values(), key=len); g = vals[0]
        for f in vals[1:]:
            if g.is_constant(): break
            g = g.gcd(f)
        if not g.is_constant():
            cf, fac = g.factor()
            for f, m in fac:
                if str(f) not in UNITS: C[str(f)] = f
            row = {k: f / g for k, f in row.items()}
        return row
    rows = [clean(dict(r)) for r in N]
    hio = list(reversed(hi))
    if seed >= 10: rnd.shuffle(hio)
    uo = [next(k for k in ulist if k[1] == j) for j in perm]
    ech = []
    for col in hio + uo:
        cand = sorted((len(r[col]), r[col].total_degree(), i) for i, r in enumerate(rows) if col in r)
        if not cand: continue
        _, _, i = cand[0] if seed == 0 else rnd.choice(cand[:3] if seed < 10 else (cand[:6] if seed < 100 else cand))
        prow = rows.pop(i); piv = prow[col]; ech.append((col, prow))
        new = []
        for r in rows:
            if col in r:
                c = r[col]; g = piv.gcd(c); a, b = piv / g, c / g
                keys = set(r) | set(prow); keys.discard(col)
                r = clean({k: a * r.get(k, 0 * piv) - b * prow.get(k, 0 * piv) for k in keys})
            if r: new.append(r)
        rows = new
    col, prow = ech[-1]
    ok = (col == uo[-1]) and set(prow) == {col} and prow[col].is_constant() and not prow[col].is_zero()
    return ok, C

nu = len(ucols)
perms = {}
for m in range(nu):
    others = [j for j in range(nu) if j != m]
    perms[m] = list(dict.fromkeys([tuple(others) + (m,), tuple(reversed(others)) + (m,)]))   # h0 = 0: one order
t0 = time.time()
allok = True
summary = {}
for m in range(nu):
    E = []
    for perm in perms[m]:
        for seed in SEEDS:
            t1 = time.time(); ok, C = run(perm, seed)
            free = {s: f for s, f in C.items() if f.degrees()[1] == 0}
            dep = {s: f for s, f in C.items() if f.degrees()[1] > 0}
            E.append((perm, seed, ok, free, dep))
            allok &= ok
            print('  m=%s perm=%s seed=%d: last row e_u: %s; %d content factors: %d A2-free (tau-degrees %s), %d A2-dependent '
                  '(max tau-deg %d, max A2-deg %d, max terms %d); %.1fs' % (
                      ucols[m], ''.join(ucols[j][:3] + ',' for j in perm), seed, ok, len(C), len(free),
                      sorted(f.degrees()[0] for f in free.values()), len(dep),
                      max([f.degrees()[0] for f in dep.values()] or [0]), max([f.degrees()[1] for f in dep.values()] or [0]),
                      max([len(f) for f in dep.values()] or [0]), time.time() - t1), flush=True)
    common_free = set(E[0][3])
    for e in E[1:]: common_free &= set(e[3])
    # A2-dependent factors of the first elimination: coprime to every factor of some other elimination?
    nocommon = True
    for s, phi in E[0][4].items():
        if not any(all(phi.gcd(psi).is_constant() for psi in e[4].values()) and
                   all(phi.gcd(psi).is_constant() for psi in e[3].values()) for e in E[1:]):
            nocommon = False; print('    A2-dependent factor common to all eliminations?', s[:120])
    # candidate exceptional tau, mod P: for each factor phi of elimination 1, G_phi = gcd over k of
    # prod_{psi in elimination k} Res_A2(phi, psi) (A2-free pairs: gcd of the tau-polynomials); union over phi
    ctxp = nmod_mpoly_ctx.get(['tau', 'A2'], modulus=P, ordering=Ordering.lex)
    def modp(f):
        out = {}
        for e, c in f.to_dict().items():
            c = fmpq(c); out[e] = (int(c.p) * pow(int(c.q), -1, P)) % P
        return ctxp.from_dict({k: v for k, v in out.items() if v})
    def tpol(f):
        cs = [0] * (f.degrees()[0] + 1)
        for (i, j), c in f.to_dict().items(): cs[i] = int(c)
        return nmod_poly(cs, P)
    Ep = [[modp(f) for f in list(e[3].values()) + list(e[4].values())] for e in E]
    U = nmod_poly([1], P); t2 = time.time(); nzero = 0
    for phi in Ep[0]:
        G = None
        for Ck in Ep[1:]:
            Rs = nmod_poly([1], P)
            for psi in Ck:
                if phi.degrees()[1] == 0 and psi.degrees()[1] == 0: Rs = Rs * tpol(phi).gcd(tpol(psi)); continue
                res = phi.resultant(psi, 'A2')
                Rs = Rs * (tpol(res) if not res.is_zero() else nmod_poly([0], P))
            if Rs.is_zero(): continue
            G = Rs if G is None else G.gcd(Rs)
            if G.degree() == 0: break
        if G is None: nzero += 1; continue
        U = U * G
    U = U.gcd(U) if U.degree() > 0 else U
    fac = U.factor()[1] if U.degree() > 0 else []
    fac = [(f, e) for f, e in fac if not (f.degree() == 1 and int(f[0]) == 0)]      # tau is a unit
    sq = sum(f.degree() for f, e in fac)
    summary[ucols[m]] = dict(common_free=sorted(common_free), nocommon=nocommon, exc_sqf_degree_modp=sq,
                             exc_factor_degrees_modp=sorted(f.degree() for f, e in fac))
    print('  ==> m=%s: common A2-free factors: %s; no common A2-dependent factor: %s; candidate exceptional tau mod %d '
          '(union over phi of gcd_k prod Res_A2(phi, psi), squarefree, tau removed; %.1fs): degree %d, F_p-factor degrees %s%s' % (
              ucols[m], sorted(common_free), nocommon, P, time.time() - t2, sq, sorted(f.degree() for f, e in fac),
              '' if not nzero else '; %d factors without information' % nzero), flush=True)
    allok &= nocommon
    # F_p-rational points of the candidate set: tau0 an F_p-root of U, A2_0 a common F_p-root of all c_s(tau0, .);
    # there: rank N, rank N_hi and whether every e_u is in the row space (Prop. 1), mod P
    def at_tau(f, t):
        cs = {}
        for (i, j), c in f.to_dict().items(): cs[j] = (cs.get(j, 0) + int(c) * pow(t, i, P)) % P
        out = [0] * (max(cs) + 1 if cs else 1)
        for j, v in cs.items(): out[j] = v
        return nmod_poly(out, P)
    pts = []
    for f, e in fac:
        if f.degree() != 1: continue
        t = (-int(f[0]) * pow(int(f[1]), -1, P)) % P
        H = None; free_s = 0
        for Ck in Ep:
            Pk = nmod_poly([1], P)
            for psi in Ck: Pk = Pk * at_tau(psi, t)
            if Pk.is_zero(): free_s += 1; continue
            H = Pk if H is None else H.gcd(Pk)
        if H is None: pts.append((t, None)); continue
        if H.degree() <= 0: continue
        for g, ee in H.factor()[1]:
            if g.degree() == 1: pts.append((t, (-int(g[0]) * pow(int(g[1]), -1, P)) % P))
    def crit(t, a):
        M = nmod_mat(len(N), len(order), P)
        for i, row in enumerate(N):
            for k, f in row.items():
                v = f(fmpq(t), fmpq(a)); M[i, order.index(k)] = (int(v.p) * pow(int(v.q), -1, P)) % P
        rk = M.rank(); hic = [j for j, k in enumerate(order) if any(k[0])]
        Mh = nmod_mat(len(N), len(hic), P)
        for i in range(len(N)):
            for jj, j in enumerate(hic): Mh[i, jj] = int(M[i, j])
        ok = []
        for k in ulist:
            A = nmod_mat(len(N) + 1, len(order), P)
            for i in range(len(N)):
                for jj in range(len(order)): A[i, jj] = int(M[i, jj])
            A[len(N), order.index(k)] = 1
            ok.append(A.rank() == rk)
        return rk, Mh.rank(), ok
    nfail = 0
    for t, a in pts:
        if a is None: print('     F_p tau0 = %d: every elimination has a content factor vanishing on the whole line tau = tau0' % t); continue
        rk, rkh, ok = crit(t, a); nfail += not all(ok)
        print('     F_p-point (tau, A2) = (%d, %d) common to all eliminations: rank N %d, rank N_hi %d, e_u in the row space: %s' % (t, a, rk, rkh, ok), flush=True)
    print('  ==> m=%s: %d F_p-rational tau0 in the candidate set, %d F_p-points common to all eliminations, Prop. 1 fails at %d of them' % (
        ucols[m], sum(1 for f, e in fac if f.degree() == 1), len(pts), nfail), flush=True)
print('line %s: all last rows e_u: %s; total %.1fs' % (line, allok, time.time() - t0))
print('SUMMARY', json.dumps(summary))
