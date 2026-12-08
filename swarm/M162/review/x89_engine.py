"""M162 referee: cross-checks of the lane's q statements with X89's OWN engine (swarm/X89/radial.py, rows from the
X88 referee's own.py exporter), not the indep_face.py solver the lane used.

Modes
  kzero C0 D0   weights (2,3), k = 0, all other profiles symbolic: faces (weight 21) of D12, D14, D17; their non-g
                part against the lane's  h z^6 phi (alpha_j hFGG + beta_j wGGG)  (q.md sec. 3); face of B1.
  kface         weights (4,5), line (3,5), all profiles symbolic: N1 at weights 40..44, D12 at 35..39 (q/faces_k.txt).
  layer C0 D0   weights (1,9), g, k and all profiles symbolic: union over the residual rows of the constant monomials
                (Taylor variables) in [z^m h^n] At_i, n = 0, 1, m <= 8, At_i = A_i + B_i s1/2 (q.md Prop. Q2).
Usage: swarm/sw run M162 swarm/M162/review/x89_engine.py MODE [C0 D0]
"""
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89"))
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
from collision_faces import PARAMS  # noqa: E402
from radial import Radial  # noqa: E402

t0 = time.time()
mode = sys.argv[1]
pos = (1, int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) >= 4 else (1, 3, 5)


def tosym(r, p):
    S = sp.symbols(r.ring.names())
    return sum((sp.Rational(int(c.p), int(c.q)) * sp.Mul(*[x ** int(e) for x, e in zip(S, m)])
                for m, c in p.terms()), sp.Integer(0))


def wpart(r, p, w):
    return r.ring.from_dict({m: c for m, c in p.terms() if r.wz * m[0] + r.wh * m[1] == w})


if mode == "kzero":
    params = tuple(p for p in PARAMS if p != "k")
    r = Radial(24 + 3, (2, 3), {}, params, position=pos, indices=(0, 3, 6, 1, 2, 4, 7), reparam=True)
    vals, rem = r.solve()
    print(f"kzero line {pos}: solved, pivots {r.pivots} [{time.time()-t0:.0f}s]", flush=True)
    S = dict(zip(r.ring.names(), sp.symbols(r.ring.names())))
    z, h, g = S["z"], S["h"], S["g"]
    hFGG = S["lFF"] + S["hF"] * (S["lGG"] + S["omG"] ** 2)
    wGGG = S["mGGG"] + 3 * S["omG"] * S["lGG"] + S["omG"] ** 3
    phi = 343 * g * z ** 3 - 210 * z ** 3 - 15212160 * h ** 2
    lane = {2: (sp.Rational(-81, 70), 0), 4: (sp.Rational(-9, 7), sp.Rational(-3, 14)),
            7: (sp.Rational(9, 7), sp.Rational(-3, 14))}
    A1, B1 = rem[1]
    bface = sp.factor(tosym(r, wpart(r, B1, 6)))
    print("B1 face (weight 6):", bface, flush=True)
    others = [S[n] for n in r.ring.names()[2:] if n != "g"]
    ratios = {}
    for j in (2, 4, 7):
        A, B = rem[j]
        D = r.cut(A1 * B - A * B1, 21)
        low = min((2 * m[0] + 3 * m[1] for m, c in D.terms()), default=None)
        f = sp.expand(tosym(r, wpart(r, D, 21)))
        core = f.subs({x: 0 for x in others})
        nz = sp.expand(f - core)
        print(f"D1{j}: lowest weight {low}; non-g part of the weight-21 face: {sp.factor(nz)}", flush=True)
        if pos == (1, 3, 5):
            al, be = lane[j]
            pred = sp.expand(h * z ** 6 * phi * (al * hFGG + be * wGGG))
            q = sp.cancel(nz / pred)
            ratios[j] = q
            print(f"   ratio to the lane's h z^6 phi (alpha hFGG + beta wGGG): {q}", flush=True)
    if ratios:
        print("one common constant ratio for D12, D14, D17:", len(set(ratios.values())) == 1
              and all(v.is_number for v in ratios.values()), flush=True)
elif mode == "kface":
    r = Radial(44 + 5, (4, 5), {}, PARAMS, position=pos, indices=(0, 3, 6, 1, 2), reparam=True)
    vals, rem = r.solve()
    print(f"kface line {pos}: solved [{time.time()-t0:.0f}s]", flush=True)
    s0, s1 = vals[2]
    A1, B1 = rem[1]
    A2, B2 = rem[2]
    N = r.cut(A1 * A1 + A1 * B1 * s1 - B1 * B1 * s0, 44)
    D = r.cut(A1 * B2 - A2 * B1, 39)
    for w in range(min(4 * m[0] + 5 * m[1] for m, c in N.terms()), 45):
        print(f"N1 weight {w}:", sp.factor(tosym(r, wpart(r, N, w))), flush=True)
    for w in range(min(4 * m[0] + 5 * m[1] for m, c in D.terms()), 40):
        print(f"D12 weight {w}:", sp.factor(tosym(r, wpart(r, D, w))), flush=True)
elif mode == "layer":
    N = 8
    r = Radial(N + 2 * (N + 1), (1, N + 1), {}, PARAMS, position=pos, indices=range(24), reparam=True)
    vals, rem = r.solve()
    print(f"layer line {pos}: solved, pivots {r.pivots} [{time.time()-t0:.0f}s]", flush=True)
    s0, s1 = vals[2]
    names = r.ring.names()
    gens = dict(zip(names, r.ring.gens()))
    # Taylor variables: H3 = h_FGG (in lFF), W2 = w_GG/w0 (in lGG), W3 = w_GGG/w0 (in mGGG), B3 = w_FGG/w0 (in b)
    sub = []
    for n, x in zip(names, r.ring.gens()):
        if n == "lFF":
            sub.append(x - gens["hF"] * gens["lGG"])
        elif n == "mGGG":
            sub.append(x - 3 * gens["omG"] * gens["lGG"] + 2 * gens["omG"] ** 3)
        elif n == "lGG":
            sub.append(x - gens["omG"] ** 2)
        elif n == "b":
            sub.append(x - gens["k"] * gens["omG"])
        else:
            sub.append(x)
    REN = {"lFF": "H3", "mGGG": "W3", "lGG": "W2", "b": "B3"}
    half = r.ring.constant(1) / 2
    for n in (0, 1):
        for m in range(N + 1):
            occ = set()
            for i, (A, B) in rem.items():
                At = A + B * s1 * half
                X = r.ring.from_dict({(0, 0) + tuple(e[2:]): c for e, c in At.terms() if e[0] == m and e[1] == n})
                if X:
                    X = X.compose(*sub)
                    for e, c in X.terms():
                        occ.add("*".join((f"{REN.get(nm, nm)}^{e[j]}" if e[j] > 1 else REN.get(nm, nm))
                                         for j, nm in enumerate(names) if j >= 2 and e[j]) or "1")
            print(f"z^{m} h^{n}: constants {sorted(occ)}", flush=True)
print(f"done [{time.time()-t0:.0f}s]")
