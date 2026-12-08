"""M162-a: read q/allpos_H*_G*.pkl and print the layers in Taylor variables.
Usage: swarm/sw run M162 swarm/M162/q/allpos_read.py H MG [mode]
mode: q1 (default) - [h^1 g^m] of At_i and B_i for all residual rows;
      q2 - [h^2 g^0] of At_i, split by position degree; visible part w.r.t. c_i;
"""
import pickle
import sys
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

H, MG = int(sys.argv[1]), int(sys.argv[2])
mode = sys.argv[3] if len(sys.argv) > 3 else "q1"
D = pickle.load(open(Path(__file__).with_name(f"allpos_H{H}_G{MG}.pkl"), "rb"))
NAMES = D["names"]
CTX = fmpq_mpoly_ctx.get(NAMES)
G = dict(zip(NAMES, CTX.gens()))


def load(d):
    return CTX.from_dict({m: fmpq(a, b) for m, (a, b) in d.items()})


# Taylor variables (valid for all omF): lFF = H3 - hF*W2, lGG = W2 - omG^2, mGGG = W3 - 3 omG W2 + 2 omG^3, b = B3 - k omG
sub = []
for n, x in zip(NAMES, CTX.gens()):
    if n == "lFF":
        sub.append(x - G["hF"] * G["lGG"])
    elif n == "mGGG":
        sub.append(x - 3 * G["omG"] * G["lGG"] + 2 * G["omG"] ** 3)
    elif n == "lGG":
        sub.append(x - G["omG"] ** 2)
    elif n == "b":
        sub.append(x - G["k"] * G["omG"])
    else:
        sub.append(x)
REN = {"lFF": "H3", "mGGG": "W3", "lGG": "W2", "b": "B3"}
At = {i: load(p).compose(*sub) for i, p in D["At"].items()}
B = {i: load(p).compose(*sub) for i, p in D["B"].items()}
PI = NAMES.index("k")      # first profile variable index


def part(p, n, m):
    return CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == n and e[1] == m})


def s_(p):
    out = str(p)
    for a, b in REN.items():
        out = out.replace(a, b)
    return out


def consts(p):
    occ = set()
    for e in p.monoms():
        occ.add("*".join((f"{REN.get(NAMES[j], NAMES[j])}^{e[j]}" if e[j] > 1 else REN.get(NAMES[j], NAMES[j]))
                         for j in range(PI, len(NAMES) - 1) if e[j]) or "1")
    return occ


def posdeg(e):
    return int(e[2] + e[3] + e[4] - e[5] - e[6] - e[7])


if mode == "q1":
    for m in range(MG + 1):
        print(f"=== [h^1 g^{m}] ===")
        for i in sorted(At):
            print(f"row {i:2d}: At = {s_(part(At[i], 1, m))}")
            print(f"        B  = {s_(part(B[i], 1, m))}")


def trunc(p, hmax=None):
    return CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs())
                          if e[1] <= MG and (hmax is None or e[0] <= hmax)})


def norm_l(p):
    """Laurent normalisation (t*ti = 1, ...)."""
    out = {}
    for e, c in zip(p.monoms(), p.coeffs()):
        e = list(e)
        for a, b in ((2, 5), (3, 6), (4, 7)):
            q = min(e[a], e[b])
            e[a] -= q
            e[b] -= q
        out[tuple(e)] = out.get(tuple(e), 0) + c
    return CTX.from_dict({e: c for e, c in out.items() if c})


def bygm(p, n):
    """{m: constants of [h^n g^m] p}"""
    return {m: sorted(consts(part(p, n, m))) for m in range(MG + 1)}


if mode == "q1g":
    vals = [load(v).compose(*sub) for v in D["vals"]]
    s0, s1 = vals[4], vals[5]
    disc0 = norm_l(trunc(part_h := CTX.from_dict({e: c for e, c in zip((s1 * s1 + 4 * s0).monoms(),
                                                                         (s1 * s1 + 4 * s0).coeffs()) if e[0] == 0})))
    print("disc at h^0:", s_(disc0))
    print("s1 at h^0:", s_(CTX.from_dict({e: c for e, c in zip(s1.monoms(), s1.coeffs()) if e[0] == 0})))
    A1 = {i: CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == 1}) for i, p in At.items()}
    B1 = {i: CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == 1}) for i, p in B.items()}
    ci = {}
    for i, p in A1.items():
        p0 = part(p, 1, 0)
        ci[i] = p0.coeffs()[0] if p0 else fmpq(0)
    ref = 1
    print("c_i:", {i: str(c) for i, c in ci.items()})
    vis, Nc, Dc = {}, {}, {}
    for i in sorted(A1):
        Y = norm_l(trunc(ci[ref] * A1[i] - ci[i] * A1[ref]))
        for m, cs in bygm(Y, 1).items():
            vis.setdefault(m, set()).update(cs)
        N = norm_l(trunc(A1[i] * A1[i] - B1[i] * B1[i] * disc0 * fmpq(1, 4)))
        for m, cs in bygm(N, 2).items():
            Nc.setdefault(m, set()).update(cs)
        if i != ref:
            Dm = norm_l(trunc(A1[ref] * B1[i] - A1[i] * B1[ref]))
            for m, cs in bygm(Dm, 2).items():
                Dc.setdefault(m, set()).update(cs)
    com = bygm(A1[ref], 1)
    for m in range(MG + 1):
        print(f"g^{m}: At^(1) common part (row {ref}) {com[m]}; visible c_1 At_i - c_i At_1: {sorted(vis[m])}")
        print(f"      N_i^(2) (leading norm): {sorted(Nc[m])};  D_1j^(2) (leading minor): {sorted(Dc[m])}")


