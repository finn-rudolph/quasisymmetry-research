"""M160 first test: X89's N = 0 skeleton with fewer rows (9 = 6H03, W12, W21; 12 = + H22; 24 = control).

A. Truth samples: at random rational positions and profiles, is the affine velocity fibre of the subset empty?
B. X89's closed fibre at the radial state limit, direction (C0, D0): dimension and length of I_0, of I_0 : h^oo,
   and of J_0 = I_0 + all lifted boundary syzygies of the subset up to a degree; local lengths at p_u, p_v, q.
C. Velocity boundary of the subset at G = 0 and G random: Hilbert polynomial on the cover (X88: 4n+30, 4n+26).
D. Local four-jet dimensions at p_u, p_v at a random generic position and profile (X89 Sec. 3 with numbers).
Everything mod 32003 through qslib.singular (fail-closed); this is a screening test (CLAIM level), not a proof.
"""
import json
import random
import sys
from collections import defaultdict
from fractions import Fraction

import common
from common import SUBSETS
from flint import fmpq, fmpq_mpoly_ctx, fmpz_mat

from qslib import singular
from generators import DEGREES, STATE_DEGREES, UNITS, data, own, chart
import lifts as X89lifts
from state_ranks import macaulay, integer_matrix

P = 32003
VEL = ("a", "u", "v", "e")
RC = fmpq_mpoly_ctx.get(("a", "u", "v", "w", "h"))
RA = fmpq_mpoly_ctx.get(VEL)


def cover(f):
    return RC.from_dict({(a, u, v, 2*e, h): c*2**int(e) for (a, u, v, e, h), c in f.terms()})


_cache = {}


def rowdata(i):
    if i not in _cache:
        _cache[i] = list(data(i))
    return _cache[i]


def specialize(i, pos, prof):
    """Row i at numeric positions and profiles: a polynomial in (a,u,v,e) over Q."""
    out = defaultdict(Fraction)
    t0, c0, d0 = pos
    for (t, c, d, a, u, v, e, *pe), co in rowdata(i):
        val = Fraction(int(co.p), int(co.q))*t0**t*c0**c*d0**d
        for x, k in zip(prof, pe):
            if k:
                val *= x**k
        out[a, u, v, e] += val
    return {m: c for m, c in out.items() if c}


def homog(f, deg):
    R5 = fmpq_mpoly_ctx.get(("a", "u", "v", "e", "h"))
    return R5.from_dict({(a, u, v, e, deg-a-u-v-2*e): fmpq(c.numerator, c.denominator) for (a, u, v, e), c in f.items()})


def sing(script, label, timeout=600):
    res = singular.run(script, timeout=timeout, max_rss_gb=0.9, cores="8-11")
    if not res.ok:
        print(label, "SINGULAR FAILED", res.reason, res.error_lines[:5], flush=True)
        raise SystemExit(3)
    return res.values


HILB = """
proc satur(ideal I, poly h) {
  ideal S = std(I); ideal T = std(quotient(S, h));
  while (size(reduce(T, S, 1)) != 0) { S = T; T = std(quotient(S, h)); }
  return(S);
}
"""


def hf_from(q, nvars, n):
    from math import comb
    q = [int(x) for x in q.split(",")]
    return sum(q[i]*comb(n-i+nvars-1, nvars-1) for i in range(min(n+1, len(q))))


def projective_report(polys, label, extra=""):
    """dim, degree, Hilbert function at 30, 31 of I, of I : h^oo; polys on the cover ring."""
    names = RC.names()
    src = [singular.ring(P, names), singular.ideal(polys, names, char=P), HILB, extra, """
ideal B = std(I);
ideal S = satur(I, h);
""", singular.emit("dimI", "dim(B)"), singular.emit("hfI", "hilb(B,1)"),
           singular.emit("dimS", "dim(S)"), singular.emit("hfS", "hilb(S,1)")]
    v = sing("\n".join(src), label)
    h30, h31 = (hf_from(v["hfI"], 5, n) for n in (30, 31))
    s30, s31 = (hf_from(v["hfS"], 5, n) for n in (30, 31))
    print(f"  {label}: I: dim(cone) {v['dimI']}, HF(30,31) = {h30},{h31} (slope {h31-h30});"
          f" I:h^oo: dim(cone) {v['dimS']}, HF(30,31) = {s30},{s31}", flush=True)
    return v


def part_a(sub, seeds):
    print("A. affine fibre at random positions and profiles", flush=True)
    out = []
    for seed in seeds:
        rng = random.Random(seed)
        pos = tuple(Fraction(rng.randint(2, 30), rng.randint(1, 7)) for _ in range(3))
        prof = tuple(Fraction(rng.randint(-30, 30), rng.randint(1, 7)) for _ in own.PROF)
        polys = [RA.from_dict({m: fmpq(c.numerator, c.denominator) for m, c in specialize(i, pos, prof).items()})
                 for i in sub]
        src = [singular.ring(P, VEL), singular.ideal(polys, VEL, char=P), "ideal B = std(I);",
               singular.emit("dim", "dim(B)"), singular.emit("vdim", "vdim(B)")]
        v = sing("\n".join(src), f"A seed {seed}")
        print(f"  seed {seed}: affine dim {v['dim']}, vdim {v['vdim']}", flush=True)
        out.append((seed, v["dim"], v["vdim"]))
        if seed == seeds[0]:
            hom = [cover(homog(specialize(i, pos, prof), DEGREES[i])) for i in sub]
            projective_report(hom, f"seed {seed} projective (cover)")
    return out


