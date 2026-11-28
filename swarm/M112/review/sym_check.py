"""M112: the experiment's selected equations (M = 6, s0 = 0) on the symmetric family of PROOF.md Sec. 7.

For s0 = 0 the jets with u = K = e_y + (y + c z, -x, -c x) exist at every stage (PROOF.md Sec. 7; K is a Killing
field, S_K = 0, div K = 0, and K chi = 1 has a harmonic sigma-odd solution with arbitrary b_k). Their data are
r_k = i_k = t_{k,l} = 0 for k >= 2 and b_k arbitrary. Every necessary equation must vanish there. This runs the
experiment's `equations(6, ...)` (copy in swarm/M112/astra/verify.py) at a numeric (b, g), a = 0, and substitutes
r_k = i_k = t_{k,l} = 0, keeping every b_k symbolic.

Usage: swarm/sw run M112 swarm/M112/review/sym_check.py b g [a]
(a third argument a != 0 is the control: off s0 = 0 the same substitution must leave nonzero equations.)
"""
import importlib.util
import re
import sys
from pathlib import Path

import sympy

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("astra_verify", HERE.parent / "astra" / "verify.py")
astra = importlib.util.module_from_spec(spec)
spec.loader.exec_module(astra)


def main():
    b, g = sys.argv[1], sys.argv[2]
    a = sys.argv[3] if len(sys.argv) > 3 else "0"
    groups = astra.equations(6, dict(b=b, g=g, a=a))
    total, zero, kept = 0, 0, set()
    for d, eqs in groups.items():
        for e in eqs:
            names = set(re.findall(r"\b[a-z]\w*", e))
            sub = {sympy.Symbol(n): 0 for n in names if re.fullmatch(r"(r\d+|i\d+|t\d+j\d+)", n)}
            kept |= {n for n in names if re.fullmatch(r"b\d+", n)}
            val = sympy.expand(sympy.sympify(e.replace("^", "**")).subs(sub))
            total += 1
            zero += val == 0
            print(f"  group {d}: {'0' if val == 0 else 'NONZERO: ' + str(val)[:200]}")
    print(f"(b, g) = ({b}, {g}), a = {a}: {zero} of {total} equations vanish on the family; "
          f"b_k left symbolic: {sorted(kept, key=lambda s: int(s[1:]))}")
    print("RESULT", "PASS" if zero == total else "FAIL")
    sys.exit(0 if zero == total else 3)


if __name__ == "__main__":
    main()
