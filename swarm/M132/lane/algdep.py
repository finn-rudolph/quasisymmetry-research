"""M132: p-adic algebraic recognition by LLL. For a coordinate w (13-adic, from lift_p13_<e>.json), find a small
integer polynomial f of degree <= d with f(w) = 0 mod 13^P (P <= e), for d = 1..DMAX.
Lattice {a in Z^(d+1): sum a_i w^i = 0 mod 13^P}; a genuine minimal polynomial of height H shows up as a first
LLL vector much shorter than the generic 13^(P/(d+1)), and stable when P is changed.
Usage: python algdep.py LIFTFILE NAME DMAX [P] [STEP]
NAME: a coordinate (gam, bet, rho, hF, hFF, omF, lFF, lGG) or an expression in them (python, k = 1 chart).
"""
import json, math, sys, time
from flint import fmpz_mat, fmpz_poly

lift = json.loads(open(sys.argv[1]).read())
name = sys.argv[2]
DMAX = int(sys.argv[3])
e = lift['e']
P = int(sys.argv[4]) if len(sys.argv) > 4 else e
STEP = int(sys.argv[5]) if len(sys.argv) > 5 else 1
M = 13 ** P
env = {k: int(v) for k, v in zip(lift['names'], lift['x'])}
w = eval(name, {}, env) % M
print('%s mod 13^%d; generic first-vector log10 size ~ P log10(13)/(d+1)' % (name, P))
for d in range(STEP, DMAX + 1, STEP):
    t0 = time.time()
    rows = [[0] * (d + 1) for _ in range(d + 1)]
    rows[0][0] = M
    pw = 1
    for i in range(1, d + 1):
        pw = pw * w % M
        rows[i][0] = (-pw) % M
        rows[i][i] = 1
    B = fmpz_mat(rows).lll()
    v = [int(B[0, j]) for j in range(d + 1)]
    size = math.log10(max(1, max(abs(c) for c in v)))
    gen = P * math.log10(13) / (d + 1)
    f = fmpz_poly(v)
    fac = f.factor()
    print('d=%3d  log10|first| = %8.1f  generic %8.1f  ratio %.3f  (%.1fs)' % (d, size, gen, size / gen,
                                                                              time.time() - t0), flush=True)
    if size < 0.5 * gen:
        print('  FOUND candidate polynomial:', f)
        print('  factors:', [(str(g), m) for g, m in fac[1]])
        # which factor vanishes at w
        for g, m in fac[1]:
            cs = [int(c) for c in g.coeffs()]
            val = sum(c * pow(w, i, M) for i, c in enumerate(cs)) % M
            k = 0
            while val and val % 13 == 0:
                val //= 13; k += 1
            print('   factor deg %d: 13-adic valuation at w: %s' % (g.degree(), 'inf(>=P)' if val == 0 else k))
        break
