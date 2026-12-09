"""Generate `lean/QS/Data/JetRows*.lean` and `lean/QS/Tests/JetRows.lean`: the jet rows of levels 2-5 of the near-axis
hierarchy as certificate polynomials (`QS/Defs/CertPoly.lean`), lane M175.

Run from the repository root:  swarm/sw run M175 lean/gen/jet_rows.py

Inputs (sha256 checked below):
  swarm/M126/review/lanepolys/{w0,c,C3,O,w11,e03,e12}.txt   levels 2-4 (the same files as swarm/X64/lane/polys/)
  swarm/X73/brief/res_L45.json                               the twelve rows of levels 4 and 5

Each source polynomial f, an element of Q[I, K0, Kb0, u0, ub0, g0, gb0, Qj, Qbj, constants], is stored as the pair
(P, den): den the least common denominator of its coefficients and P = den * f with integer coefficients, a list of
(coefficient, code) sorted by code. Digit i (base 256) of a code is the exponent of variable i:

  0 I   1 K0   2 Kb0   3 u0 (= 1/K)   4 ub0 (= 1/Kb)   5 g0   6 gb0
  7..19 hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG
  20 + 2j Qj   21 + 2j Qbj   (j >= 0)

This is the valuation `QS.jetVal` of `QS/Defs/Levels.lean`. Nothing is simplified: the terms are those of the
files (I^2 never occurs; K0*u0 is not reduced).

Checks made here: w11.txt, e03.txt, e12.txt (M126) are the same polynomials as L4_W11, L4_H03, L4_H12 (X73);
every stored polynomial, evaluated by `certfmt.ev` at two integer points, has the value den * f computed from the
source text by another path (sympy for the .txt files, the JSON entries directly). The test file makes Lean
evaluate the stored lists at the same points and compare (`#guard`).
"""
import hashlib
import json
import math
import random
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import certfmt as cf  # noqa: E402

ROOT = HERE.parents[1]
POLYS = ROOT / "swarm/M126/review/lanepolys"
JSON = ROOT / "swarm/X73/brief/res_L45.json"
SHA = {
    "swarm/M126/review/lanepolys/w0.txt": "c50cd73b0533079bbe0a3d278db8c3bbaaf90e379f5f7314a129926a9447fdaf",
    "swarm/M126/review/lanepolys/c.txt": "7bbe397c706bc8a60a5ec8dacc627fce2d44e9ecc8614797aceef69716a5085d",
    "swarm/M126/review/lanepolys/C3.txt": "56ef5b1555b608c436e0f51b1341bdbdba52027a045a77e1e8c99a92cbab9a18",
    "swarm/M126/review/lanepolys/O.txt": "1ed9a4fb990f5af97abc5b909721432fec756a4561c4911659a9b2dc7f990c42",
    "swarm/M126/review/lanepolys/w11.txt": "f1e89ec03c3fb1ee5bbc267775953344bcadbe8bd7db7e75ab4b0fd219a854aa",
    "swarm/M126/review/lanepolys/e03.txt": "c5c5ed970cbe8a1ba452c1a788f21c8aacaa2cfd12ccc1a5ae4670172149c256",
    "swarm/M126/review/lanepolys/e12.txt": "5407afc36c2cc109580863928b5bd0c348420e2e27c0b94a415568e9181b96fe",
    "swarm/X73/brief/res_L45.json": "70534653b03d4a100f7fe35520bf0beb3d5820c6697d27b6298309d1081eabfc",
}
for name, h in SHA.items():
    d = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
    if d != h:
        print(f"jet_rows.py: sha256 of {name} is {d}, expected {h}")
        sys.exit(3)

