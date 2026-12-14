"""M193 (companion 19). The Laurent form of M190's certificate of row `N` (`QS.RowLift.row_N`).

Run from the repository root:

    swarm/sw run M193 lean-pressure/gen/rowlift_alt.py [--emit]

Input: only the committed Lean data of M190 (`lean-pressure/QS/Data/RowLiftBase.lean`, `RowLiftJet*.lean`,
`RowLiftCertN.lean`), parsed from the files; no polynomial is recomputed from the physics. The generator

1. checks the baseline identity `sum_i mult_N_i * jet_i + guardK * guard1_N + guardN * guard2_N = 0` on the
   codes (a parser check);
2. groups the multipliers by jet (Lean: list append), and chooses shifts: the first factor (multiplier) gets
   `(a, b)`, the second (jet) `(S - a, T - b)`, where `S`, `T` are the largest total `ki`, `ni` degrees of a pair;
3. emulates `QS.RowLiftAlt.checkLaurent` exactly on the codes (bounds, `elimCode`, insertion sort, carry check of
   every pair) and checks that the transformed products sum to zero *without* the guard pairs;
4. with `--emit`, writes `QS/Data/RowLiftAltCertN.lean` (shifts and pairs, no new polynomial) and
   `QS/Lib/RowLiftAltRowN.lean` (the kernel check and `QS.RowLiftAlt.row_N`, whose statement is printed from
   the same names as M190's `QS.RowLift.row_N`), and prints the register row.

Nothing here is trusted by Lean: the kernel rechecks the identity with `decide +kernel`.
"""
import hashlib
import math
import re
import sys
import time
from pathlib import Path

DATA = Path("lean-pressure/QS/Data")
LIB = Path("lean-pressure/QS/Lib")
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")
REGEN = "swarm/sw run M193 lean-pressure/gen/rowlift_alt.py --emit"
SELF = "lean-pressure/gen/rowlift_alt.py"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def parse_defs(text):
    """All `def name : CPoly := ...` of a data file, with `List.flatten` chunks joined, in file order."""
    raw = {}
    for name, body in re.findall(r"^def (\w+) : CPoly :=\s*(.*?)\n\n", text, re.S | re.M):
        raw[name] = body.strip()
    out = {}

    def get(name):
        if name not in out:
            body = raw[name]
            if body.startswith("List.flatten ["):
                res = []
                for n in body[len("List.flatten ["):-1].split(","):
                    res += get(n.strip())
            else:
                res = [(int(c) if s == "ofNat" else -int(c) - 1, int(m)) for s, c, m in TERM.findall(body)]
                assert len(res) == body.count("(Int."), name
            out[name] = res
        return out[name]

    for n in raw:
        get(n)
    return out


def digit(m, i):
    return m // 256 ** i % 256


def orall(p):
    r = 0
    for _, m in p:
        r |= m
    return r


def nocarry(a, b):
    while a and b:
        if a % 256 + b % 256 >= 256:
            return False
        a //= 256
        b //= 256
    return True


def mul(q, p):
    assert nocarry(orall(q), orall(p))
    acc = {}
    for c1, m1 in q:
        for c2, m2 in p:
            acc[m1 + m2] = acc.get(m1 + m2, 0) + c1 * c2
    return acc


def addto(acc, d):
    for m, c in d.items():
        acc[m] = acc.get(m, 0) + c


# --- exact emulation of QS.RowLiftAlt (lean-pressure/QS/Lib/RowLiftAltLaurent.lean) ---

def elim_code(ui, uj, S, m):
    b = m // uj % 256
    c = b - max(b - S, 0)  # min (b, S), as Nat.sub b (Nat.sub b S)
    return (m - c * uj) + (S - c) * ui


def elim_p(ui, uj, S, p):
    return [(c, elim_code(ui, uj, S, m)) for c, m in p]


def insert_sort(p):
    """`insertSortP`: insertion from the right with merging; returns the result and the number of steps."""
    res, steps = [], 0
    for c, m in reversed(p):
        i = 0
        while i < len(res) and res[i][1] < m:
            i += 1
        steps += i + 1
        if i < len(res) and res[i][1] == m:
            s = res[i][0] + c
            if s == 0:
                del res[i]
            else:
                res[i] = (s, m)
        else:
            res.insert(i, (c, m))
    return res, steps