def depth_table(polys, n, label):
    """constants of [h^n] by radial depth d = n - posdeg (all rows), with the g-power shown in the monomials"""
    tab = {}
    for p in polys:
        for e in p.monoms():
            if e[0] != n:
                continue
            d = n - posdeg(e)
            cs = "*".join(([f"g^{e[1]}" if e[1] > 1 else "g"] if e[1] else []) +
                          [(f"{REN.get(NAMES[j], NAMES[j])}^{e[j]}" if e[j] > 1 else REN.get(NAMES[j], NAMES[j]))
                           for j in range(PI, len(NAMES) - 1) if e[j]]) or "1"
            tab.setdefault(d, set()).add(cs)
    for d in sorted(tab):
        print(f"{label} depth {d:2d}: {sorted(tab[d])}")
    return tab


if mode == "depth":
    A1 = {i: CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == 1}) for i, p in At.items()}
    ci = {i: (part(p, 1, 0).coeffs()[0] if part(p, 1, 0) else fmpq(0)) for i, p in A1.items()}
    for n in range(1, H + 1):
        An = {i: CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == n}) for i, p in At.items()}
        depth_table(An.values(), n, f"At [h^{n}]")
        Y = [norm_l(trunc(ci[1] * An[i] - ci[i] * An[1])) for i in An]
        depth_table(Y, n, f"visible c_1 At_i - c_i At_1 [h^{n}]")
        depth_table([CTX.from_dict({e: c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == n}) for p in B.values()],
                    n, f"B [h^{n}]")

if mode == "line":
    # image on the radial line (1, C0, D0)/z of At_i [h^n], times C0*D0 (the row unit), by z-power = depth
    C0, D0 = int(sys.argv[4]), int(sys.argv[5])
    for n in range(1, H + 1):
        for i in sorted(At):
            byz = {}
            for e, c in zip(At[i].monoms(), At[i].coeffs()):
                if e[0] != n or e[1] != 0:
                    continue
                d = n - posdeg(e)
                val = c * fmpq(C0) ** (e[3] - e[6]) * fmpq(D0) ** (e[4] - e[7]) * C0 * D0
                key = tuple(e[PI:])
                byz.setdefault(d, {})
                byz[d][key] = byz[d].get(key, 0) + val
            for d in sorted(byz):
                if d <= 7:
                    p = CTX.from_dict({(0,) * PI + k: v for k, v in byz[d].items() if v})
                    print(f"line ({C0},{D0}) [z^{d} h^{n - 1}] At{i} = {s_(p)}")

if mode == "rules":
    # radial depth of the constants (Taylor variables) and dilation weight (h_ab: 2 - b, w_ab: -b)
    DEP = {"g": 3, "k": 5, "hF": 2, "hFF": 5, "hFFF": 8, "hFFFF": 11, "omG": 2, "lFF": 6, "lGG": 4, "mGGG": 6,
           "b": 7, "mFFF": 9, "mFFG": 8}
    DIL = {"g": 0, "k": -1, "hF": 2, "hFF": 2, "hFFF": 2, "hFFFF": 2, "omG": -1, "lFF": 0, "lGG": -2, "mGGG": -3,
           "b": -2, "mFFF": 0, "mFFG": -1}
    bad_d = bad_z = 0
    tot = 0
    for label, dct in (("At", At), ("B", B)):
        for i, p in dct.items():
            for e in p.monoms():
                n = int(e[0])
                d = n - posdeg(e)
                cd = sum(int(e[NAMES.index(v)]) * DEP[v] for v in DEP)
                cz = sum(int(e[NAMES.index(v)]) * DIL[v] for v in DIL)
                tot += 1
                if cd > d:
                    bad_d += 1
                if label == "At" and (d + 2 * cz) % 3:
                    bad_z += 1
    print(f"{tot} monomials (At and B, all rows, h^1..h^{H}, g^0..g^{MG}): "
          f"constant depth > radial depth: {bad_d}; At monomials violating depth + 2 dil = 0 mod 3: {bad_z}")
