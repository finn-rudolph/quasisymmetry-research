"""M69 helpers: read X38-format denominators, restrict candidate loci to a line, report gcds and which candidate
locus each common root lies on.  Candidate loci (polynomials in h, g, s):
  s, g, h, g-2h, g+4h, g+16h (X38's stripped and residual lines at h = 3: s, g, g-6, g+12, g+48),
  Fq = 48 g s - (g - 8h)(g + 14h)        (homogeneous quadric extension of X38's conic),
  Fc = 16 h g s - (g - 8h)(g + 14h)      (cubic extension),
  Fc' = 16 h g s + (g - 8h)(g + 14h)     (sign mirror of Fc under (h, g, s) -> -(h, g, s)),
  F3 = 48 g s - (g - 24)(g + 42)         (X38's conic as an h-independent cylinder),
  h-s, 4h+5g, 2h+s, 5h+4s, g-4h+4s, g-2h+2s, g+8h (recorded planes: M31 drops, X39, D_ell boundary, M46, M64).
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)
"""
from flint import nmod_poly

CANDS = {
    's': lambda h, g, s: s, 'g': lambda h, g, s: g, 'h': lambda h, g, s: h,
    'g-2h': lambda h, g, s: g - 2 * h, 'g+4h': lambda h, g, s: g + 4 * h, 'g+16h': lambda h, g, s: g + 16 * h,
    'Fq=48gs-(g-8h)(g+14h)': lambda h, g, s: 48 * g * s - (g - 8 * h) * (g + 14 * h),
    'Fc=16hgs-(g-8h)(g+14h)': lambda h, g, s: 16 * h * g * s - (g - 8 * h) * (g + 14 * h),
    "Fc'=16hgs+(g-8h)(g+14h)": lambda h, g, s: 16 * h * g * s + (g - 8 * h) * (g + 14 * h),
    'F3=48gs-(g-24)(g+42)': lambda h, g, s: 48 * g * s - (g - 24) * (g + 42),
    'h-s': lambda h, g, s: h - s, '4h+5g': lambda h, g, s: 4 * h + 5 * g, '2h+s': lambda h, g, s: 2 * h + s,
    '5h+4s': lambda h, g, s: 5 * h + 4 * s, 'g-4h+4s': lambda h, g, s: g - 4 * h + 4 * s,
    'g-2h+2s': lambda h, g, s: g - 2 * h + 2 * s, 'g+8h': lambda h, g, s: g + 8 * h,
}


def load_den(fn, P):
    L = open(fn).read().splitlines()
    if L[0].startswith('Last updated'):
        L = L[1:]
    assert L[0] == 'P %d' % P, (fn, L[0])
    return nmod_poly(list(map(int, L[1].split())), P)


def line_polys(line, P):
    """(h, g, s) affine in T: each pair (b, c) -> b + c T as nmod_poly."""
    return [nmod_poly([b % P, c % P], P) for b, c in line]


def cand_on_line(name, line, P):
    h, g, s = line_polys(line, P)
    return CANDS[name](h, g, s)


def classify(G, line, P):
    """For each irreducible factor q of G (with multiplicity): the candidate loci whose restriction to the line is
    divisible by q."""
    _, fs = G.factor()
    out = []
    for q, e in sorted(fs, key=lambda x: (x[0].degree(), str(x[0]))):
        hits = []
        for name in CANDS:
            c = cand_on_line(name, line, P)
            if c != 0 and c % q == 0:
                hits.append(name)
            elif c == 0:
                hits.append(name + '(line inside)')
        out.append((q.degree(), e, hits))
    return out


def report_gcd(name, X, Y, line, P):
    G = X.gcd(Y)
    print('GCD %s: degrees %d, %d -> gcd degree %d' % (name, X.degree(), Y.degree(), G.degree()), flush=True)
    for d, e, hits in classify(G, line, P):
        print('   factor degree %d ^%d : %s' % (d, e, ', '.join(hits) if hits else 'NO RECORDED LOCUS'), flush=True)
    return G
