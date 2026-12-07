"""M152 referee: instrumented run of a COPY of check.py (hooks only, no change of semantics).

For each step it records: the variables of the gcd inputs (must be one common variable), the freshness and
distinctness of every inverse symbol (top-level nonzero, nonzero_divisor, split), and it dumps
  - the residual coefficient equations (name -> str) after the chart, and
  - the equation set at every resultant/gcd/unit step (label, step, eqs) for an independent recomputation.
Usage: python probe_checker.py CERT.json OUTDIR
"""
import json, pickle, sys, types
from pathlib import Path

src = Path(sys.argv[3] if len(sys.argv) > 3 else "swarm/M152/check.py").read_text()
marker = "        for st in steps:\n            op = st[\"op\"]\n"
assert src.count(marker) == 1
src = src.replace(marker, marker + "            HOOK(self, st, eqs, nonzero, label)\n")
mod = types.ModuleType("chk")
mod.__dict__["HOOK"] = lambda *a: None
exec(compile(src, "check_copy.py", "exec"), mod.__dict__)

cert_path, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
records = []
problems = []
inverse_seen = {}


def varset(ch, f):
    return {v for v, e in zip(ch.vars, f.degrees()) if e > 0}


def hook(ch, st, eqs, nonzero, label):
    op = st["op"]
    allv = set()
    for f in eqs.values():
        allv |= varset(ch, f)
    # inverse symbols in use in this branch
    invs = [iv for (_, iv) in nonzero.values()]
    if len(set(invs)) != len(invs):
        problems.append(f"[{label}] repeated inverse symbol among hypotheses: {invs}")
    for iv in invs:
        if iv in allv:
            problems.append(f"[{label}] inverse symbol {iv} occurs in an equation before {op}")
    if op == "gcd":
        vs = [varset(ch, eqs[n]) for n in st["eqs"]]
        common = set().union(*vs)
        rec = f"[{label}] gcd over {st['eqs']}: variables {[sorted(v) for v in vs]} degrees " + str(
            [max(eqs[n].degrees()) for n in st["eqs"]])
        records.append(rec)
        if len(common) > 1:
            problems.append("GCD OF POLYNOMIALS IN DIFFERENT VARIABLES: " + rec)
    if op in ("split",) and st.get("kind") == "zero_nonzero":
        if st["inverse"] in invs:
            problems.append(f"[{label}] split reuses inverse {st['inverse']}")
    if op == "nonzero_divisor":
        if st["inverse"] in invs:
            problems.append(f"[{label}] nonzero_divisor reuses inverse {st['inverse']}")
    if op in ("resultant", "gcd", "unit", "identity", "split"):
        dump = {"label": label, "step": {k: v for k, v in st.items() if k not in ("cofactors",)},
                "eqs": {n: str(f) for n, f in eqs.items()},
                "nonzero": {k: [str(h), iv] for k, (h, iv) in nonzero.items()},
                "vars": ch.vars}
        if op in ("unit", "identity") and isinstance(st.get("cofactors"), dict):
            dump["cofactors"] = st["cofactors"]
        records.append(f"[{label}] {op} {st.get('name','')} : {len(eqs)} equations")
        (out / f"state_{len(list(out.glob('state_*.json'))):03d}.json").write_text(json.dumps(dump))


mod.HOOK = hook
import os
if os.environ.get("PROBE_MUTATE_ROW"):
    mod.MUTATE_ROW = os.environ["PROBE_MUTATE_ROW"]  # same negative control as check.py --mutate-row
ch = mod.Checker(cert_path)
orig_res = ch.residuals


def residuals_dump():
    e = orig_res()
    (out / "residual_eqs.json").write_text(json.dumps({"vars": ch.vars, "eqs": {n: str(f) for n, f in e.items()}}))
    return e


ch.residuals = residuals_dump
stats = ch.run()
print("STATS", json.dumps(stats))
print("\n".join(records))
print("PROBLEMS:" if problems else "NO PROBLEMS FOUND")
print("\n".join(problems))
