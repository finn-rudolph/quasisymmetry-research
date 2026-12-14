"""M190: exact comparison of the row data inside the Lean files with the second exporter (X152 transfer.py).

Reads the committed Lean data (lean-pressure/QS/Data/RowLiftBase.lean for the variable order and
RowLiftJet*.lean for the scaled rows), decodes the packed codes, divides by the scale, and compares with
swarm/X152/transfer.py's raw rows (Q2, C32, Q3, C43) and reduced rows (C, M, N), using the variable
dictionary of cartesian.compare(). Uses cartesian.py only for its variable names and polynomial ring.

Run from the repository root:  swarm/sw run M190 swarm/M190/crosscheck.py
"""
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/X152")
import cartesian as X  # noqa: E402
import transfer  # noqa: E402

LIB = Path("lean-pressure/QS/Data")
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")


def var_order():
    text = (LIB / "RowLiftBase.lean").read_text()
    block = text.split("Variable `i` is digit `i` of a code:")[1].split("-/")[0]
    return [line.split(":")[1].strip() for line in block.strip().splitlines()]


def lean_poly(label, var):
    """The polynomial `jet_<label>_0` of the Lean file, divided by its scale."""
    text = (LIB / f"RowLiftJet{label}.lean").read_text()
    scale = int(re.search(r"times (\d+) and its unreduced", text)[1])
    defs = dict(re.findall(r"def (jet_\w+) : CPoly :=\s*(.*?)\n\n", text, re.S))
    body = defs[f"jet_{label}_0"]
    if body.startswith("List.flatten"):
        body = "".join(defs[n.strip()] for n in body[len("List.flatten ["):-1].split(","))
    terms = {}
    pos = {s: X.names.index(s) for s in var}
    for sign, c, code in TERM.findall(body):
        c = int(c) if sign == "ofNat" else -int(c) - 1
        code = int(code)
        mon = [0] * len(X.names)
        for i, s in enumerate(var):
            mon[pos[s]] = (code >> (8 * i)) & 255
        assert code >> (8 * len(var)) == 0
        terms[tuple(mon)] = terms.get(tuple(mon), 0) + c
    return X.ring.from_dict(terms) / scale, len(TERM.findall(body))


def main():
    t0 = time.time()
    r, check = transfer.raw()
    target = transfer.reduced(r, check)
    target["N"] = transfer.lower(r, target, check["C43"], "drop43")
    print(f"transfer.raw/reduced/lower {time.time() - t0:.1f} s")
    alias = dict(ki="L", ni="h", x="X", nu="n", u="x", v="y")
    mp = [r.g[alias.get(s, s)] if s not in X.higher else r.z for s in X.names]
    var = var_order()
    fails = []
    for label, ref in [("Q2", check["Q2"]), ("C32", check["C32"]), ("Q3", check["Q3"]), ("C43", check["C43"]),
                       ("C", target["C"]), ("M", target["M"]), ("N", target["N"])]:
        f, n = lean_poly(label, var)
        res = f.compose(*mp) - ref
        print(f"{label}: {n} Lean terms, residual against transfer.py: {len(res)} terms")
        if res:
            fails.append(label)
    assert not fails, fails
    print("CROSSCHECK PASS: the rows in the Lean data equal X152 transfer.py's rows.")


if __name__ == "__main__":
    main()
