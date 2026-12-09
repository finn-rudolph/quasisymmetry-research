"""X97 light review: an independent check of the Lean data behind QS.CertA2..A4 and QS.EightRowsAreFour.

Own parsers only (no generator or lane code):
 1. Decode every table the statements name, from the Lean files: X91's rows R0..R3 and field (TStar4.lean),
    M169's R4 (CertA1Table.lean), X97's R5..R7 (TStarRows8.lean), X95's coefficients (TStarUpperCoefficients.lean).
 2. Compare R4..R7 (and R0..R3, the field) term by term, exactly, with M146's rows_chart.txt / field.txt.
 3. Evaluate both sides of the four identities R_{4+i} = sum_j coef[i][j] * gen_j (gen = R0,R1,R2,R3,DR1,DR2) at
    random points mod p = 2^61 - 1, with D as X91 defines it (D t_i^{-1} = -t_i^{-2} D t_i, constants D = 0),
    at generic constants, at dl = 0, and at dl = hF = 0; plus negative controls.
Run from the worktree root:  swarm/sw run X97 swarm/X97/review/identities_modp.py
"""
import re
import sys
from fractions import Fraction
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[3]
LEAN = ROOT / "lean/QS/Data"
P = (1 << 61) - 1
LETTERS = "t c d a u v e ti ci di dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
INVOF = {7: 0, 8: 1, 9: 2}  # ti, ci, di are the inverses of t, c, d


def word(n):
    """Bijective base 24, as QS.TStar.factors."""
    out = []
    while n > 0:
        n -= 1
        out.append(n % 24)
        n //= 24
    return out


TERM = re.compile(r"\((?:Int\.(ofNat|negSucc) \(nat_lit (\d+)\)|(-?\d+)), (?:nat_lit )?(\d+)\)")


def lean_tables(path):
    src = path.read_text()
    chunks = {}
    for name, body in re.findall(r"def (\w+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]", src, re.S):
        rest = TERM.sub("", body)
        assert re.fullmatch(r"[\s,]*", rest), (path.name, name, rest[:80])
        terms = []
        for kind, mag, plain, code in TERM.findall(body):
            c = int(plain) if plain else (int(mag) if kind == "ofNat" else -1 - int(mag))
            terms.append((c, int(code)))
        chunks[name] = terms
    tables = {}
    for name, num, den, body in re.findall(
            r"def (\w+) : (?:TStar\.)?TermTable where\s*scale := (\d+) / (\d+)\s*chunks := \[([^\]]*)\]", src):
        terms = []
        for ch in body.split(","):
            if ch.strip():
                terms += chunks[ch.strip()]
        tables[name] = (Fraction(int(num), int(den)), terms)
    return tables


def laurent_of_table(tab):
    """Exponent dict over t c d a u v e + 14 constants, with ti -> t^-1 etc."""
    scale, terms = tab
    out = {}
    for c, code in terms:
        ex = [0] * 21
        for l in word(code):
            if l in INVOF:
                ex[INVOF[l]] -= 1
            elif l < 7:
                ex[l] += 1
            else:
                ex[l - 3] += 1
        key = tuple(ex)
        out[key] = out.get(key, 0) + scale * c
        if out[key] == 0:
            del out[key]
    return out


NAMES21 = LETTERS[:7] + LETTERS[10:]


def parse_singular(rhs):
    """M146's text format: sums of products of rationals and names with ^ powers; ti, ci, di inverses."""
    idx = {n: i for i, n in enumerate(NAMES21)}
    inv = {"ti": 0, "ci": 1, "di": 2}
    out = {}
    for sign, tok in re.findall(r"([+-]?)([^+-]+)", rhs.replace(" ", "")):
        co = Fraction(-1 if sign == "-" else 1)
        ex = [0] * 21
        for f in tok.split("*"):
            if f[0].isdigit():
                co *= Fraction(f)
                continue
            k, _, e = f.partition("^")
            e = int(e) if e else 1
            if k in inv:
                ex[inv[k]] -= e
            else:
                ex[idx[k]] += e
        key = tuple(ex)
        out[key] = out.get(key, 0) + co
        if out[key] == 0:
            del out[key]
    return out


def read_singular(path):
    out = {}
    for line in path.read_text().splitlines():
        m = re.match(r"poly (\w+) = (.*);\s*$", line)
        if m:
            out[m[1]] = parse_singular(m[2])
    return out


