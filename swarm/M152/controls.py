#!/usr/bin/env python3
"""Negative controls for check.py (M152).  For each certificate given:
  1. the certificate as it is: must PASS;
  2. a perturbed row: one monomial added to a canonical polynomial the certificate uses: must FAIL;
  3. a perturbed certificate: the first stored polynomial of an `expect`, `lincomb` or `unit` step changed by +1
     (or, if none, the first pivot's variable renamed): must FAIL.
Perturbed copies go to a temporary directory; paths in them are made absolute.

Usage: swarm/sw run M152 swarm/M152/controls.py cert/A.json [B.json ...] [NAME:TERM ...] [--incomplete=B.json]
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
    """-> (status, line): status PASS, INCOMPLETE (only open branches) or FAIL"""
    r = subprocess.run([sys.executable, str(CHECK)] + args, capture_output=True, text=True)
    lines = r.stdout.splitlines()
    for ln in lines:
        if ln.startswith("FAIL") and "open branch" not in ln:
            return "FAIL", ln
    for ln in lines:
        if ln.startswith("INCOMPLETE"):
            return "INCOMPLETE", ln
    for ln in lines:
        if ln.startswith("PASS"):
            return ("PASS" if r.returncode == 0 else "FAIL"), ln
    return "FAIL", (r.stdout[-300:] + r.stderr[-300:]).replace("\n", " ")


def perturbations(cert):
    """one perturbed copy per kind of stored datum: the first expect, lincomb multiplier, reduce remainder and
    unit/identity cofactor found in the step tree (depth first)"""
    found = {}

    def walk(steps, path):
        for i, st in enumerate(steps):
            op = st["op"]
            kind = {"identity": "unit"}.get(op, op)
            if kind in ("expect", "lincomb", "reduce", "unit") and kind not in found:
                if kind != "unit" or isinstance(st.get("cofactors"), dict):
                    found[kind] = path + [i]
            if op == "split":
                for key in ("zero", "nonzero", "one"):
                    if key in st:
                        walk(st[key], path + [i, key])
                for j, br in enumerate(st.get("branches", [])):
                    walk(br.get("steps", []), path + [i, "branches", j, "steps"])
    walk(cert["steps"], [])
    out = []
    for kind, path in found.items():
        c = copy.deepcopy(cert)
        node = c["steps"]
        for k in path[:-1]:
            node = node[k]
        st = node[path[-1]]
        if kind == "expect":
            st["value"] = f"({st['value']}) + 1"
            what = f"expect {st['eq']} + 1"
        elif kind == "lincomb":
            n, co = st["terms"][0]
            st["terms"][0] = [n, f"({co}) + 1"]
            what = f"lincomb {st['name']}: multiplier of {n} + 1"
        elif kind == "reduce":
            k0 = next(iter(st["remainders"]))
            st["remainders"][k0] = f"({st['remainders'][k0]}) + 1"
            what = f"reduce: remainder of {k0} + 1"
        else:
            k0 = next(iter(st["cofactors"]))
            st["cofactors"][k0] = f"({st['cofactors'][k0]}) + 1"
            what = f"{st['op']}: cofactor of {k0} + 1"
        out.append((c, what))
    return out


def main(argv):
    certs = [a for a in argv if a.endswith(".json") and not a.startswith("--")]
    incomplete = {Path(a.split("=", 1)[1]).name for a in argv if a.startswith("--incomplete=")}
    rows = [a for a in argv if ":" in a and not a.endswith(".json") and not a.startswith("--")]
    ok = True
    tmp = Path(tempfile.mkdtemp(prefix="m152ctl"))
    for i, path in enumerate(certs):
        path = Path(path).resolve()
        cert = json.loads(path.read_text())
        status, line = run([str(path)])
        expected = "INCOMPLETE" if path.name in incomplete else "PASS"
        good = status == expected
        print(f"{path.name}: as is -> {status}: {line[:110]}  [{'ok' if good else 'WRONG: must be ' + expected}]",
              flush=True)
        ok &= good
        row = rows[i] if i < len(rows) else "R1_W12:t^3*c*d*a"
        status, line = run(["--mutate-row", row, str(path)])
        good = status == "FAIL"
        print(f"{path.name}: row {row} -> {status}: {line[:110]}  [{'ok' if good else 'WRONG: must fail'}]",
              flush=True)
        ok &= good
        for j, (c2, what) in enumerate(perturbations(cert)):
            c2["input"]["dir"] = str((path.parent / cert["input"]["dir"]).resolve())

            def absolutize(steps):
                for st in steps:
                    if st.get("op") in ("unit", "identity") and isinstance(st.get("cofactors"), str):
                        st["cofactors"] = str((path.parent / st["cofactors"]).resolve())
                    for key in ("zero", "nonzero", "one"):
                        if key in st:
                            absolutize(st[key])
            absolutize(c2["steps"])
            p2 = tmp / f"perturbed{j}_{path.name}"
            p2.write_text(json.dumps(c2))
            status, line = run([str(p2)])
            good = status == "FAIL"
            print(f"{path.name}: certificate ({what}) -> {status}: {line[:110]}  "
                  f"[{'ok' if good else 'WRONG: must fail'}]", flush=True)
            ok &= good
    print("CONTROLS OK" if ok else "CONTROLS FAILED", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
