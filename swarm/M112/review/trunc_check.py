"""M112: does the experiment's weighted truncation change the selected equations?

Runs the experiment's own `equations(m, fixed)` (copy in swarm/M112/astra/verify.py) twice at a numeric parameter
point: as written (weights 2,1,2 on x,y,z, cutoff n = 2m + 2) and with the cutoff raised to 100000 (no truncation),
and compares the selected coefficients of Delta P group by group.

Usage: swarm/sw run M112 swarm/M112/review/trunc_check.py m b g a
"""
import importlib.util
import sys
import time
from pathlib import Path

import sympy

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("astra_verify", HERE.parent / "astra" / "verify.py")
astra = importlib.util.module_from_spec(spec)
spec.loader.exec_module(astra)


def run(m, fixed, untruncated):
    original = astra.singular
    if untruncated:
        astra.singular = lambda prog: original(prog.replace(f"int bound={2 * m + 2};", "int bound=100000;"))
    try:
        t0 = time.time()
        out = astra.equations(m, fixed)
        return out, time.time() - t0
    finally:
        astra.singular = original


def main():
    m = int(sys.argv[1])
    fixed = dict(b=sys.argv[2], g=sys.argv[3], a=sys.argv[4])
    trunc, t1 = run(m, fixed, False)
    full, t2 = run(m, fixed, True)
    print(f"m = {m}, (b, g, a) = ({fixed['b']}, {fixed['g']}, {fixed['a']}): truncated {t1:.1f} s, "
          f"untruncated {t2:.1f} s", flush=True)
    same = True
    for d in trunc:
        for i, (p, q) in enumerate(zip(trunc[d], full[d])):
            eq = p == q or sympy.expand(sympy.sympify(p.replace("^", "**")) - sympy.sympify(q.replace("^", "**"))) == 0
            same &= eq
            print(f"  group {d} equation {i + 1}: {'identical' if eq else 'DIFFERENT'} ({len(p)} characters)")
    print("RESULT", "PASS" if same else "FAIL", flush=True)
    sys.exit(0 if same else 3)


if __name__ == "__main__":
    main()