def fmod(q):
    return q.numerator % P * pow(q.denominator % P, -1, P) % P


def ev_and_d(tab, z, dz):
    """Value and D-value of a table at letters z (mod P); dz = D of each letter (0 for constants)."""
    scale, terms = tab
    val = dval = 0
    for c, code in terms:
        ls = word(code)
        m = 1
        for l in ls:
            m = m * z[l] % P
        val += c * m
        # D(m) = m * sum over factors of D(z_l)/z_l
        s = 0
        for l in ls:
            if dz[l]:
                s += dz[l] * pow(z[l], -1, P)
        dval += c * m % P * (s % P)
    sc = fmod(scale)
    return sc * val % P, sc * dval % P


def ev(tab, z):
    scale, terms = tab
    val = 0
    for c, code in terms:
        m = 1
        for l in word(code):
            m = m * z[l] % P
        val += c * m
    return fmod(scale) * val % P


def main():
    t4 = lean_tables(LEAN / "TStar4.lean")
    a1 = lean_tables(LEAN / "CertA1Table.lean")
    r8 = lean_tables(LEAN / "TStarRows8.lean")
    co = lean_tables(LEAN / "TStarUpperCoefficients.lean")
    rows = [t4["R0_Xi"], t4["R1_W12"], t4["R2_W21"], t4["R3_H04"], a1["R4_H13"],
            r8["R5_H22"], r8["R6_H31"], r8["R7_H40"]]
    rownames = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
    field = {k: t4["D_" + k] for k in ("t", "c", "d", "a", "u", "v", "e")}
    empty = (Fraction(1), [])
    grid = [[co.get(f"coef{i + 1}_{j}", empty) for j in range(6)] for i in range(4)]
    present = sorted(k for k in co if k.startswith("coef"))
    print("coefficient tables present:", " ".join(present))

    # 2. exact comparison with M146
    src_rows = read_singular(ROOT / "swarm/M146/attach/rows/rows_chart.txt")
    src_field = read_singular(ROOT / "swarm/M146/attach/rows/field.txt")
    for name, tab in zip(rownames, rows):
        same = laurent_of_table(tab) == src_rows[name]
        print(f"{name}: {len(tab[1])} Lean terms, scale {tab[0]}, equal to M146 rows_chart.txt: {same}")
        assert same
    for k, tab in field.items():
        assert laurent_of_table(tab) == src_field["D_" + k], k
    print("field D_t..D_e equal to M146 field.txt: True")

    # 3. the identities mod P
    rng = Random(20261209)
    ok = True
    for label in ("generic", "dl = 0", "dl = hF = 0", "generic 2"):
        z = [rng.randrange(1, P) for _ in range(24)]
        for l, i in INVOF.items():
            z[l] = pow(z[i], -1, P)
        if label != "generic" and label != "generic 2":
            z[10] = 0
        if label == "dl = hF = 0":
            z[11] = 0
        dz = [0] * 24
        for i, k in enumerate(("t", "c", "d", "a", "u", "v", "e")):
            dz[i] = ev(field[k], z)
        for l, i in INVOF.items():
            dz[l] = -z[l] * z[l] % P * dz[i] % P
        vals = [ev(r, z) for r in rows]
        _, d1 = ev_and_d(rows[1], z, dz)
        _, d2 = ev_and_d(rows[2], z, dz)
        gens = vals[:4] + [d1, d2]
        res = []
        for i in range(4):
            rhs = sum(ev(grid[i][j], z) * gens[j] for j in range(6)) % P
            res.append(vals[4 + i] == rhs)
        # negative controls: drop the DR terms of A2, A3, A4; add 1 to the R3 coefficient of A3
        ctl = []
        for i in range(1, 4):
            rhs = sum(ev(grid[i][j], z) * gens[j] for j in range(4)) % P
            ctl.append(vals[4 + i] == rhs)
        rhs = (sum(ev(grid[2][j], z) * gens[j] for j in range(6)) + gens[3]) % P
        ctl.append(vals[6] == rhs)
        print(f"point {label}: identities A1..A4 hold mod p: {res}; controls (must be False): {ctl}")
        ok &= all(res) and not any(ctl)
        # DR1, DR2 against M146's laurent.D at the same point would need Fractions; the chain rule above is
        # X91's polyDerivation: D(letter) = field for t..e, -x_i^2 * field(position i) for the inverses.
    print("ALL OK" if ok else "FAILURE")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
