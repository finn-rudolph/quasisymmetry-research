"""M193 sizing: smaller forms of the identity behind `QS.RowLift.row_N` (M190's certificate N).

Run from the repository root: `swarm/sw run M193 lean-pressure/gen/rowlift_alt_sizing.py [ROW]` (ROW = C, M or N;
default N).

Rebuilds M190's certificate N exactly as `lean-pressure/gen/rowlift_cert.py` does and measures
- the baseline (one pair per lift, guard multipliers g1, g2),
- grouping the multipliers by jet (one pair per distinct jet),
- the Laurent form: ki -> 1/k, ni -> 1/nu (or k -> 1/ki, nu -> 1/ni) in every factor, cleared by a
  common power; the identity then holds exactly, without guards,
- reduction modulo the guards (cancel k*ki and nu*ni) of every factor, with new guard multipliers.
Sizes are counts of product terms (|q| * |p| per pair, 2 |g| per guard pair) and a merge-work estimate.
"""
import math
import sys
import time

sys.path.insert(0, "lean-pressure/gen")
import rowlift_cert as G  # noqa: E402

X = G.X
R = X.ring
IK, IKI, INU, INI = (X.names.index(s) for s in ("k", "ki", "nu", "ni"))


def build():
    src = X.raw()
    red = X.reduced(src, width=4)
    rows = dict(src)
    rows.update({"Q": src["Q2"], "C": red["C"], "M": red["M"], "N": red["N"]})
    alias = {"Q": "Q2"}
    rec = G.recipes()
    need = {}
    for r, (b, terms) in rec.items():
        need.setdefault(b, 0)
        need.setdefault(r, 0)
        for _, _, l, j in terms:
            l = alias.get(l, l)
            need[l] = max(need.get(l, 0), j)
    scale = {l: G.den(rows[l]) for l in need}
    jets = {}
    for l, top in need.items():
        jets[(l, 0)] = rows[l] * scale[l]
        for j in range(1, top + 1):
            jets[(l, j)] = G.dfree(jets[(l, j - 1)])
    r = ROW
    b, terms = rec[r]
    ms = [(sg * m / scale[alias.get(l, l)], alias.get(l, l), j) for sg, m, l, j in terms]
    S = 1
    for d in [scale[b], scale[r]] + [G.den(m) for m, _, _ in ms]:
        S = S * d // math.gcd(S, d)
    pairs = [(R.constant(S // scale[b]), (b, 0))]
    pairs += [(m * S, (l, j)) for m, l, j in ms]
    pairs.append((R.constant(-(S // scale[r])), (r, 0)))
    return jets, pairs


ROW = sys.argv[1] if len(sys.argv) > 1 else "N"   # M190's rows C, M, N
G1 = X.g["k"] * X.g["ki"] - 1
G2 = X.g["nu"] * X.g["ni"] - 1


def guards(F):
    g1, r1 = divmod(F, G1)
    g2, r2 = divmod(r1, G2)
    assert r2 == 0
    return g1, g2


def merge_work(pairs):
    """Rough cost of checkSum: per pair |q| |p| ceil(log2 |q|) for mulP's balanced sum, then the final
    balanced sum over the products."""
    w, tot = 0, 0
    for q, p in pairs:
        w += len(q) * len(p) * max(1, math.ceil(math.log2(max(len(q), 1))))
        tot += len(q) * len(p)
    w += tot * max(1, math.ceil(math.log2(len(pairs))))
    return w


def laurent(f, elim):
    """Substitute and clear: elim='ki' replaces ki by 1/k and ni by 1/nu; elim='k' replaces k by 1/ki and
    nu by 1/ni. Returns (poly, s1, s2) with poly = t1^s1 t2^s2 f(substituted), t1, t2 the kept variables."""
    if elim == "ki":
        keep1, drop1, keep2, drop2 = IK, IKI, INU, INI
    else:
        keep1, drop1, keep2, drop2 = IKI, IK, INI, INU
    terms = list(zip(f.coeffs(), f.monoms()))
    s1 = max([0] + [m[drop1] - m[keep1] for _, m in terms])
    s2 = max([0] + [m[drop2] - m[keep2] for _, m in terms])
    d = {}
    for c, m in terms:
        e = list(m)
        e[keep1] = m[keep1] - m[drop1] + s1
        e[drop1] = 0
        e[keep2] = m[keep2] - m[drop2] + s2
        e[drop2] = 0
        e = tuple(e)
        d[e] = d.get(e, 0) + c
    d = {e: c for e, c in d.items() if c != 0}
    return R.from_dict(d) if d else R.constant(0), s1, s2


def mono(i, e):
    return X.ring.gens()[i] ** e


def main():
    t0 = time.time()
    jets, pairs = build()
    print(f"build {time.time() - t0:.1f} s")
    F = sum((m * jets[k] for m, k in pairs), X.zero)
    g1, g2 = guards(F)
    base = [(m, jets[k]) for m, k in pairs] + [(G1, g1), (G2, g2)]
    print(f"baseline: pairs {len(base)}, product terms {sum(len(q) * len(p) for q, p in base)}, "
          f"g1 {len(g1)}, g2 {len(g2)}, merge work {merge_work(base)}")
    # grouping by jet
    groups = {}
    for m, k in pairs:
        groups[k] = groups.get(k, X.zero) + m
    gp = [(groups[k], jets[k]) for k in groups] + [(G1, g1), (G2, g2)]
    print(f"grouped: pairs {len(gp)}, product terms {sum(len(q) * len(p) for q, p in gp)}, "
          f"merge work {merge_work(gp)}")
    for k in groups:
        print(f"  {k}: mult {len(groups[k])} (from {sum(len(m) for m, kk in pairs if kk == k)}), jet {len(jets[k])}")
    # where do ki, ni occur
    for name, f in [("F", F)] + [(f"M{k}", groups[k]) for k in groups] + [(f"J{k}", jets[k]) for k in groups]:
        degs = dict(zip(X.names, f.degrees()))
        print(f"  degrees {name}: k {degs['k']} ki {degs['ki']} nu {degs['nu']} ni {degs['ni']}")
    # Laurent forms
    for elim in ("ki", "k"):
        lp, sh = [], []
        for k in groups:
            M, a1, a2 = laurent(groups[k], elim)
            J, b1, b2 = laurent(jets[k], elim)
            lp.append((M, J))
            sh.append((a1 + b1, a2 + b2))
        T1 = max(s for s, _ in sh)
        T2 = max(s for _, s in sh)
        v1, v2 = (IK, INU) if elim == "ki" else (IKI, INI)
        tot = sum((mono(v1, T1 - s1) * mono(v2, T2 - s2) * M * J for (M, J), (s1, s2) in zip(lp, sh)), X.zero)
        assert tot == 0, len(tot)
        print(f"laurent elim {elim}: product terms {sum(len(q) * len(p) for q, p in lp)}, shifts {T1} {T2}, "
              f"merge work {merge_work(lp)}")
        for (M, J), k in zip(lp, groups):
            print(f"  {k}: mult {len(M)} (from {len(groups[k])}), jet {len(J)} (from {len(jets[k])})")
        # unmerged output size
        sup = set()
        for M, J in lp:
            sup |= set((M * J).monoms())
        print(f"  distinct output monomials of the products: {len(sup)}")
        # same without grouping
        lp2 = []
        for m, k in pairs:
            M, _, _ = laurent(m, elim)
            J, _, _ = laurent(jets[k], elim)
            lp2.append((M, J))
        print(f"  ungrouped laurent product terms {sum(len(q) * len(p) for q, p in lp2)}")
    # reduction modulo the guards
    rp = [(X.red(groups[k]), X.red(jets[k])) for k in groups]
    Fr = sum((M * J for M, J in rp), X.zero)
    h1, h2 = guards(Fr)
    rp2 = rp + [(G1, h1), (G2, h2)]
    print(f"reduced factors: product terms {sum(len(q) * len(p) for q, p in rp2)}, g1 {len(h1)} g2 {len(h2)}, "
          f"merge work {merge_work(rp2)}")
    sup = set()
    for M, J in [(groups[k], jets[k]) for k in groups]:
        sup |= set((M * J).monoms())
    print(f"grouped unreduced: distinct output monomials of the products {len(sup)}")
    print(f"total {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
