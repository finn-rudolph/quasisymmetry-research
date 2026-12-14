"""M190 pilot G (companion 19). Kernel certificates for X151's guarded eliminations of the reduced disk rows.

A producer only: Lean checks every identity by `decide +kernel` and proves its meaning (QS/Lib/RowLiftSound.lean).
Pure data (RowLiftBase, RowLiftJet*, RowLiftCert*) goes to QS/Data/ (register rows in lean-pressure/STATEMENTS.md);
the generated proof wrappers (RowLiftRates, RowLiftSteps*, RowLiftRow*) go to QS/Lib/.
Run from the repository root:

    swarm/sw run M190 lean-pressure/gen/rowlift_cert.py ORDER [ROWS] [--emit]

ORDER is `natural` (the variable order of swarm/X162/cartesian.py) or `varied` (variables with the most distinct
exponents in the low digits, for the low-64-bit test of M173). ROWS is a comma list from C,M,N (default C,M,N).

Input: swarm/X162/cartesian.py `raw()` (rows Q2, C32, Q3, C43 of the plateau disk, top 4) and `reduced(width=4)`
(X151's recipes swarm/X151/row_lifts.txt and drop43.txt). For each reduced row R with base row B and lifts
(m_i, l_i, j_i) the generator checks the integer identity

    sB * B + sum_i m_i * J(l_i, j_i) - sR * R = g1 * (k*ki - 1) + g2 * (nu*ni - 1)

where J(l, 0) = d_l * row l (cleared of denominators) and J(l, j) = D J(l, j-1) for the derivation D of
cartesian.py *without* reduction modulo the guards (the guards are D-constants). g1, g2 come from exact division.
No step trusts Python: Lean rechecks each jet with `checkDeriv` and each identity with `checkSum` (guarded route)
or `QS.RowLiftAlt.checkLaurent` (Laurent route).

M200 layout (after M193). Per reduced row R the generator writes
- `QS/Data/RowLiftMultR.lean`: the multipliers `mult_R_i` only (the coefficients in the statement of `row_R`);
- the certificate, by the route of R (`ROUTE`, or `--route=C:guarded,M:laurent,...`):
  - `laurent`: `QS/Data/RowLiftLauR.lean` (shifts `lauS_R`, `lauT_R` and the pairs `spec_R`: multipliers grouped
    by jet, no guard multipliers; `gen/rowlift_laurent.py`) and `QS/Lib/RowLiftRowR.lean` with the kernel check
    `sumL_R` and `row_R`, `row_R_model`, proved by M193's `QS.RowLiftAlt.checkLaurent_sound`;
  - `guarded`: M190's form, `QS/Data/RowLiftCertR.lean` (`guard1_R`, `guard2_R`, `cert_R`) and
    `QS/Lib/RowLiftRowR.lean` with `sum_R`, `row_R`, `row_R_model`.
The statements of `row_R` and `row_R_model` do not depend on the route. M190's original layout (multipliers and
guard multipliers in one file, every row guarded) is reproducible at revision ac420cd (`swarm/M200/result.md`).
"""
import hashlib
import math
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "lean-pressure/gen")
import cartesian as X  # noqa: E402
import rowlift_laurent as L  # noqa: E402
from flint import fmpq_mpoly, fmpz  # noqa: E402

OUT = Path("lean-pressure/QS/Lib")
DATA = Path("lean-pressure/QS/Data")
REGEN = "swarm/sw run M190 lean-pressure/gen/rowlift_cert.py natural C,M,N --emit"
SOURCES = ["swarm/X162/cartesian.py", "swarm/X151/row_lifts.txt", "swarm/X151/drop43.txt"]
CHUNK = 256
# the certificate of each row (M200's measurements, swarm/M200/result.md)
ROUTE = {"C": "laurent", "M": "laurent", "N": "laurent"}
LAURENT_SRC = "lean-pressure/gen/rowlift_laurent.py"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def den(f):
    d = fmpz(1)
    for c in f.coeffs():
        d = d * c.q // math.gcd(int(d), int(c.q))
    return int(d)


def dfree(f):
    """The derivation of cartesian.py without reduction."""
    assert not (f.derivative("T12") or f.derivative("P12"))
    deg = dict(zip(X.names, f.degrees()))
    return sum((f.derivative(s) * r for s, r in X.rates.items() if deg[s] > 0), X.zero)


