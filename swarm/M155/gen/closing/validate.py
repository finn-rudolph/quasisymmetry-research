"""Replay closing_R{1,2}.json (or CLOSING.json on EQS.txt) with M152's own run_steps (swarm/M152/check.py, unchanged) on the brief's equation
files.  Usage: validate.py [R ...]   (default: 2 1)"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "M152"))
import check  # noqa: E402

CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
BASE = ["x1", "x2", "x3", "l1", "l2", "l3", "w0", "w1", "w2", "w3"] + CONST + ["idl"]


def validate(R, src=None, closing=None):
    t0 = time.time()
    closing = Path(closing) if closing else HERE / f"closing_R{R}.json"
    data = json.loads(closing.read_text())
    ch = check.Checker.__new__(check.Checker)
    ch.cert = {"ring": {"vars": BASE + data["vars_extra"]}, "chart": {"kind": "laurent"}}
    ch.base = HERE
    ch.stats = {"identities": 0, "identity_terms": 0, "pivots": 0, "recomputations": 0, "branches": 0,
                "expectations": 0, "splits": 0}
    ch.log = []
    ch.make_ring()
    ch.inverse_pairs = []
    ch.chart_symbols = set()
    eqs = {}
    src = Path(src) if src else ROOT / "swarm" / "M155" / "brief" / f"fin_R{R}w_N3.txt"
    for line in src.read_text().splitlines():
        if "::" in line:
            n, _, p = line.partition("::")
            eqs[n.strip()] = ch.poly(p.strip())
    nonzero = {"dl": (ch.gen["dl"], "idl")}
    ch.run_steps(data["steps"], eqs, nonzero, f"R{R}")
    ok = ch.stats["branches"] >= 1 and not ch.stats.get("open_branches")
    size = closing.stat().st_size
    print(f"R={R}: {'VALID' if ok else 'NOT VALID'}; {len(eqs)} equations from {src.name}; "
          f"{size} bytes; {time.time()-t0:.1f} s; stats {json.dumps(ch.stats)}", flush=True)
    return ok


if __name__ == "__main__":
    # validate.py [R ...]  or  validate.py R EQS.txt CLOSING.json
    if len(sys.argv) == 4:
        ok = validate(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        ok = all([validate(R) for R in (sys.argv[1:] or ["2", "1"])])
    print("ALL VALID" if ok else "SOME NOT VALID")
    sys.exit(0 if ok else 1)
