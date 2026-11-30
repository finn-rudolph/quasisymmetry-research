"""M123 brief writer: rational reconstruction (Pade, maximal-quotient rule) of power series written by price_series,
then the gcd of the denominators of several preconditioners, factored mod p.

usage: swarm/sw run M123 swarm/M123/brief/recon.py SERIES [SERIES ...] [--out DEN.txt] [--factor-all]
For each series f = sum f_j x^j (x = t - t*), mod x^N: the extended Euclidean algorithm on (x^N, f); the step with the
largest quotient degree q gives f = num/den with deg num + deg den = N - q (exactly, if N exceeds the true degrees).
A gap q of 30 or more is taken as stable (a false reconstruction has q small with high probability); a smaller gap
means NOT STABLE: more terms are needed. The gcd of the stable denominators is printed in t (x shifted back), with its
factorisation mod p (degrees and multiplicities; linear factors as roots t0).
"""
import sys
from flint import nmod_poly


def read(path):
    lines = open(path).read().split()
    p, tstar, n, r = map(int, lines[:4])
    return p, tstar, [int(x) for x in lines[4:4 + n]]


def mqrr(f, n, p):
    r0, r1 = nmod_poly([0] * n + [1], p), nmod_poly(f, p)
    v0, v1 = nmod_poly([0], p), nmod_poly([1], p)
    best = (-1, None, None)
    while r1 != 0:
        q, r2 = divmod(r0, r1)
        if q.degree() > best[0]:
            best = (q.degree(), r1, v1)
        r0, r1 = r1, r2
        v0, v1 = v1, v0 - q * v1
    return best


def shift(poly, a, p):
    """poly(x) -> poly(t - a) as a polynomial in t."""
    out = nmod_poly([0], p)
    lin = nmod_poly([(-a) % p, 1], p)
    for c in reversed(poly.coeffs()):
        out = out * lin + c
    return out


def main():
    args = sys.argv[1:]
    outpath = None
    factor_all = '--factor-all' in args
    args = [a for a in args if a != '--factor-all']
    if '--out' in args:
        k = args.index('--out'); outpath = args[k + 1]; del args[k:k + 2]
    dens = []
    for path in args:
        p, tstar, f = read(path)
        n = len(f)
        gap, num, den = mqrr(f, n, p)
        stable = gap >= 30
        print(f'{path}: N = {n}, best quotient degree {gap}: deg num {num.degree()}, deg den {den.degree()}'
              f' -> {"STABLE" if stable else "NOT STABLE"}', flush=True)
        if stable:
            dens.append(shift(den, tstar, p))
    if not dens:
        print('no stable denominator'); return 3
    g = dens[0]
    for d in dens[1:]:
        g = g.gcd(d)
    g = g * pow(int(g.coeffs()[-1]), -1, p) if g.degree() >= 0 else g
    print(f'gcd of {len(dens)} denominators: degree {g.degree()}')
    for d in (dens if factor_all else []):
        lc = d.coeffs()[-1]
        fac = (d * pow(int(lc), -1, p)).factor()[1]
        print('  denominator factor degrees (deg^mult):', sorted(((f.degree(), m) for f, m in fac), reverse=True)[:40])
    if g.degree() > 0:
        c, fac = g.factor()
        desc = []
        for f, m in sorted(fac, key=lambda x: (x[0].degree(), x[1])):
            if f.degree() == 1:
                cs = f.coeffs(); desc.append(f'(t - {(-int(cs[0]) * pow(int(cs[1]), -1, p)) % p})^{m}')
            else:
                desc.append(f'[deg {f.degree()}]^{m}')
        print('gcd factors:', ' '.join(desc))
    if outpath:
        open(outpath, 'w').write(' '.join(str(int(c)) for c in g.coeffs()) + '\n')


if __name__ == '__main__':
    sys.exit(main())