def recipes():
    """(base, [(sign, multiplier, label, order)]) for C, M, N, parsed as cartesian.reduced parses them."""
    base = Path("swarm/X151")
    rec = {"C": ("C32", []), "M": ("Q3", []), "N": ("C43", [])}
    for line in (base / "row_lifts.txt").read_text().splitlines():
        first, rest = line.split(" ", 1) if " " in line else (line, "")
        if re.fullmatch("[CM][QC][0-2]", first):
            label = {"C": "C32", "Q": "Q2"}[first[1]]
            rec[first[0]][1].append((1, fmpq_mpoly(rest, X.ring), label, int(first[2])))
    for line in (base / "drop43.txt").read_text().splitlines():
        h = re.fullmatch(r"([QCM])(1*) (.*)", line)
        if h:
            label, j, mult = h[1], len(h[2]), h[3]
        elif line.startswith("jet "):
            _, j, mult = line.split(" ", 2)
            label, j = "Q", int(j)
        else:
            continue
        rec["N"][1].append((-1, fmpq_mpoly(mult, X.ring), label, int(j)))
    return rec


def main():
    order = sys.argv[1]
    assert order in ("natural", "varied")
    rows_wanted = (sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "C,M,N").split(",")
    emit = "--emit" in sys.argv
    route = dict(ROUTE)
    for a in sys.argv:
        if a.startswith("--route="):
            for kv in a.split("=", 1)[1].split(","):
                r, v = kv.split(":")
                assert r in route and v in ("laurent", "guarded"), kv
                route[r] = v
    t0 = time.time()
    src = X.raw()
    t1 = time.time()
    red = X.reduced(src, width=4)
    t2 = time.time()
    print(f"cartesian raw {t1 - t0:.1f} s, reduced {t2 - t1:.1f} s")
    rows = dict(src)
    rows.update({"Q": src["Q2"], "C": red["C"], "M": red["M"], "N": red["N"]})
    alias = {"Q": "Q2"}  # the reduced row Q is the raw row Q2
    rec = {r: v for r, v in recipes().items() if r in rows_wanted}

    # jets: label -> max order needed
    need = {}
    for r, (b, terms) in rec.items():
        need.setdefault(b, 0)
        need.setdefault(r, 0)
        for _, _, l, j in terms:
            l = alias.get(l, l)
            need[l] = max(need.get(l, 0), j)
    scale = {l: den(rows[l]) for l in need}
    G1 = X.g["k"] * X.g["ki"] - 1
    G2 = X.g["nu"] * X.g["ni"] - 1
    reduce = "--reduced" in sys.argv  # sizing only: the Lean side of reduced jets is not written
    assert not (reduce and emit), "--reduced is a sizing experiment; it cannot be emitted"
    jets, steps = {}, {}
    for l, top in need.items():
        jets[(l, 0)] = rows[l] * scale[l]
        for j in range(1, top + 1):
            if not reduce:
                jets[(l, j)] = dfree(jets[(l, j - 1)])
                continue
            # reduced jets: one unreduced step U, then U = R + h1 G1 + h2 G2 with R = red(U)
            U = dfree(jets[(l, j - 1)])
            h1, r1 = divmod(U, G1)
            h2, r2 = divmod(r1, G2)
            assert r2 == X.red(U) and U == r2 + h1 * G1 + h2 * G2
            jets[(l, j)] = r2
            steps[(l, j)] = (U, -h1, -h2)
    t3 = time.time()
    print(f"jets {t3 - t2:.1f} s:", {f"{l}_{j}": len(f) for (l, j), f in sorted(jets.items())})
    if reduce:
        print("steps (U, h1, h2):", {f"{l}_{j}": (len(u), len(a), len(b)) for (l, j), (u, a, b) in sorted(steps.items())})
    certs = {}
    for r, (b, terms) in rec.items():
        ms = [(sg * m / scale[alias.get(l, l)], alias.get(l, l), j) for sg, m, l, j in terms]
        S = 1
        for d in [scale[b], scale[r]] + [den(m) for m, _, _ in ms]:
            S = S * d // math.gcd(S, d)
        pairs = [(X.ring.constant(S // scale[b]), (b, 0))]
        pairs += [(m * S, (l, j)) for m, l, j in ms]
        pairs.append((X.ring.constant(-(S // scale[r])), (r, 0)))
        F = sum((m * jets[key] for m, key in pairs), X.zero)
        g1, r1 = divmod(F, G1)
        g2, r2 = divmod(r1, G2)
        assert r2 == 0, (r, len(r2))
        assert F == g1 * G1 + g2 * G2
        assert all(c.q == 1 for m, _ in pairs for c in m.coeffs())
        assert all(c.q == 1 for g in (g1, g2) for c in g.coeffs())
        certs[r] = dict(S=S, pairs=pairs, g1=-g1, g2=-g2)
        polys = [m for m, _ in pairs] + [jets[k] for _, k in pairs] + [g1, g2]
        big = max(abs(int(c)).bit_length() for f in polys for c in f.coeffs())
        print(f"{r}: S={S} pairs={len(pairs)} mult terms={sum(len(m) for m, _ in pairs)} "
              f"jet terms={sum(len(jets[k]) for _, k in pairs)} g1={len(g1)} g2={len(g2)} "
              f"product terms={sum(len(m) * len(jets[k]) for m, k in pairs) + 2 * (len(g1) + len(g2))} "
              f"largest coefficient {big} bits")
    t4 = time.time()
    print(f"certificates {t4 - t3:.1f} s")

    # differentiated polynomials, rates and constants
    diffd = [(l, j) for (l, j) in jets if j < need[l]]
    vars_diff = set()
    for key in diffd:
        vars_diff |= {s for s, e in zip(X.names, jets[key].degrees()) if e > 0}
    rate_vars = sorted(vars_diff & set(X.rates), key=X.names.index)
    const_vars = sorted(vars_diff - set(X.rates), key=X.names.index)
    allpolys = list(jets.values()) + [X.rates[s] for s in rate_vars]
    for c in certs.values():
        allpolys += [m for m, _ in c["pairs"]] + [c["g1"], c["g2"]]
    allpolys += [G1, G2]
    used = set()
    for f in allpolys:
        used |= {s for s, e in zip(X.names, f.degrees()) if e > 0}
    assert "u" not in used and "v" not in used
    natural = [s for s in X.names if s in used]
    # distinct exponents per variable over all monomials
    spread = {s: set() for s in natural}
    for f in allpolys:
        for mon in f.monoms():
            for s, e in zip(X.names, mon):
                if s in spread:
                    spread[s].add(e)
    if order == "natural":
        var = natural
    else:
        var = sorted(natural, key=lambda s: (-len(spread[s]), natural.index(s)))
    idx = {s: i for i, s in enumerate(var)}
    assert max(max(f.degrees()) for f in allpolys) < 256
    print("variables", len(var), " ".join(var))

    def code(mon):
        return sum(e << (8 * idx[s]) for s, e in zip(X.names, mon) if e)

    def terms(f):
        t = sorted(((int(c), code(m)) for c, m in zip(f.coeffs(), f.monoms())), key=lambda p: p[1])
        assert all(c != 0 for c, _ in t) and len({m for _, m in t}) == len(t)
        return t

    # low 64 bits (M173)
    allcodes = set()
    for f in allpolys:
        allcodes |= {m for _, m in terms(f)}
    low = {m & ((1 << 64) - 1) for m in allcodes}
    print(f"low64: {len(allcodes)} distinct codes, {len(low)} distinct low 64 bits, "
          f"largest code {max(allcodes).bit_length()} bits")
    t5 = time.time()
    print(f"encoding {t5 - t4:.1f} s")

    # the Laurent form of every certificate (M193's substitution ki = 1/k, ni = 1/nu, emulated exactly)
    for r, c in certs.items():
        polys = {f"jet_{l}_{j}": terms(jets[(l, j)]) for _, (l, j) in c["pairs"]}
        names = []
        for i, (m, (l, j)) in enumerate(c["pairs"]):
            polys[f"mult_{r}_{i}"] = terms(m)
            names.append((f"mult_{r}_{i}", f"jet_{l}_{j}"))
        print(f"{r}: Laurent form (route {route[r]})")
        c["laurent"] = L.laurent(names, polys, idx)
    t6 = time.time()
    print(f"Laurent forms {t6 - t5:.1f} s")
    if not emit:
        return
    write_lean(order, var, idx, rate_vars, const_vars, jets, need, certs, rec, terms, code, scale, route)
    print(f"emit {time.time() - t6:.1f} s")
    blocks = [a for a in sys.argv if a.startswith("--blocks=")]
    if blocks:
        assert order == "natural" and route["N"] == "guarded", "the block experiment needs M190's guarded row N"
        for b in map(int, blocks[0].split("=")[1].split(",")):
            write_blocks(b, certs["N"], jets, terms, G1, G2)


def write_blocks(b, cert, jets, terms, G1, G2):
    """Experiment (not committed): row N split into blocks of b terms of each second factor. Block theorem:
    `m * take b (drop o X) = part`; final theorem: the parts sum to zero."""
    pairs = [(f"mult_N_{i}", m, f"jet_{l}_{j}", jets[(l, j)]) for i, (m, (l, j)) in enumerate(cert["pairs"])]
    pairs += [("guardK", G1, "guard1_N", cert["g1"]), ("guardN", G2, "guard2_N", cert["g2"])]
    blocks = []
    for mname, m, xname, x in pairs:
        t = terms(x)
        for o in range(0, len(t), b):
            sub = t[o:o + b]
            blocks.append((mname, xname, o, sub, m))
    # partial products, computed on the codes (independent of flint's polynomial product)
    tm = {}
    parts = []
    for mname, xname, o, sub, m in blocks:
        if mname not in tm:
            tm[mname] = terms(m)
        acc = {}
        for c1, m1 in tm[mname]:
            for c2, m2 in sub:
                acc[m1 + m2] = acc.get(m1 + m2, 0) + c1 * c2
        parts.append(sorted((c, k) for k, c in acc.items() if c))
        parts[-1].sort(key=lambda p: p[1])
    total = {}
    for p in parts:
        for c, k in p:
            total[k] = total.get(k, 0) + c
    assert all(c == 0 for c in total.values())
    print(f"blocks {b}: {len(blocks)} blocks, {sum(len(p) for p in parts)} partial terms")
    # data files of at most about 1.5 MB
    files, cur, size, k = {}, [], 0, 0
    for i, p in enumerate(parts):
        d = poly_defs(f"part_{i}", [(c, m) for c, m in p])
        if size + len(d) > 1_500_000 and cur:
            files[k] = cur
            cur, size, k = [], 0, k + 1
        cur.append((i, d))
        size += len(d)
    files[k] = cur
    pre = f"RowLiftB{b}"
    for k, defs in files.items():
        s = header(["QS.Lib.CertCheck"], f"Block experiment {b}: partial products of row N, part {k}.", "")
        s += "\n".join(d for _, d in defs) + "\nend\n\nend QS.RowLift\n"
        (OUT / f"{pre}Data{k}.lean").write_text(s)
        chk = (f"module\n\npublic import QS.Lib.{pre}Data{k}\npublic import QS.Data.RowLiftCertN\n\n"
               f"public section\n\nnamespace QS.RowLift\n\nopen QS.Cert\n\n")
        for i, _ in defs:
            mname, xname, o, sub, _m = blocks[i]
            chk += (f"theorem blk{b}_{i} : checkSum [({mname}, List.take {b} (List.drop {o} {xname})), "
                    f"([(-1, 0)], part_{i})] = true := by\n  decide +kernel\n\n")
        chk += "end QS.RowLift\n"
        (OUT / f"{pre}Chk{k}.lean").write_text(chk)
    fin = "module\n\n" + "".join(f"public import QS.Lib.{pre}Data{k}\n" for k in files)
    fin += "\npublic section\n\nnamespace QS.RowLift\n\nopen QS.Cert\n\n"
    fin += (f"theorem fin{b} : checkSum [" + ",\n    ".join(f"([(1, 0)], part_{i})" for i in range(len(parts)))
            + "] = true := by\n  decide +kernel\n\nend QS.RowLift\n")
    (OUT / f"{pre}Fin.lean").write_text(fin)
    print(f"blocks {b}: {len(files)} data files")


def lit_int(c):
    return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"


def poly_defs(name, t):
    """Definitions of a CPoly, chunked by CHUNK terms."""
    def body(ts):
        if not ts:
            return "[]"
        return "[" + ",\n    ".join(f"({lit_int(c)}, nat_lit {m})" for c, m in ts) + "]"
    if len(t) <= CHUNK:
        return f"def {name} : CPoly :=\n  {body(t)}\n"
    out, names = [], []
    for i in range(0, len(t), CHUNK):
        names.append(f"{name}_c{i // CHUNK}")
        out.append(f"def {names[-1]} : CPoly :=\n  {body(t[i:i + CHUNK])}\n")
    out.append(f"def {name} : CPoly := List.flatten [{', '.join(names)}]\n")
    return "\n".join(out)


def header(imports, doc, sfx, extra=()):
    shas = "\n".join(f"{s} {sha(s)}" for s in SOURCES + ["lean-pressure/gen/rowlift_cert.py"] + list(extra))
    imp = "\n".join(f"public import {m}" for m in imports)
    return (f"module\n\n{imp}\n\n/-! {doc}\nGenerated by `lean-pressure/gen/rowlift_cert.py`; do not edit. "
            f"Regenerate from the repository root: `{REGEN}`. Source SHA-256:\n{shas} -/\n\n@[expose] public section\n\nnamespace QS.RowLift{sfx}\n\n"
            "noncomputable section\n\nopen QS.Cert\n\n")


def write_lean(order, var, idx, rate_vars, const_vars, jets, need, certs, rec, terms, code, scale, route):
    sfx = "" if order == "natural" else "V"
    files = {}
    # base: variables, rates, constants, guards
    s = header(["QS.Lib.CertPoly"], f"Variables, rates and guards of the reduced-row certificates (order {order}).", sfx)
    s += "/-- Variable `i` is digit `i` of a code:\n" + "\n".join(f"  {i}: {v}" for i, v in enumerate(var)) + " -/\n"
    s += f"def nvars : ℕ := {len(var)}\n\n"
    for v in ["k", "ki", "nu", "ni"]:
        s += f"/-- The index of `{v}`. -/\ndef i_{v} : ℕ := {idx[v]}\n\n"
    rv = sorted(rate_vars, key=lambda v: idx[v])
    for v in rv:
        s += (f"/-- `D {v}` of `swarm/X162/cartesian.py`. -/\ndef rate_{v} : CPoly :=\n  ["
              + ", ".join(f"({lit_int(c)}, nat_lit {m})" for c, m in terms(X.rates[v])) + "]\n\n")
    s += "/-- The derivation `D` of `swarm/X162/cartesian.py` on the variables that occur in a differentiated jet:\n"
    s += "(variable, `D variable`). -/\n"
    s += "def rates : List (ℕ × CPoly) :=\n  [" + ",\n   ".join(f"({idx[v]}, rate_{v})" for v in rv) + "]\n\n"
    s += ("/-- The other variables of the differentiated jets: profile constants, `nu = n`, `ni = 1/n`. -/\n"
          "def consts : List ℕ := [" + ", ".join(str(idx[v]) for v in const_vars) + "]\n\n")
    s += ("/-- The guard `k ki - 1`. -/\ndef guardK : CPoly := [(-1, 0), (1, 256 ^ i_k + 256 ^ i_ki)]\n\n"
          "/-- The guard `nu ni - 1`. -/\ndef guardN : CPoly := [(-1, 0), (1, 256 ^ i_nu + 256 ^ i_ni)]\n\n")
    s += "end\n\nend QS.RowLift" + sfx + "\n"
    files[f"RowLift{sfx}Base"] = s
    # the model: symbolic hypotheses, one named field per variable
    def expr(f):
        out = []
        for c, mon in zip(f.coeffs(), f.monoms()):
            fac = []
            for s0, e in zip(X.names, mon):
                if e:
                    fac.append(f"x {idx[s0]}" + (f" ^ {e}" if e > 1 else ""))
            c = int(c)
            body = " * ".join(fac) if fac else "1"
            out.append((c, body if abs(c) == 1 else f"{abs(c)} * {body}"))
        txt = ("-" if out[0][0] < 0 else "") + out[0][1]
        for c, b in out[1:]:
            txt += (" - " if c < 0 else " + ") + b
        return txt
    s = header([f"QS.Data.RowLift{sfx}Base", "QS.Lib.RowLiftSound"],
               f"The symbolic hypotheses of the reduced-row theorems (order {order}).", sfx)
    s = s.replace("@[expose] public section", "public section").replace("noncomputable section\n\n", "")
    s = s.replace("public import QS.Lib.RowLiftSound", "public import QS.Lib.RowLiftSound\nimport Mathlib.Tactic.Ring")
    names = " ".join(f"{i} = {v}" for i, v in enumerate(var))
    s += (f"/-- A model of the disk derivation of `swarm/X162/cartesian.py` at the values `x` (variable `i` is\n"
          f"`x i`: {names}): the derivation `δ` acts on the variables as cartesian's `D`, kills the profile\n"
          f"constants, and the guards hold. -/\n"
          f"structure Model {{A : Type*}} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A) : Prop where\n")
    for v in rv:
        s += f"  /-- `D {v} = {str(X.rates[v])}` -/\n  d_{v} : δ (x {idx[v]}) = {expr(X.rates[v])}\n"
    for v in const_vars:
        s += f"  /-- `{v}` is constant. -/\n  d_{v} : δ (x {idx[v]}) = 0\n"
    s += (f"  /-- `k ki = 1`. -/\n  guard_k : x {idx['k']} * x {idx['ki']} = 1\n"
          f"  /-- `nu ni = 1`. -/\n  guard_nu : x {idx['nu']} * x {idx['ni']} = 1\n\n")
    for v in rv:
        n = max(idx[X.names[i]] for i, e in enumerate(X.rates[v].degrees()) if e > 0) + 1
        s += (f"set_option linter.unusedTactic false in\n"
              f"theorem eval_rate_{v} {{A : Type*}} [CommRing A] (x : ℕ → A) :\n"
              f"    eval x rate_{v} = {expr(X.rates[v])} := by\n"
              f"  simp (disch := norm_num) only [rate_{v}, eval_cons, eval_nil, mono_eq_prod_lt x (n := {n}),\n"
              f"    Finset.prod_range_succ, Finset.prod_range_zero, digit]\n  norm_num\n  try ring\n\n")
    alts = " | ".join(["rfl"] * len(rv))
    s += ("/-- The data form of the rates. -/\n"
          "theorem Model.rates_ok {A : Type*} [CommRing A] {x : ℕ → A} {δ : Derivation ℤ A A} (h : Model x δ) :\n"
          "    ∀ c ∈ rates, eval x c.2 = δ (x c.1) := by\n"
          "  intro c hc\n  simp only [rates, List.mem_cons, List.mem_nil_iff, or_false] at hc\n"
          f"  rcases hc with {alts}\n"
          + "".join(f"  · exact (eval_rate_{v} x).trans h.d_{v}.symm\n" for v in rv) + "\n")
    alts = " | ".join(["rfl"] * len(const_vars))
    s += ("/-- The constants. -/\n"
          "theorem Model.consts_ok {A : Type*} [CommRing A] {x : ℕ → A} {δ : Derivation ℤ A A} (h : Model x δ) :\n"
          "    ∀ j ∈ consts, δ (x j) = 0 := by\n"
          "  intro j hj\n  simp only [consts, List.mem_cons, List.mem_nil_iff, or_false] at hj\n"
          f"  rcases hj with {alts}\n"
          + "".join(f"  · exact h.d_{v}\n" for v in const_vars) + "\n")
    s += "end QS.RowLift" + sfx + "\n"
    files[f"RowLift{sfx}Rates"] = s
    # jets, one file per label
    for l, top in need.items():
        s = header([f"QS.Data.RowLift{sfx}Base"],
                   f"Row `{l}` of `swarm/X162/cartesian.py` times {scale[l]} and its unreduced derivatives up to order {top}.",
                   sfx)
        for j in range(top + 1):
            s += poly_defs(f"jet_{l}_{j}", terms(jets[(l, j)])) + "\n"
        s += "end\n\nend QS.RowLift" + sfx + "\n"
        files[f"RowLift{sfx}Jet{l}"] = s
    # multipliers (the coefficients of the statement) and certificates
    for r, c in certs.items():
        labels = sorted({k[0] for _, k in c["pairs"]})
        names = [(f"mult_{r}_{i}", f"jet_{l}_{j}") for i, (_, (l, j)) in enumerate(c["pairs"])]
        s = header([f"QS.Data.RowLift{sfx}Base"],
                   f"The multipliers of the reduced row `{r}` (scale {c['S']}): the coefficients `mult_{r}_i` of the\n"
                   f"statements `row_{r}`, `row_{r}_model`. Certificate data (guard multipliers or Laurent pairs) is elsewhere.",
                   sfx)
        for i, (m, _) in enumerate(c["pairs"]):
            s += poly_defs(f"mult_{r}_{i}", terms(m)) + "\n"
        s += "end\n\nend QS.RowLift" + sfx + "\n"
        files[f"RowLift{sfx}Mult{r}"] = s
        imports = [f"QS.Data.RowLift{sfx}Mult{r}"] + [f"QS.Data.RowLift{sfx}Jet{l}" for l in labels]
        if route[r] == "guarded":
            s = header(imports, f"The guard multipliers and the guarded certificate of the reduced row `{r}` (scale {c['S']}).",
                       sfx)
            s += poly_defs(f"guard1_{r}", terms(c["g1"])) + "\n"
            s += poly_defs(f"guard2_{r}", terms(c["g2"])) + "\n"
            s += (f"/-- The certificate of row `{r}`: the sum of the products is zero. -/\n"
                  f"def cert_{r} : List (CPoly × CPoly) :=\n  [" + ",\n   ".join(f"({a}, {b})" for a, b in names)
                  + f",\n   (guardK, guard1_{r}),\n   (guardN, guard2_{r})]\n\n")
            s += "end\n\nend QS.RowLift" + sfx + "\n"
            files[f"RowLift{sfx}Cert{r}"] = s
        else:
            S, T, lrows, _ = c["laurent"]
            spec = ",\n   ".join(f"(({a}, {b}), {' ++ '.join(ms)}, {j})" for j, ms, a, b in lrows)
            s = header(imports,
                       f"The Laurent certificate of the reduced row `{r}` (scale {c['S']}), for M193's\n"
                       f"`QS.RowLiftAlt.checkLaurent`: no guard multipliers and no new polynomial. The multipliers with the\n"
                       f"same jet are joined (list append); every pair gets the shifts `(a, b)` for the multiplier and\n"
                       f"`(lauS_{r} - a, lauT_{r} - b)` for the jet.", sfx, extra=[LAURENT_SRC])
            s += (f"/-- The common power of `k` that clears `ki = k⁻¹` (the largest total `ki` degree of a pair). -/\n"
                  f"def lauS_{r} : ℕ := {S}\n\n"
                  f"/-- The common power of `nu` that clears `ni = nu⁻¹` (the largest total `ni` degree of a pair). -/\n"
                  f"def lauT_{r} : ℕ := {T}\n\n"
                  f"/-- The pairs of row `{r}`: (shifts of the multiplier, joined multipliers, jet). -/\n"
                  f"def spec_{r} : List ((ℕ × ℕ) × CPoly × CPoly) :=\n  [{spec}]\n\n")
            s += "end\n\nend QS.RowLift" + sfx + "\n"
            files[f"RowLift{sfx}Lau{r}"] = s
    # checks: jet steps per label
    hyps = ("(hrate : ∀ c ∈ rates, eval x c.2 = δ (x c.1)) (hconst : ∀ j ∈ consts, δ (x j) = 0)")

    def iterated(l, j):
        e = f"eval x jet_{l}_0"
        for _ in range(j):
            e = f"δ ({e})"
        return e

    def chk_header(imports, doc, private=(), opens="QS.Cert QS.RowLift"):
        imp = "\n".join([f"public import {m}" for m in imports] + [f"import {m}" for m in private])
        return (f"module\n\n{imp}\n\n/-! {doc}\nGenerated by `lean-pressure/gen/rowlift_cert.py`; do not edit. -/\n\n"
                f"public section\n\nnamespace QS.RowLift{sfx}\n\nopen {opens}\n\n")
    for l, top in need.items():
        if top == 0:
            continue
        s = chk_header([f"QS.Data.RowLift{sfx}Jet{l}", "QS.Lib.RowLiftSound"],
                       f"The jets of row `{l}`: kernel checks and their values `δ^j`.")
        for j in range(1, top + 1):
            s += (f"theorem deriv_{l}_{j} : checkDeriv 0 0 rates jet_{l}_{j - 1} jet_{l}_{j} = true := by\n"
                  f"  decide +kernel\n\n"
                  f"theorem supp_{l}_{j - 1} :\n    suppOk (consts ++ rates.map Prod.fst) nvars (orAll jet_{l}_{j - 1}) = true := by\n"
                  f"  decide +kernel\n\n")
        for j in range(1, top + 1):
            s += (f"theorem eval_jet_{l}_{j} {{A : Type*}} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A)\n"
                  f"    {hyps} :\n    eval x jet_{l}_{j} = {iterated(l, j)} := by\n"
                  f"  rw [derivStep rates consts nvars deriv_{l}_{j} supp_{l}_{j - 1} x δ hrate hconst]")
            s += f"\n  rw [eval_jet_{l}_{j - 1} x δ hrate hconst]\n\n" if j > 1 else "\n\n"
        s += "end QS.RowLift" + sfx + "\n"
        files[f"RowLift{sfx}Steps{l}"] = s
    # checks: one sum and the semantic identity per row
    for r, c in certs.items():
        used = sorted({l for _, (l, j) in c["pairs"] if j > 0})
        lau = route[r] == "laurent"
        s = chk_header(([f"QS.Data.RowLift{sfx}Lau{r}", "QS.Lib.RowLiftAltLaurent"] if lau
                        else [f"QS.Data.RowLift{sfx}Cert{r}"])
                       + [f"QS.Lib.RowLift{sfx}Steps{l}" for l in used]
                       + ["QS.Lib.RowLiftSound", f"QS.Lib.RowLift{sfx}Rates"],
                       (f"The reduced row `{r}` of X151 by the Laurent check (M193's `QS.RowLiftAlt.checkLaurent`, no guard\n"
                        f"multipliers in the check or in the imports): kernel check and meaning." if lau else
                        f"The reduced row `{r}` of X151 as a guarded elimination: kernel check and meaning."),
                       private=["Mathlib.Tactic.LinearCombination"],
                       opens="QS.Cert QS.RowLift QS.RowLiftAlt" if lau else "QS.Cert QS.RowLift")
        if lau:
            s += (f"/-- The kernel check of the Laurent form of row `{r}`. -/\n"
                  f"theorem sumL_{r} : checkLaurent i_k i_ki i_nu i_ni lauS_{r} lauT_{r} spec_{r} = true := by\n"
                  f"  decide +kernel\n\n")
        else:
            s += f"theorem sum_{r} : checkSum cert_{r} = true := by\n  decide +kernel\n\n"
        lhs = " +\n      ".join(f"eval x mult_{r}_{i} * {iterated(l, j)}" for i, (_, (l, j)) in enumerate(c["pairs"]))
        b, _ = rec[r]
        s += (f"/-- **Row `{r}`** (scale {c['S']}). In every commutative ring with a derivation `δ` that acts on the\n"
              f"variables by the rates of `swarm/X162/cartesian.py` and kills the constants, under the guards\n"
              f"`k ki = 1`, `nu ni = 1`: the base row `{b}` and the derivatives of the lifted rows, times their\n"
              f"multipliers, sum to the reduced row `{r}` (last term, multiplier `-{c['S']}/{scale[r]}` times the\n"
              f"scaled row). -/\n"
              f"theorem row_{r} {{A : Type*}} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A)\n    {hyps}\n"
              f"    (hk : x i_k * x i_ki = 1) (hn : x i_nu * x i_ni = 1) :\n"
              f"    {lhs} = 0 := by\n")
        if lau:
            s += (f"  have h := checkLaurent_sound x (by decide) (by decide) (by decide) (by decide) hk hn spec_{r} sumL_{r}\n"
                  f"  simp only [spec_{r}, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil"
                  + (", eval_append" if any(len(ms) > 1 for _, ms, _, _ in c["laurent"][2]) else "") + "] at h\n")
        else:
            s += (f"  have h := checkSum_sound x cert_{r} sum_{r}\n"
                  f"  simp only [cert_{r}, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil] at h\n")
        js = sorted({(l, j) for _, (l, j) in c["pairs"] if j > 0})
        if js:
            s += "  simp only [" + ", ".join(f"eval_jet_{l}_{j} x δ hrate hconst" for l, j in js) + "] at h\n"
        if lau:
            s += "  linear_combination h\n\n"
        else:
            s += ("  have gK : eval x guardK = x i_k * x i_ki - 1 := eval_guard x (by decide)\n"
                  "  have gN : eval x guardN = x i_nu * x i_ni - 1 := eval_guard x (by decide)\n"
                  "  rw [gK, gN] at h\n"
                  f"  linear_combination h - eval x guard1_{r} * hk - eval x guard2_{r} * hn\n\n")
        s += (f"/-- **Row `{r}`** in a model of the disk derivation (`Model`: the rates of `swarm/X162/cartesian.py`\n"
              f"as symbolic equations, the constants, the guards). -/\n"
              f"theorem row_{r}_model {{A : Type*}} [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A) (h : Model x δ) :\n"
              f"    {lhs} = 0 :=\n"
              f"  row_{r} x δ h.rates_ok h.consts_ok h.guard_k h.guard_nu\n\n")
        s += "end QS.RowLift" + sfx + "\n"
        files[f"RowLift{sfx}Row{r}"] = s
        # the certificate file of the other route is stale
        stale = DATA / f"RowLift{sfx}{'Cert' if lau else 'Lau'}{r}.lean"
        if stale.exists():
            stale.unlink()
            print(f"removed {stale} (route {route[r]})")
    rows = []
    for name, text in files.items():
        data = re.fullmatch(rf"RowLift{sfx}(Base|Jet\w+|Cert\w+|Mult\w+|Lau\w+)", name) is not None
        p = (DATA if data else OUT) / f"{name}.lean"
        p.write_text(text)
        digest = hashlib.sha256(text.encode()).hexdigest()
        assert len(text.encode()) < 2_000_000, (p, len(text.encode()))
        print(f"wrote {p} {len(text.encode())} bytes sha256 {digest}")
        if data:
            decls = sorted(set(re.findall(r"^def (\w+?)(?:_c\d+)? :", text, re.M)), key=lambda d: text.index(f"def {d}"))
            runs = []  # numbered runs mult_N_0 ... mult_N_28 as first … last
            for d in decls:
                m = re.fullmatch(r"(\w+_)(\d+)", d)
                if runs and m and runs[-1][0] == m[1]:
                    runs[-1][2] = d
                else:
                    runs.append([m[1] if m else None, d, d])
            shown = [f"`{a}`" if a == b else f"`{a}` … `{b}`" for _, a, b in runs]
            kind = re.fullmatch(rf"RowLift{sfx}(Base|Jet|Cert|Mult|Lau)\w*", name)[1]
            check = {"Mult": "with the jets by `decide +kernel` in `QS/Lib/RowLiftRow*`; the coefficients of the "
                             "statements `row_*`",
                     "Lau": "by `decide +kernel` (`checkLaurent`) in `QS/Lib/RowLiftRow*`",
                     "Cert": "by `decide +kernel` (`checkSum`) in `QS/Lib/RowLiftRow*`"}.get(
                         kind, "by `decide +kernel` in `QS/Lib/RowLift{Steps,Row}*`")
            rows.append(f"| `QS/Data/{name}.lean` | `QS.RowLift{sfx}`: " + ", ".join(shown)
                        + " (and any `_c` chunks) | `" + REGEN + "` (from `swarm/X162/cartesian.py`, "
                        "`swarm/X151/{row_lifts,drop43}.txt`) | none (generated; checked " + check + ") | "
                        + ("draft M200" if kind in ("Mult", "Lau", "Cert") else "draft M190") + " | " + digest + " |")
    print("\n".join("ROW " + r for r in rows))


if __name__ == "__main__":
    main()
