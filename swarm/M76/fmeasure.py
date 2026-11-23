# Last updated 2026-11-23 09:25 by M76 (Claude Opus 5.5)
"""Measurement (mod P, CLAIM-level) of Theorem B's finite set F for one target U_m: with C_s' = the final-row factor
sets of chart2_elim.py seeds 0-3 minus the three common factors, for each phi in C_0' the polynomial
G_phi(r) = gcd over s = 1..3 of prod_{psi in C_s'} Res_z(phi, psi) (mod P; a seed sharing phi gives no constraint);
E(r) = prod_phi G_phi (squarefree, units removed) contains the r-coordinates of F (mod P). At its F_p-roots r0: the
z0 with all c_s'(r0, z0) = 0 and Prop. 1's hypothesis at (r0, z0) for every A2 (Macaulay K = 2 in A2, mod-P ranks).
usage: fmeasure.py target [timecap_s=900] [json files (default: seeds 0-3)]"""
import sys, json, time
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, 'swarm/M76')
from flint import nmod_mpoly_ctx, fmpz_mpoly_ctx, Ordering, nmod_poly, nmod_mat
import m76lib
P = 65521
TG = sys.argv[1]; CAP = float(sys.argv[2]) if len(sys.argv) > 2 else 900
COMMON = {'r - 3', '7*r + z - 24', '18*r^2 - 30*r - z + 16'}
FILES = sys.argv[3:] or ['swarm/M76/scratch/chart2_K2_0.json', 'swarm/M76/scratch/chart2_K2_1-2-3.json']
runs = [r for fn in FILES for r in json.load(open(fn))['runs']]
S = [set(r['factors']) - COMMON for r in sorted((r for r in runs if r['target'] == TG), key=lambda r: r['seed'])]
print('%s: %d eliminations from %s' % (TG, len(S), FILES), flush=True)
Z = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.lex)
Cp = nmod_mpoly_ctx.get(['z', 'r'], modulus=P, ordering=Ordering.lex)
def modp(s):
    f = Z.from_dict({}) if False else None
    # parse via fmpz_mpoly string evaluation: build from terms
    import re
    d = {}
    for sign, body in re.findall(r'([+-]?)\s*([^+-]+)', s.replace(' ', '')):
        co = -1 if sign == '-' else 1; er = ez = 0
        for fac in body.split('*'):
            if fac.startswith('r'): er += int(fac.split('^')[1]) if '^' in fac else 1
            elif fac.startswith('z'): ez += int(fac.split('^')[1]) if '^' in fac else 1
            else: co *= int(fac)
        d[(ez, er)] = (d.get((ez, er), 0) + co) % P
    return Cp.from_dict({k: v for k, v in d.items() if v})
F = [[(s, modp(s)) for s in sorted(Ss, key=len)] for Ss in S]
def rpoly(f):
    cs = {}
    for (ez, er), c in f.to_dict().items():
        assert ez == 0; cs[er] = int(c)
    out = [0] * (max(cs) + 1 if cs else 1)
    for i, v in cs.items(): out[i] = v
    return nmod_poly(out, P)
t0 = time.time(); E = nmod_poly([1], P); done = 0; capped = False
for s0, phi in F[0]:
    G = None
    for Ck in F[1:]:
        if any(s0 == s for s, _ in Ck): continue
        Rs = nmod_poly([1], P)
        for s, psi in Ck:
            if phi.degrees()[0] == 0 and psi.degrees()[0] == 0:
                Rs = Rs * rpoly(phi).gcd(rpoly(psi)); continue
            if phi.degrees()[0] == 0: Rs = Rs * rpoly(phi); continue
            if psi.degrees()[0] == 0: Rs = Rs * rpoly(psi); continue
            res = phi.resultant(psi, 'z')
            Rs = Rs * (rpoly(res) if not res.is_zero() else nmod_poly([0], P))
            if G is not None:
                Rs = Rs.gcd(G) if not Rs.is_zero() else Rs
        if Rs.is_zero(): continue
        G = Rs if G is None else G.gcd(Rs)
        if G.degree() == 0: break
    if G is not None: E = E * G
    done += 1
    if time.time() - t0 > CAP: capped = True; break
fac = [(f, e) for f, e in (E.factor()[1] if E.degree() > 0 else [])]
units = {(0,), (8,), (16,), (P - 2,), (P - 8,)}
fac = [(f, e) for f, e in fac if not (f.degree() == 1 and ((-int(f[0])) % P) in (0, P - 8, P - 16, 2, 8))]
print('%s: %d/%d factors phi of seed 0 processed%s; candidate r-polynomial of F mod %d: degree %d, F_p-factor degrees %s; %.0fs' % (
    TG, done, len(F[0]), ' (TIME CAP: unfinished)' if capped else '', P, sum(f.degree() for f, e in fac), sorted(f.degree() for f, e in fac), time.time() - t0), flush=True)
# F_p-rational r0: z0 with every c_s'(r0, z0) = 0, and Prop. 1 at (r0, z0) for every A2 (Macaulay K = 2)
def at_r(f, r0):
    cs = {}
    for (ez, er), c in f.to_dict().items(): cs[ez] = (cs.get(ez, 0) + int(c) * pow(r0, er, P)) % P
    out = [0] * (max(cs) + 1 if cs else 1)
    for i, v in cs.items(): out[i] = v
    return nmod_poly(out, P)
import mac
c3, order, Nc = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}
def crit(r0, z0, K=2):
    rows = []
    dA = 0
    base = []
    for st, lab, row in Nc:
        out = {}
        for k, f in row.items():
            for m, c in f.to_dict().items():
                m = tuple(int(x) for x in m)
                v = (int(c.p) % P) * pow(int(c.q) % P, -1, P) * pow(r0, m[0], P) * pow(z0, m[1], P) % P
                out[(m[2], kidx[k])] = (out.get((m[2], kidx[k]), 0) + v) % P
                dA = max(dA, m[2])
        base.append(out)
    nc = (K + dA + 1) * len(order)
    M = nmod_mat((K + 1) * len(base) + 1, nc, P)
    i = 0
    for k in range(K + 1):
        for b in base:
            for (ea, c), v in b.items():
                if v: M[i, (ea + k) * len(order) + c] = v
            i += 1
    rk = M.rank(); ok = []
    for u in [kidx[k] for k in order if not any(k[0])]:
        M[i, u] = 1; ok.append(M.rank() == rk); M[i, u] = 0
    return rk, ok
npts = 0; nfail = 0
for f, e in fac:
    if f.degree() != 1: continue
    r0 = (-int(f[0]) * pow(int(f[1]), -1, P)) % P
    H = None
    for Ck in F:
        Pk = nmod_poly([1], P)
        for s, psi in Ck: Pk = Pk * at_r(psi, r0)
        if Pk.is_zero(): continue
        H = Pk if H is None else H.gcd(Pk)
    if H is None or H.degree() <= 0: continue
    for g, ee in H.factor()[1]:
        if g.degree() != 1: continue
        z0 = (-int(g[0]) * pow(int(g[1]), -1, P)) % P
        if z0 == 0: continue
        rk, ok = crit(r0, z0); npts += 1; nfail += not all(ok)
        print('   F_p-point (r, z) = (%d, %d): Macaulay K=2 rank %d, e_U in the row space: %s' % (r0, z0, rk, ok), flush=True)
print('%s: %d F_p-rational r0 in the candidate set, %d F_p-points of F found, Prop. 1 fails at %d of them' % (
    TG, sum(1 for f, e in fac if f.degree() == 1), npts, nfail), flush=True)
