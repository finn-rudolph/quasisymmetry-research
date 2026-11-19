# Last updated 2026-11-19 16:00 by M57
"""exact_geom.py: exact (over Z) local data of the certificate denominators D_k(h0, g0) used by the closure lemma
(theorem.md, Lemma C).  For each certificate (recon_biv.py JSON):
  - monomial content h^a g^b of D; D' = D / (h^a g^b); total degree d, deg_h, deg_g; the h-leading coefficient of D'
    (must be the non-zero constant coefficient of h^d, so [1:0:0] is not on D' = 0);
  - order m0 of D' at the origin (smallest total degree of a term);
  - weighted order at [0:1:0] in the chart u = h/g, w = 1/g with weights (2, 1): min over terms h^a g^b of d + a - b;
  - on g = 0: the exact multiplicity of h and of q4 = 32 h^4 - 16 h^2 - 3 in D'(h, 0), and of q4 in the coefficient
    of g^1 (q4^2 | D'(h, 0) and q4 | [g^1] D' mean: D' has multiplicity >= 2 at the four points (eta, 0), q4(eta) = 0);
  - for all files: gcd over Q of the D'(h, 0);
  - with --factor: the factorisation of D' over Q (flint), with a time limit by the caller.
usage: exact_geom.py CERT1.json [CERT2.json ...] [--factor]"""
import sys, json, time
from flint import fmpz_mpoly_ctx, fmpz_poly, Ordering

sys.set_int_max_str_digits(0)
T0 = time.time()
ctx = fmpz_mpoly_ctx.get(('h', 'g'), Ordering.lex)
q4 = fmpz_poly([-3, 0, -16, 0, 32])
H = fmpz_poly([0, 1])


def mult(f, p):
    k = 0
    while not f.is_zero():
        q, r = divmod(f, p)
        if not r.is_zero():
            break
        f = q
        k += 1
    return k


def main():
    files = [a for a in sys.argv[1:] if a.endswith('.json')]
    restr = []
    for fn in files:
        cert = json.load(open(fn))
        D = {(int(a), int(b)): int(c) for a, b, c in cert['D']}
        va = min(a for a, b in D)
        vb = min(b for a, b in D)
        Dp = {(a - va, b - vb): c for (a, b), c in D.items()}
        d = max(a + b for a, b in Dp)
        degh = max(a for a, b in Dp)
        degg = max(b for a, b in Dp)
        lc = Dp.get((d, 0))
        m0 = min(a + b for a, b in Dp)
        wo = min(d + a - b for a, b in Dp)
        g0 = fmpz_poly([Dp.get((a, 0), 0) for a in range(degh + 1)])
        g1 = fmpz_poly([Dp.get((a, 1), 0) for a in range(degh + 1)])
        restr.append(g0)
        print('%s (order %s, content sha256 %s):' % (fn, cert.get('order'), cert.get('content_sha256')))
        print('   monomial content h^%d g^%d; D\': %d terms, total degree %d, deg_h %d, deg_g %d' % (
            va, vb, len(Dp), d, degh, degg))
        print('   h-leading coefficient of D\' = coefficient of h^%d: %s (non-zero constant: %s)' % (
            d, 'present' if lc else 'ABSENT', bool(lc) and degh == d))
        print('   order at the origin m0 = %d; weighted order at [0:1:0] (weights u:2, w:1) = %d' % (m0, wo))
        print('   D\'(h,0): degree %d, multiplicity of h %d, of q4 %d; [g^1]D\': multiplicity of q4 %d' % (
            g0.degree(), mult(g0, H), mult(g0, q4), mult(g1, q4)))
        lo = [(a, b, c) for (a, b), c in Dp.items() if a + b == m0]
        print('   lowest form: %d terms; coefficient bits <= %d' % (len(lo), max(abs(c).bit_length() for _, _, c in lo)))
        if '--factor' in sys.argv:
            t = time.time()
            P = ctx.from_dict(Dp)
            c, fac = P.factor()
            print('   factorisation of D\' over Q (%.1f s): content %s, factors (total degree, multiplicity) %s' % (
                time.time() - t, c, [(f.total_degree(), e) for f, e in fac]), flush=True)
    if len(restr) > 1:
        G = restr[0]
        for f in restr[1:]:
            G = G.gcd(f)
        rest = G
        k = mult(rest, H)
        for _ in range(k):
            rest = rest // H
        kq = mult(rest, q4)
        for _ in range(kq):
            rest = rest // q4
        print('gcd over Q of the D\'(h, 0): degree %d = h^%d * q4^%d * (degree %d)' % (G.degree(), k, kq, rest.degree()))
    print('[%.1fs] done' % (time.time() - T0))


if __name__ == '__main__':
    main()