def kernel(boundary, sub, n):
    """Homogeneous syzygies sum A_i b_i = 0 over Q[a,u,v,e,G] in degree n, rows of sub only (X89 find_lifts)."""
    def monomials(m):
        for e in range(m//2+1):
            for a in range(m-2*e+1):
                for u in range(m-2*e-a+1):
                    yield (a, u, m-2*e-a-u, e)
    gmax = 1
    cols = [(i, (*m, g)) for i in sub if n >= DEGREES[i] for m in monomials(n-DEGREES[i]) for g in range(gmax+1)]
    lines = defaultdict(dict)
    for j, (i, m) in enumerate(cols):
        for e, c in boundary[i].terms():
            key = tuple(int(a)+b for a, b in zip(e, m))
            lines[key][j] = c
    if not cols:
        return []
    from math import gcd, lcm
    A = fmpz_mat(len(lines), len(cols))
    for r, line in enumerate(lines.values()):
        den = lcm(*(int(v.q) for v in line.values()))
        for j, v in line.items():
            A[r, j] = (den//int(v.q))*int(v.p)
    K, dim = A.nullspace()
    rels = []
    for j in range(dim):
        k = [int(K[i, j]) for i in range(len(cols))]
        g = gcd(*k)
        rels.append([[i, *m, c//g] for (i, m), c in zip(cols, k) if c])
    return rels


def part_b(sub, pos, maxdeg):
    print(f"B. radial state limit at direction {pos}", flush=True)
    bs, fs = X89lifts.sources(pos)
    I0 = [cover(fs[i]) for i in sub]
    rels = []
    for n in range(min(DEGREES[i] for i in sub)+1, maxdeg+1):
        k = kernel(bs, sub, n)
        good = [r for r in k if X89lifts.corrected(r, bs, fs)]
        print(f"  syzygies of the boundary in degree {n}: {len(k)}, with nonzero correction {len(good)}", flush=True)
        rels += good
    L = [cover(X89lifts.corrected(r, bs, fs)) for r in rels]
    projective_report(I0, "I_0 (state limit)")
    v = projective_report(I0+L, f"J_0 = I_0 + {len(L)} lifts")
    # local lengths at the three points, as X89 state_ranks (I_0 only, before the cover)
    for centre, n in (("u", 4), ("v", 4), ("a", 5), ("u", 6), ("v", 6), ("a", 7)):
        loc = chart([fs[i] for i in sub], centre)
        h = loc[0].context().gen(3)
        dims = []
        for j in range(4):
            rows, N = macaulay(loc+([h**j] if j else []), (1, 1, 1, 1), n, False)
            dims.append(N-integer_matrix(rows, N).rank())
        print(f"  local T_n at centre {centre}, n = {n}: (whole, mod h, h^2, h^3) = {dims}", flush=True)
    return v


def part_c(sub):
    print("C. velocity boundary of the subset (cover ring), G = 0 and G = 7/3", flush=True)
    bs, fs = X89lifts.sources((1, 3, 5))
    RG = bs[0].context()
    R4 = fmpq_mpoly_ctx.get(("a", "u", "v", "w"))
    for G in (fmpq(0), fmpq(7, 3)):
        polys = []
        for i in sub:
            acc = defaultdict(fmpq)
            for (a, u, v, e, g), c in bs[i].terms():
                acc[a, u, v, 2*e] += c*2**int(e)*G**int(g)
            polys.append(R4.from_dict({m: c for m, c in acc.items() if c}))
        names = ("a", "u", "v", "w")
        src = [singular.ring(P, names), singular.ideal(polys, names, char=P), HILB, "ideal B = std(I);",
               singular.emit("dim", "dim(B)"), singular.emit("hf", "hilb(B,1)")]
        v = sing("\n".join(src), f"C G={G}")
        h30, h31 = (hf_from(v["hf"], 4, n) for n in (30, 31))
        print(f"  G = {G}: dim(cone) {v['dim']}, HF(30,31) = {h30},{h31} -> {h31-h30} n + {h30-30*(h31-h30)}", flush=True)


def part_d(sub, seed):
    print(f"D. local jets at p_u, p_v at a random generic point (seed {seed})", flush=True)
    rng = random.Random(seed)
    pos = tuple(Fraction(rng.randint(2, 30), rng.randint(1, 7)) for _ in range(3))
    prof = tuple(Fraction(rng.randint(-30, 30), rng.randint(1, 7)) for _ in own.PROF)
    fs = [homog(specialize(i, pos, prof), DEGREES[i]) for i in sub]
    for centre, n in (("u", 4), ("v", 4), ("u", 6), ("v", 6)):
        loc = chart(fs, centre)
        h = loc[0].context().gen(3)
        dims = []
        for j in range(4):
            rows, N = macaulay(loc+([h**j] if j else []), (1, 1, 1, 1), n, False)
            dims.append(N-integer_matrix(rows, N).rank())
        print(f"  centre {centre}, n = {n}: (whole, mod h, h^2, h^3) = {dims}", flush=True)


if __name__ == "__main__":
    which = sys.argv[1]
    parts = sys.argv[2] if len(sys.argv) > 2 else "ABCD"
    sub = SUBSETS[which]
    print("subset", which, sub, flush=True)
    if "A" in parts:
        part_a(sub, [11, 12])
    if "C" in parts:
        part_c(sub)
    if "B" in parts:
        part_b(sub, (1, 3, 5), int(sys.argv[3]) if len(sys.argv) > 3 else 8)
    if "D" in parts:
        part_d(sub, 11)
    print("done", flush=True)
