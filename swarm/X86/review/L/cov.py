"""Fork L: own static covectors, symbolic in the rates and positions, compared with the lane's covectors.txt.

For each row R the static linear part (A = T = 0, degree one in n, z) is written as a_R W30 + b_R W31 at
unrestricted rates U, V and symbolic positions c, d. Rows from own_fin.Own (physical E for the D rows).
Output: (a_R, b_R) in r = 16U - 1, h = 16V - 1, and whether they equal the lane's formulas (data from covectors.txt).
"""
import sys
import sympy as sp
from common import Own, P1, P2, HERE

LANE = HERE.parents[1] / "covectors.txt"


def static_linear(ch, f):
    r = ch.r
    names = r.names
    iA, iT, iN, iZ = (names.index(k) for k in ("A", "T", "n", "z"))
    out = {"n": 0, "z": 0}
    syms = [sp.Symbol(n) for n in names]
    for e, c in f.terms():
        if e[iA] or e[iT]:
            continue
        if e[iN] + e[iZ] != 1:
            continue
        key = "n" if e[iN] else "z"
        m = sp.Rational(int(c.p), int(c.q))
        for s_, k in zip(syms, e):
            if k and s_.name not in ("n", "z"):
                m *= s_ ** k
        out[key] += m
    c, d, w = sp.symbols("c d w")
    rep = {sp.Symbol("ic"): 1 / c, sp.Symbol("id"): 1 / d, sp.Symbol("iw"): 1 / w}
    return {k: sp.expand(v.xreplace(rep)) for k, v in out.items()}


def main():
    prof = P2 if (len(sys.argv) > 1 and sys.argv[1] == "P2") else P1
    ch = Own(2, prof)
    keys = ["W30", "W31", "H30", "H41", "H42", "DW30", "DW31", "DH30", "DH41", "DH42"]
    lin = {k: static_linear(ch, ch.row(k)) for k in keys}
    U, V, r, h = sp.symbols("U V r h")
    sub = {U: (1 + r) / 16, V: (1 + h) / 16}
    W, B = lin["W30"], lin["W31"]
    det = sp.factor((W["n"] * B["z"] - W["z"] * B["n"]).subs(sub))
    print("det(W30, W31; n, z) =", det, flush=True)
    for k in keys:
        assert not ({sp.Symbol("w")} & (lin[k]["n"].free_symbols | lin[k]["z"].free_symbols)), k
    lane = {}
    for line in LANE.read_text().splitlines():
        if line.startswith("complete") or not line.strip():
            continue
        k, rest = line.split(" ", 1)
        depth, cut = 0, None
        for i, ch_ in enumerate(rest):
            depth += (ch_ == "(") - (ch_ == ")")
            if ch_ == " " and depth == 0 and rest[i - 1] not in "+-*/" and rest[i + 1] not in "+*/" and rest[i + 1:i + 3] != "- ":
                cut = i
        a, b = rest[:cut], rest[cut + 1:]
        lane[k] = (sp.sympify(a), sp.sympify(b))
    allok = True
    for k in keys:
        u, v = lin[k]["n"], lin[k]["z"]
        a = sp.factor(((u * B["z"] - v * B["n"]) / (W["n"] * B["z"] - W["z"] * B["n"])).subs(sub))
        b = sp.factor(((v * W["n"] - u * W["z"]) / (W["n"] * B["z"] - W["z"] * B["n"])).subs(sub))
        ok = None
        if k in lane:
            ok = sp.simplify(a - lane[k][0]) == 0 and sp.simplify(b - lane[k][1]) == 0
            allok = allok and ok
        print(k, "a =", a, "| b =", b, "| equals lane:", ok, flush=True)
    print("all own covectors equal the lane's:", allok)
    print("complete")


if __name__ == "__main__":
    main()