def sum_all_cost(prods):
    """Steps of `sumAll` (balanced rounds of `pairUp`, merge cost |xs| + |ys|) on the products in this order."""
    ps, cost = list(prods), 0
    while len(ps) > 1:
        nxt = []
        for i in range(0, len(ps) - 1, 2):
            a, b = ps[i], ps[i + 1]
            cost += len(a) + len(b)
            s = dict(b)
            for m, c in a.items():
                s[m] = s.get(m, 0) + c
                if s[m] == 0:
                    del s[m]
            nxt.append(s)
        if len(ps) % 2:
            nxt.append(ps[-1])
        ps = nxt
    assert not ps or not ps[0]
    return cost


def best_order(prods):
    """Deterministic local search over swaps for the order of the pairs with the cheapest final `sumAll`."""
    order = list(range(len(prods)))
    cost = sum_all_cost([prods[i] for i in order])
    first = cost
    while True:
        best = None
        for i in range(len(order)):
            for j in range(i + 1, len(order)):
                o = order[:]
                o[i], o[j] = o[j], o[i]
                c = sum_all_cost([prods[k] for k in o])
                if c < cost and (best is None or c < best[0]):
                    best = (c, o)
        if best is None:
            return order, first, cost
        cost, order = best


def main():
    emit = "--emit" in sys.argv
    t0 = time.time()
    base = (DATA / "RowLiftBase.lean").read_text()
    idx = {v: int(re.search(rf"^def i_{v} : ℕ := (\d+)$", base, re.M)[1]) for v in ("k", "ki", "nu", "ni")}
    ik, iki, inu, ini = idx["k"], idx["ki"], idx["nu"], idx["ni"]
    polys = {}
    files = sorted(DATA.glob("RowLiftJet*.lean")) + [DATA / "RowLiftCertN.lean"]
    for f in files:
        polys.update(parse_defs(f.read_text()))
    certn = (DATA / "RowLiftCertN.lean").read_text()
    body = re.search(r"def cert_N : List \(CPoly × CPoly\) :=\s*\[(.*?)\]\n", certn, re.S)[1]
    pairs = re.findall(r"\((\w+), (\w+)\)", body)
    assert pairs[-2:] == [("guardK", "guard1_N"), ("guardN", "guard2_N")], pairs[-2:]
    pairs = pairs[:-2]
    assert [a for a, _ in pairs] == [f"mult_N_{i}" for i in range(len(pairs))]
    polys["guardK"] = [(-1, 0), (1, 256 ** ik + 256 ** iki)]
    polys["guardN"] = [(-1, 0), (1, 256 ** inu + 256 ** ini)]
    t1 = time.time()
    print(f"parsed {len(polys)} polynomials, {len(pairs)} pairs of cert_N, {t1 - t0:.1f} s")

    # 1. the baseline identity, as a parser check
    acc = {}
    for a, b in pairs + [("guardK", "guard1_N"), ("guardN", "guard2_N")]:
        addto(acc, mul(polys[a], polys[b]))
    assert all(c == 0 for c in acc.values()), "baseline identity fails: parser error"
    nbase = sum(len(polys[a]) * len(polys[b]) for a, b in pairs + [("guardK", "guard1_N"), ("guardN", "guard2_N")])
    print(f"baseline: {len(pairs) + 2} pairs, {nbase} product terms, identity holds")

    # 2. groups and shifts
    groups = {}
    for a, b in pairs:
        groups.setdefault(b, []).append(a)
    deg = {}
    for j, ms in groups.items():
        M = [t for a in ms for t in polys[a]]
        J = polys[j]
        deg[j] = (max(digit(m, iki) for _, m in M), max(digit(m, ini) for _, m in M),
                  max(digit(m, iki) for _, m in J), max(digit(m, ini) for _, m in J))
    S = max(d[0] + d[2] for d in deg.values())
    T = max(d[1] + d[3] for d in deg.values())
    shifts = {j: (S - d[2], T - d[3]) for j, d in deg.items()}
    for j, (a, b) in shifts.items():
        assert a >= deg[j][0] and b >= deg[j][1]
    print(f"shifts S = {S}, T = {T}")

    # 3. emulation of checkLaurent
    uk, uki, unu, uni = (256 ** i for i in (ik, iki, inu, ini))

    def lau(a, b, p):
        return elim_p(unu, uni, b, elim_p(uk, uki, a, p))

    def lau_bound(p):
        """`lauBound ik inu S T (orAll p)`."""
        o = orall(p)
        return digit(o, ik) + S < 256 and digit(o, inu) + T < 256

    acc, nprod, nsort, rows, prods = {}, 0, 0, [], []
    for j, ms in groups.items():
        a, b = shifts[j]
        M = [t for m in ms for t in polys[m]]
        J = polys[j]
        assert a <= S and b <= T and lau_bound(M) and lau_bound(J)
        q = lau(a, b, M)
        p, steps = insert_sort(lau(S - a, T - b, J))
        assert all(p[i][1] < p[i + 1][1] for i in range(len(p) - 1))
        prod = {m: c for m, c in mul(q, p).items() if c}
        prods.append(prod)
        addto(acc, prod)
        nprod += len(q) * len(p)
        nsort += steps
        rows.append((j, ms, a, b, len(M), len(J), len(p), steps))
        print(f"  {j}: {len(ms)} multipliers, {len(M)} terms, shifts ({a}, {b}) / ({S - a}, {T - b}); "
              f"jet {len(J)} -> {len(p)} terms, insertion steps {steps}")
    assert all(c == 0 for c in acc.values()), "the Laurent identity fails"
    print(f"Laurent: {len(groups)} pairs, {nprod} product terms, {nsort} insertion steps, identity holds "
          f"without guards ({sum(1 for c in acc.values() if c == 0)} output monomials cancel)")
    order, c0, c1 = best_order(prods)
    print(f"final sumAll merge steps: natural order {c0}, best order {c1}: "
          + " ".join(rows[i][0] for i in order))
    if "--natural" not in sys.argv:
        rows = [rows[i] for i in order]
    t2 = time.time()
    print(f"emulation {t2 - t1:.1f} s")
    if not emit:
        return

    # 4. Lean files
    srcs = ["lean-pressure/QS/Data/RowLiftBase.lean"] + [str(f) for f in files] + [SELF]
    shas = "\n".join(f"{s} {sha(s)}" for s in srcs)
    alt = {f"mult_N_{i}": f"multA_N_{i}" for i in range(len(pairs))}
    spec = ",\n   ".join(f"(({a}, {b}), {' ++ '.join(alt[m] for m in ms)}, {j})" for j, ms, a, b, *_ in rows)

    def lit(c):
        return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"

    mults = "".join(
        f"/-- A copy of `QS.RowLift.{a}` (equal by `rfl`, `QS.RowLiftAlt.row_N`). -/\n"
        f"def {alt[a]} : CPoly :=\n  ["
        + ",\n    ".join(f"({lit(c)}, nat_lit {m})" for c, m in polys[a]) + "]\n\n"
        for a, _ in pairs)
    multfile = (
        "module\n\npublic import QS.Data.RowLiftBase\n\n"
        "/-! M193. Copies of the 29 multipliers `mult_N_i` of M190's certificate of row `N`\n"
        "(`QS/Data/RowLiftCertN.lean`), without its guard multipliers `guard1_N`, `guard2_N` (13,619 of the file's\n"
        "13,699 terms, not needed by the Laurent check). `QS.RowLiftAlt.row_N` checks by `rfl` that the copies are\n"
        "the same lists.\n"
        f"Generated by `{SELF}`; do not edit. Regenerate from the repository root: `{REGEN}`. Source SHA-256:\n"
        f"{shas} -/\n\n@[expose] public section\n\nnamespace QS.RowLiftAlt\n\nnoncomputable section\n\n"
        "open QS.Cert\n\n" + mults + "end\n\nend QS.RowLiftAlt\n")
    jetmods = sorted({re.fullmatch(r"jet_(\w+)_\d+", j)[1] for j in groups})
    data = (
        "module\n\npublic import QS.Data.RowLiftAltMultN\n"
        + "".join(f"public import QS.Data.RowLiftJet{l}\n" for l in jetmods) + "\n"
        "/-! M193. The Laurent form of M190's certificate of row `N` (`QS.RowLift.cert_N` without its guard pairs).\n"
        "No new polynomial: the multipliers with the same jet are joined (list append), and every pair gets shifts\n"
        "`(a, b)` for the multiplier and `(lauS_N - a, lauT_N - b)` for the jet (`QS.RowLiftAlt.checkLaurent`).\n"
        f"Generated by `{SELF}`; do not edit. Regenerate from the repository root: `{REGEN}`. Source SHA-256:\n"
        f"{shas} -/\n\n@[expose] public section\n\nnamespace QS.RowLiftAlt\n\nnoncomputable section\n\n"
        "open QS.Cert QS.RowLift\n\n"
        f"/-- The common power of `k` that clears `ki = k⁻¹` (the largest total `ki` degree of a pair). -/\n"
        f"def lauS_N : ℕ := {S}\n\n"
        f"/-- The common power of `nu` that clears `ni = nu⁻¹` (the largest total `ni` degree of a pair). -/\n"
        f"def lauT_N : ℕ := {T}\n\n"
        "/-- The pairs of row `N`: (shifts of the multiplier, joined multipliers, jet). -/\n"
        f"def spec_N : List ((ℕ × ℕ) × CPoly × CPoly) :=\n  [{spec}]\n\n"
        "end\n\nend QS.RowLiftAlt\n")

    def iterated(jet):
        l, jj = re.fullmatch(r"jet_(\w+)_(\d+)", jet).groups()
        e = f"eval x jet_{l}_0"
        for _ in range(int(jj)):
            e = f"δ ({e})"
        return e

    lhs = " +\n      ".join(f"eval x {a} * {iterated(b)}" for a, b in pairs)
    lhs_alt = " +\n      ".join(f"eval x {alt[a]} * {iterated(b)}" for a, b in pairs)
    steps_used = sorted({b for _, b in pairs if not b.endswith("_0")})
    labels = sorted({re.fullmatch(r"jet_(\w+)_\d+", b)[1] for b in steps_used})
    hyps = "(hrate : ∀ c ∈ rates, eval x c.2 = δ (x c.1)) (hconst : ∀ j ∈ consts, δ (x j) = 0)"
    doc = ("in every\ncommutative ring with a derivation `δ` that acts on the variables by the rates of "
           "`swarm/X162/cartesian.py`\nand kills the constants, under the guards `k ki = 1`, `nu ni = 1`, the base "
           "row `C43` and the derivatives\nof the lifted rows, times their multipliers, sum to the reduced row `N` "
           "(last term).")
    row = (
        "module\n\npublic import QS.Data.RowLiftAltCertN\npublic import QS.Lib.RowLiftAltLaurent\n"
        + "".join(f"public import QS.Lib.RowLiftSteps{l}\n" for l in labels)
        + "public import QS.Lib.RowLiftSound\npublic import QS.Lib.RowLiftRates\nimport Mathlib.Tactic.LinearCombination\n\n"
        "/-! M193. Row `N` of X151 by the Laurent check (`QS.RowLiftAlt.checkLaurent`), with no guard multipliers in\n"
        "the kernel check and none in the closure: `row_N_core` is M190's `QS.RowLift.row_N` with the multipliers\n"
        "`mult_N_i` replaced by their copies `multA_N_i` (`QS/Data/RowLiftAltMultN.lean`); `QS/Lib/RowLiftAltRowNEq.lean`\n"
        "derives M190's statement itself.\n"
        f"Generated by `{SELF}`; do not edit. -/\n\npublic section\n\nnamespace QS.RowLiftAlt\n\n"
        "open QS.Cert QS.RowLift\n\n"
        "/-- The kernel check of the Laurent form of row `N`. -/\n"
        "theorem sumL_N : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N spec_N = true := by\n  decide +kernel\n\n"
        f"/-- **Row `N`** (scale 360), proved by the Laurent check, with the copies `multA_N_i`: {doc} -/\n"
        f"theorem row_N_core {{A : Type*}} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A)\n    {hyps}\n"
        "    (hk : x i_k * x i_ki = 1) (hn : x i_nu * x i_ni = 1) :\n"
        f"    {lhs_alt} = 0 := by\n"
        "  have h := checkLaurent_sound x (by decide) (by decide) (by decide) (by decide) hk hn spec_N sumL_N\n"
        "  simp only [spec_N, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, eval_append] at h\n"
        "  simp only [" + ", ".join(f"eval_{b} x δ hrate hconst" for b in steps_used) + "] at h\n"
        "  linear_combination h\n\n"
        "end QS.RowLiftAlt\n")
    roweq = (
        "module\n\npublic import QS.Lib.RowLiftAltRowN\npublic import QS.Data.RowLiftCertN\n\n"
        "/-! M193. M190's statements `QS.RowLift.row_N` and `row_N_model`, proved by the Laurent check\n"
        "(`QS.RowLiftAlt.row_N_core`); the copies `multA_N_i` are M190's `mult_N_i` by `rfl`. This module imports\n"
        "M190's data `QS/Data/RowLiftCertN.lean` (with the guard multipliers) only to state the same theorem.\n"
        f"Generated by `{SELF}`; do not edit. -/\n\npublic section\n\nnamespace QS.RowLiftAlt\n\n"
        "open QS.Cert QS.RowLift\n\n"
        + "".join(f"theorem {alt[a]}_eq : {alt[a]} = {a} := rfl\n\n" for a, _ in pairs)
        + f"/-- **Row `N`** (scale 360), the statement of `QS.RowLift.row_N`, proved by the Laurent check: {doc} -/\n"
        f"theorem row_N {{A : Type*}} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A)\n    {hyps}\n"
        "    (hk : x i_k * x i_ki = 1) (hn : x i_nu * x i_ni = 1) :\n"
        f"    {lhs} = 0 := by\n"
        "  have h := row_N_core x δ hrate hconst hk hn\n"
        "  rwa [" + ", ".join(f"{alt[a]}_eq" for a, _ in pairs) + "] at h\n\n"
        "/-- **Row `N`** in a model of the disk derivation (`QS.RowLift.Model`), as `QS.RowLift.row_N_model`. -/\n"
        "theorem row_N_model {A : Type*} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A) (h : Model x δ) :\n"
        f"    {lhs} = 0 :=\n"
        "  row_N x δ h.rates_ok h.consts_ok h.guard_k h.guard_nu\n\n"
        "end QS.RowLiftAlt\n")
    for name, text, folder in [("RowLiftAltMultN", multfile, DATA), ("RowLiftAltCertN", data, DATA),
                               ("RowLiftAltRowN", row, LIB), ("RowLiftAltRowNEq", roweq, LIB)]:
        p = folder / f"{name}.lean"
        p.write_text(text)
        b = text.encode()
        assert len(b) < 2_000_000
        print(f"wrote {p} {len(b)} bytes sha256 {hashlib.sha256(b).hexdigest()}")
    print("ROW | `QS/Data/RowLiftAltMultN.lean` | `QS.RowLiftAlt`: `multA_N_0` … `multA_N_28` | `" + REGEN
          + "` (copies of M190's `mult_N_i` in `QS/Data/RowLiftCertN.lean`) | none (generated; equal to M190's "
          "lists by `rfl` in `QS/Lib/RowLiftAltRowNEq.lean`) | draft M193 | "
          + hashlib.sha256(multfile.encode()).hexdigest() + " |")
    print("ROW | `QS/Data/RowLiftAltCertN.lean` | `QS.RowLiftAlt`: `lauS_N`, `lauT_N`, `spec_N` | `" + REGEN
          + "` (from M190's `QS/Data/RowLiftCertN.lean`, `RowLiftJet*.lean`) | none (generated; checked by "
          "`decide +kernel` in `QS/Lib/RowLiftAltRowN.lean`) | draft M193 | "
          + hashlib.sha256(data.encode()).hexdigest() + " |")
    print(f"emit {time.time() - t2:.1f} s, total {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
