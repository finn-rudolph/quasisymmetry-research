"""M146 brief writer: compare the exported field and rows (swarm/M146/attach/rows/) with the X88 referee's own engine
`swarm/X88/review/own.py` (mirror section Kb = 1, own field derivation from the raw rows; no X88 lane code).

Exact over Q, all constants symbolic. A row of charge m in own.py is multiplied by t^m, which makes it equal to the
row in X88's K = 1 section. The eighth row R0 is 6 H03.
Also checks the lane-facing loader attach/rows/laurent.py (pure Python, fractions) at random rational points.
"""
import random
import re
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402
from flint import fmpq  # noqa: E402

ATT = ROOT / "swarm/M146/attach/rows"
OWNNAME = dict(zip(own.ROWS, ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")))


def parse_file(path):
    out = {}
    for line in path.read_text().splitlines():
        if line.startswith("//") or not line.strip():
            continue
        name, rhs = line.split(" = ", 1)
        name = name.replace("poly ", "").strip()
        out[name] = rhs.rstrip(";")
    return out


TERM = re.compile(r"([+-]?)([^+-]+)")


def to_poly(s):
    total = own.ZERO
    acc = {}
    for sign, body in TERM.findall(s):
        co = Fraction(1)
        exps = [0] * len(own.NAMES)
        for f in body.split("*"):
            if f[0].isdigit():
                co *= Fraction(f)
            else:
                k, _, e = f.partition("^")
                exps[own.IDX[k]] += int(e) if e else 1
        if sign == "-":
            co = -co
        key = tuple(exps)
        acc[key] = acc.get(key, 0) + fmpq(co.numerator, co.denominator)
    return own.R.from_dict({k: v for k, v in acc.items() if v})


def main():
    t0 = time.time()
    field = parse_file(ATT / "field.txt")
    rows = parse_file(ATT / "rows_chart.txt")
    fld = own.Field({p: None for p in own.PROF}, None)
    for k, ok in (("t", "t"), ("c", "c"), ("d", "d"), ("a", "a"), ("u", "u"), ("v", "v"), ("e", "e")):
        assert own.norm(to_poly(field["D_" + k]) - fld.base_field[ok]) == own.ZERO, k
    assert own.norm(to_poly(field["A"]) - fld.A) == own.ZERO
    print("field and A: equal to the X88 referee's own derivation (exact, symbolic)", flush=True)
    fld.jets(6)
    env = fld.jenv()
    for name in own.ROWS:
        m, f = own.section_value(fld.rows[name], env, "_W" in name)
        if name == "L4_H03":
            f = own.norm(6 * f)
        mine = to_poly(rows[OWNNAME[name]])
        assert own.norm(mine - f) == own.ZERO, name
        print(f"{OWNNAME[name]}: charge {m}, {len(f)} terms, equal to own engine (exact, symbolic)  "
              f"{time.time()-t0:.1f}s", flush=True)
    # jet form vs chart form through the lane's pure-Python loader
    sys.path.insert(0, str(ATT))
    import laurent
    random.seed(146)
    for trial in range(3):
        pt = {k: Fraction(random.randint(-9, 9) or 1, random.randint(1, 7)) for k in laurent.ALL}
        L = laurent.load(ATT)
        for name in laurent.ROWS:
            a = laurent.ev(L.chart[name], pt)
            b = L.row_from_jets(name, pt)
            assert a == b, (name, trial)
    print("laurent.py: jet form with the recurrence = chart form at 3 random rational points, all 8 rows")
    print(f"done {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
