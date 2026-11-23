"""Last updated 2026-11-23 18:12 by M84 (Claude Opus 5.5)

Run the pitfall table of qslib/tests/msolve_cases.py (PITFALLS: what msolve 0.11.0 does with inputs the linter
rejects) with several msolve binaries and print, per case and binary, what happens:
  refused  : no answer (exit status != 0, crash, timeout or empty output);
  misread  : an answer that differs from the answer for the system meant (the canonical input of the same case);
  correct  : an answer equal to the answer for the system meant.
For the cases whose 0.11.0 behaviour is "none" (no answer), the canonical input is still run, so "correct" there
means the binary now reads the bad text as meant.

Usage (from the repository root; qslib and sympy importable):
  python swarm/M84/pitfalls_master.py <msolve binary> [<msolve binary> ...]
"""
import os
import sys
import tempfile

import sympy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "qslib", "tests"))
from msolve_cases import PITFALLS  # noqa: E402
from qslib import msolve as M  # noqa: E402


def lead(mon):
    return (sum(mon), tuple(-e for e in reversed(mon)))


def normal(terms, p):
    lc = terms[max(terms, key=lead)]
    if p:
        inv = pow(int(lc) % p, -1, p)
        return frozenset((m, int(c) * inv % p) for m, c in terms.items())
    return frozenset((m, c / lc if c % lc else c // lc) for m, c in ((m, M.Fraction(c)) for m, c in terms.items()))


def key(a):
    return a.status, a.char, a.variables, frozenset(normal(M.parse_polynomial(g, a.variables), a.char) for g in a.basis)


def main(bins):
    print("case | 0.11.0 table | " + " | ".join(bins))
    for name, text, variables, intended, behaviour in PITFALLS:
        row = []
        with tempfile.TemporaryDirectory() as d:
            bad = os.path.join(d, "bad.ms")
            with open(bad, "w") as f:
                f.write(text)
            char = int(next(ln for ln in text.split("\n") if ln.strip().isdigit()))
            good = None
            if intended:
                try:
                    good = M.write_input(os.path.join(d, "good.ms"), [sympy.sympify(s) for s in intended], char,
                                         variables.split(","), keep_unused=True).path
                except ValueError:  # e.g. a characteristic >= 2^31, which the writer refuses
                    good = None
            for b in bins:
                r = M.run_msolve(bad, timeout=3, lint=False, executable=b)
                if not r.answer.ok:
                    row.append("refused (rc %s%s)" % (r.returncode, ", timeout" if r.timed_out else ""))
                    continue
                if good is None:
                    row.append("answer %s %s" % (r.answer.status, ",".join(r.answer.basis)[:60]))
                    continue
                g = M.run_msolve(good, timeout=20, executable=b)
                if not g.answer.ok:
                    row.append("canonical input failed")
                    continue
                row.append("correct" if key(r.answer) == key(g.answer) else "misread (%s)" % r.answer.status)
        print("%s | %s | %s" % (name, behaviour, " | ".join(row)), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
