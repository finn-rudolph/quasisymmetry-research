#!/usr/bin/env python3
"""M172 referee: do the 23 stored certificates use the two residual gaps (define_target_probe, divide_key_probe)?

Runs every certificate in swarm/M152/cert and swarm/M155/cert with its own (working-tree) checker and records, per
step list (label), the defines, pivots, monomial divides and closings in order. Reports:
- every `define` whose variable occurs in the root system (root equations, root hypotheses), in a hypothesis key, or
  in a closing target below it;
- every closing `identity` / `exponent_identity` whose target contains a variable defined above it on its path;
- every `divide` by a monomial with a variable that was pivoted or defined above it on its path (the key-based check).
Run (repository root): SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M172 swarm/M172/review/define_scan.py
"""
import contextlib
import importlib.util
import io
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TOK = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")


def checker(lane):
    spec = importlib.util.spec_from_file_location(f"check_{lane}", ROOT / f"swarm/{lane}/check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Checker


def above(l1, i1, l2, i2):
    """event (l1, i1) comes before (l2, i2) on the path to l2"""
    return (l1 == l2 and i1 < i2) or l2.startswith(l1 + "/")


def scan(Base, path):
    ev = []

    class Scan(Base):
        def run_steps(self, steps, eqs, nonzero, label):
            if not hasattr(self, "_orig"):
                used = set()
                for f in list(eqs.values()) + [h for h, _ in nonzero.values()]:
                    used |= {v for v, e in zip(self.vars, f.degrees()) if e > 0}
                self._orig, self._keys = used, set(nonzero)
            for k, st in enumerate(steps):
                op = st["op"]
                if op in ("define", "pivot"):
                    ev.append((label, k, op, st["var"]))
                elif op == "divide" and "by" in st:
                    ev.append((label, k, op, set(TOK.findall(st["by"]))))
                elif op in ("identity", "exponent_identity"):
                    ev.append((label, k, op, set(TOK.findall(st["target"]))))
            return super().run_steps(steps, eqs, nonzero, label)

    chk = Scan(path)
    buf = io.StringIO()
    t0 = time.time()
    with contextlib.redirect_stdout(buf):
        try:
            chk.run()
        except Exception as e:  # report and go on
            print(f"FAIL {type(e).__name__}: {e}")
    verdict = next((l for l in buf.getvalue().splitlines() if l.startswith(("PASS", "FAIL", "INCOMPLETE"))), "-")
    flags = []
    defs = [(l, i, v) for l, i, op, v in ev if op == "define"]
    piv = [(l, i, v) for l, i, op, v in ev if op == "pivot"]
    for l, i, v in defs:
        why = [w for w, s in (("root system", chk._orig), ("hypothesis key", chk._keys)) if v in s]
        why += [f"target at {l2}" for l2, i2, op, t in ev if op.endswith("identity") and above(l, i, l2, i2) and v in t]
        if why:
            flags.append(f"define {v} at {l}#{i}: occurs in {', '.join(why)}")
    for l2, i2, op, t in ev:
        if op.endswith("identity"):
            bad = {v for l, i, v in defs if above(l, i, l2, i2) and v in t}
            if bad:
                flags.append(f"{op} at {l2}: target contains defined {sorted(bad)}")
        if op == "divide":
            bad = {v for l, i, v in defs + piv if above(l, i, l2, i2) and v in t}
            if bad:
                flags.append(f"divide at {l2}#{i2} by pivoted/defined {sorted(bad)}")
    n = {op: sum(1 for e in ev if e[2] == op) for op in ("define", "pivot", "divide", "identity", "exponent_identity")}
    return verdict[:70], n, flags, time.time() - t0


def main():
    for lane in ("M152", "M155"):
        Base = checker(lane)
        for path in sorted((ROOT / f"swarm/{lane}/cert").glob("*.json")):
            verdict, n, flags, secs = scan(Base, path)
            print(f"{lane}/{path.name}: {verdict}; steps {n}; {len(flags)} flags ({secs:.0f} s)", flush=True)
            for f in flags:
                print(f"    {f}", flush=True)


if __name__ == "__main__":
    main()
