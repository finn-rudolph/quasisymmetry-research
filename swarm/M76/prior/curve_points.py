# Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5)
"""Prior-art test for M76 (I49), second part: F_p-rational points of the one-dimensional part of X_m (the set over
which M75's eight eliminations for U_m cannot exclude a kernel; see curve_slice.py), and what M75's Prop. 1 says there.

On a slice r = r0 (random in F_p) the curves of X_m meet the plane in finitely many points. For each factor phi of
elimination 1 (cylinders removed): G(z) = gcd over s of prod_psi Res_A2(phi, psi) (squarefree), its F_p-roots z0,
then the common F_p-roots A2_0 of phi(r0, z0, .) and every c_s(r0, z0, .). At each point b = (r0, z0, A2_0):
rank N(b), rank N_hi(b) (M75's 51 x 29 matrix, mac.py) and whether e_U1, e_U2, e_U3 lie in the row space (Prop. 1).
Also deg G and the F_p-factor degrees of G (how many slice points, over which fields).
usage: curve_points.py m p nslices [seed] [contents.json from contents.py; default: curve_slice.py's cache]"""
import sys, time, random, json, os
sys.path.insert(0, 'swarm/M75')
import mac
from flint import nmod_mpoly_ctx, nmod_poly, nmod_mat, Ordering, fmpq, fmpq_mpoly_ctx

m, p, nsl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
CACHE = sys.argv[5] if len(sys.argv) > 5 else 'swarm/M76/scratch/contents_m%d.json' % m
assert os.path.exists(CACHE), 'run curve_slice.py %d first (it writes the content factors)' % m
c3 = fmpq_mpoly_ctx.get(['r', 'z', 'A2'], ordering=Ordering.degrevlex)
E = [(tuple(o), {k: c3.from_dict({tuple(e): fmpq(*c) for e, c in v}) for k, v in C.items()}) for o, C in json.load(open(CACHE))]
_, order, N = mac.build(11)
hic = [j for j, k in enumerate(order) if any(k[0])]
ucol = {k[1] + 1: j for j, k in enumerate(order) if not any(k[0])}
def modp(c):
    c = fmpq(c); return (int(c.p) * pow(int(c.q), -1, p)) % p
def prop1(b):
    M = nmod_mat(len(N), len(order), p)
    for i, (st, lab, row) in enumerate(N):
        for k, f in row.items():
            M[i, order.index(k)] = modp(f(*[fmpq(x) for x in b]))
    rk = M.rank()
    Mh = nmod_mat(len(N), len(hic), p)
    for i in range(len(N)):
        for jj, j in enumerate(hic): Mh[i, jj] = int(M[i, j])
    inrow = {}
    for mm, j in ucol.items():
        A = nmod_mat(len(N) + 1, len(order), p)
        for i in range(len(N)):
            for jj in range(len(order)): A[i, jj] = int(M[i, jj])
        A[len(N), j] = 1
        inrow[mm] = (A.rank() == rk)
    return rk, Mh.rank(), inrow
ctx2 = nmod_mpoly_ctx.get(['z', 'A2'], modulus=p, ordering=Ordering.lex)
def at_r(f, r0):
    out = {}
    for (i, j, k), c in f.to_dict().items():
        out[(j, k)] = (out.get((j, k), 0) + modp(c) * pow(r0, i, p)) % p
    return ctx2.from_dict({k: v for k, v in out.items() if v})
def upoly(f, var):   # bivariate nmod_mpoly free of the other variable -> nmod_poly
    i = 0 if var == 'z' else 1
    cs = [0] * (f.degrees()[i] + 1)
    for e, c in f.to_dict().items(): cs[e[i]] = int(c)
    return nmod_poly(cs, p)
rnd = random.Random(seed)
t0 = time.time()
for sl in range(nsl):
    r0 = rnd.randrange(2, p - 20)
    S = [(o, {k: at_r(f, r0) for k, f in C.items()}) for o, C in E]
    pts = set(); degs = []
    for k1, phi in S[0][1].items():
        if phi.is_zero() or phi.is_constant(): continue
        G = None
        for o, C in S[1:]:
            Rs = nmod_poly([1], p)
            for k2, psi in C.items():
                if psi.is_constant(): continue
                if phi.degrees()[1] == 0 and psi.degrees()[1] == 0:
                    g = upoly(phi, 'z').gcd(upoly(psi, 'z'))     # both A2-free: common z-roots, A2 free there
                    Rs = Rs * g; continue
                res = phi.resultant(psi, 'A2')
                Rs = Rs * (upoly(res, 'z') if not res.is_zero() else nmod_poly([0], p))
            if Rs.is_zero(): continue
            G = Rs if G is None else G.gcd(Rs)
            if G.degree() == 0: break
        if G is None or G.degree() <= 0: degs.append(0); continue
        G = G.gcd(G.derivative()) if False else G
        sqf = nmod_poly([1], p)
        cf, fac = G.factor()
        for f, e in fac: sqf = sqf * f
        degs.append((sqf.degree(), sorted(f.degree() for f, e in fac)))
        for f, e in fac:
            if f.degree() != 1: continue
            z0 = (-int(f[0]) * pow(int(f[1]), -1, p)) % p
            # common A2-roots at (r0, z0)
            def atz(q):
                out = {}
                for (j, k), c in q.to_dict().items(): out[k] = (out.get(k, 0) + int(c) * pow(z0, j, p)) % p
                cs = [0] * (max(out) + 1 if out else 1)
                for k, v in out.items(): cs[k] = v
                return nmod_poly(cs, p)
            H = atz(phi)
            for o, C in S[1:]:
                Ps = nmod_poly([1], p)
                for k2, psi in C.items(): Ps = Ps * atz(psi)
                if Ps.is_zero(): continue
                H = H.gcd(Ps) if not H.is_zero() else Ps
            if H.is_zero():
                pts.add((r0, z0, 'A2 free')); continue
            for g, e in H.factor()[1]:
                if g.degree() == 1: pts.add((r0, z0, (-int(g[0]) * pow(int(g[1]), -1, p)) % p))
    print('slice r0 = %d: per factor of elimination 1 (sqf deg of the z-projection, F_p-factor degrees): %s' % (
        r0, [d for d in degs if d]), flush=True)
    for b in sorted(pts, key=str):
        if b[2] == 'A2 free':
            print('   F_p-point over (r0, z0) = (%d, %d) with A2 free (vertical line)' % b[:2]); continue
        rk, rkh, inrow = prop1(b)
        print('   F_p-point b = %s: rank N %d, rank N_hi %d, e_U1, e_U2, e_U3 in the row space: %s' % (b, rk, rkh, inrow), flush=True)
print('m=%d p=%d: %d slices in %.0fs' % (m, p, nsl, time.time() - t0))
