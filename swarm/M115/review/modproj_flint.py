# Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)
"""M115 check D: PROOF Sec. 3's modular projection redone with a second engine (python-flint nmod_mpoly resultants and
gcds instead of Singular's), on the experiment's five input polynomials (verify.projection_inputs, whose case-I
version vanishes at M94's real stage-9 jet: m94eval.txt).

At the experiment's samples ((h, s, g) = (2, 1, 3) for case I, (h, g) = (1, 2) with s = 0 for case II) mod 32003:
the V-degrees of p_1..p_5, the Y-degrees of R_1..R_10 (table of PROOF Sec. 3), deg_X P_* (48; 29 - 5 = 24 with X^5 |
S_10,7 in II) and gcd(P_*, all S_ij) = 1.  Then, as corroboration of the symbolic degree bounds of (4) (proved in the
experiment by its `endpoint` computation), the same at random parameter points mod 32003 and 65521: deg S_10,9 <= 48
(I), deg S_10,7 <= 29 and X^5 | S_10,7 (II), with the gcd.
usage: swarm/sw run M115 swarm/M115/review/modproj_flint.py
"""
import os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'astra'))
sys.dont_write_bytecode = True
import flint
import verify

DEG_V = {1: [3, 3, 2, 2, 1], 2: [1, 2, 2, 1, 1]}
DEG_Y = {1: [12, 8, 6, 8, 6, 4, 7, 6, 4, 4], 2: [5, 5, 7, 3, 5, 5, 3, 4, 4, 3]}
PAIR = {1: (10, 9), 2: (10, 7)}


def project(polys, part, hsg, p):
    ctx = flint.nmod_mpoly_ctx.get(('v', 'y', 'x'), modulus=p, ordering='lex')
    E = []
    for P in polys:
        d = {}
        for (v, y, x, eh, es, eg), c in P.items():
            val = c.numerator * pow(c.denominator, -1, p) % p
            for z, n in zip(hsg, (eh, es, eg)):
                val = val * pow(z, n, p) % p          # negative n: pow with modulus inverts (Python >= 3.8)
            d[(v, y, x)] = (d.get((v, y, x), 0) + val) % p
        E.append(ctx.from_dict({k: c for k, c in d.items() if c}))
    dv = [int(e.degrees()[0]) for e in E]
    R = []
    for i in range(5):
        for j in range(i):
            R.append(E[j].resultant(E[i], 'v'))
    dy = [int(r.degrees()[1]) for r in R]
    S = {}
    for i in range(1, 11):
        for j in range(1, i):
            S[(i, j)] = R[j - 1].resultant(R[i - 1], 'y')
    Pst = S[PAIR[part]]
    dS = int(Pst.degrees()[2])
    x = ctx.gens()[2]
    low = 0
    if part == 2:                                 # the order of S_10,7 at X = 0
        low = min(int(m[2]) for m in Pst.monoms()) if Pst != 0 else -1
        Pst = Pst / x**5 if low >= 5 else Pst
    gcd = Pst
    for k, f in S.items():
        gcd = gcd.gcd(f)
    return dict(dv=dv, dy=dy, degS=dS, low=low, degP=int(Pst.degrees()[2]), gcd_deg=int(gcd.total_degree()))


ok = True
t0 = time.time()
for part in (1, 2):
    polys = verify.projection_inputs(part)
    sample = (2, 1, 3) if part == 1 else (1, 0, 2)
    r = project(polys, part, sample, 32003)
    good = (r['dv'] == DEG_V[part] and r['dy'] == DEG_Y[part] and r['gcd_deg'] == 0 and
            r['degP'] == (48 if part == 1 else 24) and (part == 1 or r['low'] == 5))
    print('case %s at the sample %s mod 32003: %s -> %s (%.1f s)' % ('I' if part == 1 else 'II', sample, r,
                                                                    'as PROOF' if good else 'MISMATCH', time.time() - t0),
          flush=True)
    ok &= good
    rnd = random.Random(115 + part)
    for p in (32003, 65521):
        for _ in range(3):
            pt = (rnd.randrange(1, p), rnd.randrange(1, p) if part == 1 else 0, rnd.randrange(1, p))
            r = project(polys, part, pt, p)
            good = (r['degS'] <= (48 if part == 1 else 29) and (part == 1 or r['low'] >= 5) and r['gcd_deg'] == 0)
            print('  random point %s mod %d: %s -> %s' % (pt, p, r, 'bounds hold, gcd 1' if good else 'CHECK'),
                  flush=True)
            ok &= good
print('RESULT: flint reproduces the modular projection at both samples, and the degree bounds and gcd 1 hold at '
      '12 random points: %s (%.1f s)' % (ok, time.time() - t0))
sys.exit(0 if ok else 3)
