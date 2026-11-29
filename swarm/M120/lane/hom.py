"""M120: the 29 selected stage-15 equations (a = 0) as weighted-homogeneous polynomials.

Weights (the scaling chi_lambda(p) = chi(lambda p)/lambda, which keeps (N1) and maps the normalisation (N2)
d_x d_y chi(0) = 1 to kappa = lambda): kappa, b, g have weight 1; r_k, i_k, b_k, t_{k,1} have weight k.
homog29() returns (names, weights, polys): names = ['k', 'b', 'g', ...unknowns], polys = [(group, {exp: Fraction})],
each homogenised with k (= kappa).  The reflection z -> -z: b, g, i_k, b_k, t_k odd; r_k, kappa even.

Usage: swarm/sw run M120 swarm/M120/lane/hom.py      (prints degrees, parities and monomial counts)
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sysgen  # noqa: E402


def weight(name):
    if name in ("k", "b", "g"):
        return 1
    return int(name[1])


def odd(name):
    return name in ("b", "g") or name[0] in "ibt" and name != "k" and name[0] != "r" and name not in ("b", "g") \
        and name[0] in "ibt"


def homog29():
    groups, names0 = sysgen.raw29()
    names = ["k"] + names0
    w = [weight(n) for n in names]
    polys = []
    for d in sorted(groups):
        for e in groups[d]:
            f = sysgen.parse(e, names0)
            D = max(sum(wi * ei for wi, ei in zip(w[1:], m)) for m in f)
            h = {}
            for m, c in f.items():
                wm = sum(wi * ei for wi, ei in zip(w[1:], m))
                h[(D - wm,) + tuple(m)] = c
            polys.append((d, h))
    return names, w, polys


def count_monomials(weights, D):
    """Number of monomials of weighted degree d for d = 0..D."""
    c = [1] + [0] * D
    for w in weights:
        for d in range(w, D + 1):
            c[d] += c[d - w]
    return c


if __name__ == "__main__":
    names, w, polys = homog29()
    par = [1 if (n in ("b", "g") or (n[0] in "ibt" and n not in ("k",))) else 0 for n in names]
    par[names.index("k")] = 0
    for d, h in polys:
        D = {sum(wi * ei for wi, ei in zip(w, m)) for m in h}
        P = {sum(pi * ei for pi, ei in zip(par, m)) % 2 for m in h}
        kdeg = sorted({m[0] for m in h})
        print(f"group {d}: weighted degree {D}, z-parity {P}, {len(h)} terms, kappa exponents {kdeg}")
    for label, ws in (("V1 all 22", w),
                      ("V2 no i (b, g, k)", [x for n, x in zip(names, w) if n[0] != "i"]),
                      ("V3 no i, fixed beta (g, k)", [x for n, x in zip(names, w) if n[0] != "i" and n != "b"])):
        print(label, count_monomials(ws, 24))
