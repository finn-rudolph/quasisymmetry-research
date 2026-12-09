"""Referee check of X91's data: Lean data (decoded by decode_lean.py from QS/Data/TStar4.lean) against the source
polynomials of swarm/M146/attach/rows/ (field.txt D_t..D_e, rows_chart.txt R0_Xi..R3_H04), as Laurent polynomials.

Independent of lean/gen/tstar4.py and of the source's laurent.py: its own parser of the Singular lines, its own
decoder of the Lean encoding. Also cross-checks the parser against laurent.py.

usage: python compare_source.py <worktree root>
"""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import decode_lean  # noqa: E402

CHART = ["t", "c", "d", "a", "u", "v", "e"]
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
NAMES = CHART + CONST            # Laurent exponent order: 7 chart variables (t, c, d may be negative), 14 constants
INV = {"ti": "t", "ci": "c", "di": "d"}
TOKEN = re.compile(r"([+-]?)([^+-]+)")


def parse_line(rhs):
    out = {}
    rhs = rhs.replace(" ", "")
    pos = 0
    for m in TOKEN.finditer(rhs):
        assert m.start() == pos, (pos, rhs[pos:pos + 40])
        pos = m.end()
        sign = -1 if m.group(1) == "-" else 1
        co = Fraction(sign)
        ex = [0] * len(NAMES)
        for f in m.group(2).split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fraction(f)
                continue
            mm = re.fullmatch(r"([A-Za-z]+)(\^(\d+))?", f)
            assert mm, f
            k, e = mm.group(1), int(mm.group(3) or 1)
            if k in INV:
                k, e = INV[k], -e
            ex[NAMES.index(k)] += e
        key = tuple(ex)
        out[key] = out.get(key, 0) + co
    assert pos == len(rhs)
    return {k: v for k, v in out.items() if v != 0}


def read(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("//") or not line.strip():
            continue
        assert line.startswith("poly ") and line.endswith(";"), line[:60]
        lhs, rhs = line[5:-1].split(" = ", 1)
        out[lhs.strip()] = parse_line(rhs)
    return out


def lean_to_laurent(d):
    """24-symbol exponent dict (t c d a u v e ti ci di + 14 constants) -> Laurent dict over NAMES."""
    out = {}
    for e, v in d.items():
        ex = list(e[:7]) + list(e[10:])
        ex[0] -= e[7]
        ex[1] -= e[8]
        ex[2] -= e[9]
        k = tuple(ex)
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def main(root):
    root = Path(root)
    src = {}
    src.update(read(root / "swarm/M146/attach/rows/field.txt"))
    src.update(read(root / "swarm/M146/attach/rows/rows_chart.txt"))
    # cross-check the parser against the source's own loader
    sys.path.insert(0, str(root / "swarm/M146/attach/rows"))
    import laurent
    assert tuple(NAMES) == laurent.ALL
    L = laurent.load(root / "swarm/M146/attach/rows")
    for k in CHART:
        assert L.field[k] == src["D_" + k], k
    for k in ["R0_Xi", "R1_W12", "R2_W21", "R3_H04"]:
        assert L.chart[k] == src[k], k
    print("own parser = laurent.py on D_t..D_e and R0..R3")

    lists, tables = decode_lean.parse(root / "lean/QS/Data/TStar4.lean")
    pairs = [("D_t", "D_t"), ("D_c", "D_c"), ("D_d", "D_d"), ("D_a", "D_a"), ("D_u", "D_u"), ("D_v", "D_v"),
             ("D_e", "D_e"), ("R0_Xi", "R0_Xi"), ("R1_W12", "R1_W12"), ("R2_W21", "R2_W21"),
             ("R3_H04", "R3_H04")]
    assert set(tables) == {p[0] for p in pairs}, set(tables)
    ok = True
    for ln, sn in pairs:
        lean = lean_to_laurent(decode_lean.to_dict(lists, tables, ln))
        same = lean == src[sn]
        ok &= same
        print(f"{ln:8s} lean {len(lean):5d} monomials, source {len(src[sn]):5d}: {'EQUAL' if same else 'DIFFERENT'}")
    # source-side facts used in the review
    t_neg = {k: max(-e[i] for e in src[k]) for k in src for i in [0]}
    print("max power of 1/t, 1/c, 1/d in the source:",
          {k: tuple(max(0, max(-e[i] for e in src[k])) for i in range(3)) for k in [p[1] for p in pairs]})
    print("ALL EQUAL" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
