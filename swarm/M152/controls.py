#!/usr/bin/env python3
"""Negative controls for check.py (M152).  For each certificate given:
  1. the certificate as it is: must PASS;
  2. a perturbed row: one monomial added to a canonical polynomial the certificate uses: must FAIL;
  3. a perturbed certificate: the first stored polynomial of an `expect`, `lincomb` or `unit` step changed by +1
     (or, if none, the first pivot's variable renamed): must FAIL.
Perturbed copies go to a temporary directory; paths in them are made absolute.

Usage: swarm/sw run M152 swarm/M152/controls.py swarm/M152/cert/A.json [B.json ...] [--row NAME:TERM ...]
Exit status 0 iff every control behaves as required.
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check.py"


def run(args):
    r = subprocess.run([sys.executable, str(CHECK)] + args, capture_output=True, text=True)
    last = [ln for ln in r.stdout.splitlines() if ln.startswith(("PASS", "FAIL", "INCOMPLETE"))]
    return r.returncode, (last[-1] if last else r.stdout[-300:] + r.stderr[-300:])


def perturb(cert):
    c = copy.deepcopy(cert)

    def walk(steps):
        for st in steps:
            if st["op"] == "expect":
                st["value"] = f"({st['value']}) + 1"
                return f"expect {st['eq']} + 1"
            if st["op"] == "lincomb":
                n, co = st["terms"][0]
                st["terms"][0] = [n, f"({co}) + 1"]
                return f"lincomb {st['name']}: multiplier of {n} + 1"
            if st["op"] in ("unit", "identity") and isinstance(st["cofactors"], dict):
                k = next(iter(st["cofactors"]))
                st["cofactors"][k] = f"({st['cofactors'][k]}) + 1"
                return f"{st['op']}: cofactor of {k} + 1"
            if st["op"] == "split":
                for key in ("zero", "nonzero", "one"):
                    if key in st:
                        r = walk(st[key])
                        if r:
                            return r
        return None
    what = walk(c["steps"])
    return c, what


def main(argv):
    certs = [a for a in argv if a.endswith(".json")]
    rows = [a for a in argv if ":" in a and not a.endswith(".json")]
    ok = True
    tmp = Path(tempfile.mkdtemp(prefix="m152ctl"))
    for i, path in enumerate(certs):
        path = Path(path).resolve()
        cert = json.loads(path.read_text())
        code, line = run([str(path)])
        good = code == 0
        print(f"{path.name}: as is -> {line[:120]}  [{'ok' if good else 'WRONG: must pass'}]", flush=True)
        ok &= good
        row = rows[i] if i < len(rows) else "R1_W12:t^3*c*d*a"
        code, line = run(["--mutate-row", row, str(path)])
        good = code != 0
        print(f"{path.name}: row {row} -> {line[:120]}  [{'ok' if good else 'WRONG: must fail'}]", flush=True)
        ok &= good
        c2, what = perturb(cert)
        c2["input"]["dir"] = str((path.parent / cert["input"]["dir"]).resolve())

        def absolutize(steps):
            for st in steps:
                if st.get("op") in ("unit", "identity") and isinstance(st.get("cofactors"), str):
                    st["cofactors"] = str((path.parent / st["cofactors"]).resolve())
                for key in ("zero", "nonzero", "one"):
                    if key in st:
                        absolutize(st[key])
        absolutize(c2["steps"])
        p2 = tmp / f"perturbed_{path.name}"
        p2.write_text(json.dumps(c2))
        code, line = run([str(p2)])
        good = code != 0
        print(f"{path.name}: certificate ({what}) -> {line[:120]}  [{'ok' if good else 'WRONG: must fail'}]",
              flush=True)
        ok &= good
    print("CONTROLS OK" if ok else "CONTROLS FAILED", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