CONSTS = ["hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
FIXED = ["I", "K0", "Kb0", "u0", "ub0", "g0", "gb0"] + CONSTS
NQ = 8                        # the files use Q0..Q6; the points of the test give values to Q0..Q7
NVARS = len(FIXED) + 2 * NQ   # 36


def index(v):
    if v in FIXED:
        return FIXED.index(v)
    if v.startswith("Qb") and v[2:].isdigit():
        return 21 + 2 * int(v[2:])
    if v.startswith("Q") and v[1:].isdigit():
        return 20 + 2 * int(v[1:])
    raise ValueError(f"unknown symbol {v}")


def name_of(i):
    return FIXED[i] if i < len(FIXED) else ("Q" if i % 2 == 0 else "Qb") + str((i - 20) // 2)


def add_term(p, coef, mon):
    """p: dict code -> Fraction; mon: list of (symbol, exponent)."""
    ex = {}
    for v, k in mon:
        i = index(v)
        ex[i] = ex.get(i, 0) + int(k)
    assert ex.get(0, 0) <= 1, "I^2 in a source term"
    assert all(0 < e < 256 for e in ex.values())
    m = sum(e << (8 * i) for i, e in ex.items())
    p[m] = p.get(m, Fraction(0)) + coef
    if p[m] == 0:
        del p[m]


def parse_txt(text):
    """A sum of terms  [+-] [num[/den]*] sym[^e]*...  (the .txt files)."""
    text = text.replace(" ", "").replace("\n", "")
    terms, cur = [], ""
    for ch in text:
        if ch in "+-" and cur and cur[-1] not in "^*/":
            terms.append(cur)
            cur = ch
        else:
            cur += ch
    terms.append(cur)
    p = {}
    for t in terms:
        sgn = -1 if t.startswith("-") else 1
        coef, mon = Fraction(sgn), []
        for f in t.lstrip("+-").split("*"):
            if f[0].isdigit():
                coef *= Fraction(f)
            else:
                v, _, e = f.partition("^")
                mon.append((v, int(e) if e else 1))
        add_term(p, coef, mon)
    return p, len(terms)


def parse_json(entry):
    p = {}
    for num, den, mon in entry:
        add_term(p, Fraction(num, den), mon)
    return p, len(entry)


def stored(p):
    den = math.lcm(*(c.denominator for c in p.values()))
    return den, sorted(((int(c * den), m) for m, c in p.items()), key=lambda t: t[1])


# ------------------------------------------------------------------ the second path, for the test values
def value_txt(text, pt):
    import sympy as sp
    loc = {name_of(i): sp.Symbol(name_of(i)) for i in range(NVARS)}
    e = sp.sympify(text.strip(), locals=loc)
    val = e.subs({loc[name_of(i)]: sp.Integer(pt[i]) for i in range(NVARS)})
    val = sp.nsimplify(val)
    assert val.is_Rational, val
    return Fraction(int(val.p), int(val.q))


def value_json(entry, pt):
    tot = Fraction(0)
    for num, den, mon in entry:
        v = Fraction(num, den)
        for s, k in mon:
            v *= Fraction(pt[index(s)]) ** k
        tot += v
    return tot


HEADER = """-- Generated by lean/gen/jet_rows.py (M175).
{sha}
module

public import QS.Defs.CertPoly

/-! {doc}

Each polynomial `f` of the source is stored as `X : CPoly` and `X_den : ℕ` with `X = X_den * f`: integer
coefficients, codes of `QS/Defs/CertPoly.lean`, sorted by code, raw literals in chunks of 256 terms. Digit `i` of a
code is the exponent of variable `i`:
`0 I`, `1 K0`, `2 Kb0`, `3 u0 = 1/K`, `4 ub0 = 1/Kb`, `5 g0`, `6 gb0`,
`7..19 hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`, `20 + 2j Qj`, `21 + 2j Qbj`
(the valuation `QS.jetVal` of `QS/Defs/Levels.lean`). -/

@[expose] public section

namespace QS.JetRows

open QS.Cert
"""


def lean_poly(name, den, terms, doc):
    out, names = [], []
    for i in range(0, max(len(terms), 1), cf.CHUNK):
        cn = f"{name}_{i // cf.CHUNK}"
        names.append(cn)
        out.append(f"def {cn} : CPoly :=\n  {cf.lit(terms[i:i + cf.CHUNK])}")
    out.append(f"/-- {doc} ({len(terms)} terms), times `{name}_den`. -/\n"
               f"def {name} : CPoly := List.flatten [{', '.join(names)}]")
    out.append(f"/-- The denominator of `{name}`: the stored list is `{den}` times the source polynomial. -/\n"
               f"def {name}_den : ℕ := {den}")
    return "\n\n".join(out)


def main():
    raw_json = json.loads(JSON.read_text())
    src = {}      # name -> (dict, source term count, doc, kind, raw)
    txt = {"w0": ("w0", "`w0.txt`: W on the axis, `2 i (K ḡ - K̄ g)`"),
           "sextupole": ("c", "`c.txt`: `K̄² c₃*`, the sextupole relation"),
           "C3": ("C3", "`C3.txt`: the row C3 of level 3"),
           "octupole": ("O", "`O.txt`: `c₄*`, the octupole relation")}
    for name, (f, doc) in txt.items():
        text = (POLYS / f"{f}.txt").read_text()
        p, n = parse_txt(text)
        src[name] = (p, n, doc, "txt", text)
    for key, entry in raw_json.items():
        lvl, name = key.split("_")
        p, n = parse_json(entry)
        a, b = int(name[1]), int(name[2])
        what = "S" if name[0] == "W" else "R"
        src[name] = (p, n, f"`res_L45.json`, `{key}`: the coefficient of `ζ^{a} ζ̄^{b}` of `{what}_{a + b}`", "json", entry)
    # the level-4 files of M126 are the level-4 entries of X73
    for f, name in (("w11", "W11"), ("e03", "H03"), ("e12", "H12")):
        p, _ = parse_txt((POLYS / f"{f}.txt").read_text())
        assert p == src[name][0], f"{f}.txt differs from {name}"
    print("w11.txt, e03.txt, e12.txt equal L4_W11, L4_H03, L4_H12 term by term")

    rnd = random.Random(175)
    pts = [[rnd.choice([-3, -2, -1, 1, 2, 3]) for _ in range(NVARS)] for _ in range(2)]

    files = [("JetRowsL34", ["w0", "sextupole", "C3", "octupole", "W11", "H03", "H12", "H21", "H30"],
              "The jet rows of levels 2 to 4 of the near-axis hierarchy: `w0`, the sextupole and octupole relations, "
              "C3, and the five rows of level 4. Sources: `swarm/M126/review/lanepolys/` (`w0.txt`, `c.txt`, `C3.txt`, "
              "`O.txt`) and `swarm/X73/brief/res_L45.json` (`L4_W11`, `L4_H03`, `L4_H12`, `L4_H21`, `L4_H30`)."),
             ("JetRowsW5", ["W12", "W21"],
              "The rows `L5_W12`, `L5_W21` of level 5 of the near-axis hierarchy (`swarm/X73/brief/res_L45.json`)."),
             ] + [(f"JetRows{n}", [n], f"The row `L5_{n}` of level 5 of the near-axis hierarchy "
                   "(`swarm/X73/brief/res_L45.json`).") for n in ("H04", "H13", "H22", "H31", "H40")]
    shas = "\n".join(f"-- sha256 {k} {v}" for k, v in SHA.items())
    tests = []
    total = 0
    for fname, names, doc in files:
        out = [HEADER.format(sha=shas, doc=doc)]
        for name in names:
            p, n, pdoc, kind, raw = src[name]
            assert len(p) == n, (name, len(p), n)          # no two source terms have the same monomial
            den, terms = stored(p)
            total += len(terms)
            out.append(lean_poly(name, den, terms, pdoc))
            vals = []
            for pt in pts:
                v = value_txt(raw, pt) if kind == "txt" else value_json(raw, pt)
                assert cf.ev(terms, pt) == den * v, name
                vals.append(int(den * v))
            tests.append((fname, name, vals))
            print(f"{name}: {len(terms)} terms, den {den}")
        out.append("end QS.JetRows\n")
        path = ROOT / f"lean/QS/Data/{fname}.lean"
        path.write_text("\n\n".join(out))
        print("wrote", path.relative_to(ROOT), "size", path.stat().st_size, "sha256",
              hashlib.sha256(path.read_bytes()).hexdigest())
    print("total terms", total)

    imports = "\n".join(f"import QS.Data.{f}\nmeta import QS.Data.{f}" for f, _, _ in files)
    t = [f"""-- Generated by lean/gen/jet_rows.py (M175).
module

{imports}

/-! The stored jet rows (`QS/Data/JetRows*.lean`), evaluated by Lean at two integer points (every symbol of the
layout an independent integer), against the values `den * f` that `lean/gen/jet_rows.py` computes from the source
files by another path (sympy for the `.txt` files, the JSON entries directly). -/

open QS.Cert QS.JetRows

/-- The monomial of code `m` at the integer point `x` (variables `0..{NVARS - 1}`). -/
private def monoAt (x : List ℤ) (m : ℕ) : ℤ :=
  (List.range {NVARS}).foldl (fun acc i => acc * x.getD i 0 ^ (m / 256 ^ i % 256)) 1

/-- The value of a stored polynomial at the integer point `x`. -/
private def valueAt (x : List ℤ) (p : CPoly) : ℤ := p.foldl (fun acc t => acc + t.1 * monoAt x t.2) 0
"""]
    for k, pt in enumerate(pts):
        t.append(f"private def pt{k} : List ℤ := [{', '.join(str(v) for v in pt)}]")
    for fname, name, vals in tests:
        for k, v in enumerate(vals):
            t.append(f"#guard valueAt pt{k} {name} == ({v})")
    tpath = ROOT / "lean/QS/Tests/JetRows.lean"
    tpath.write_text("\n\n".join(t) + "\n")
    print("wrote", tpath.relative_to(ROOT))


if __name__ == "__main__":
    main()
