"""M120 referee: does the weighted truncation change the selected equations at cutoff M = 7 (stage 17)?

M112's trunc_check.py did this at M = 6. verify.equations raises at M = 7 only in its final count check (written for
M <= 6), after Singular has printed every selected coefficient; as lane/sysgen7.py does, the output is captured and
read. The exporter is run twice at a numeric point (b, g, a): as written (cutoff n = 2M + 2 in the weights 2,1,2) and
with the cutoff raised to 100000 (no truncation); the selected coefficients are compared group by group.

Usage: swarm/sw run M120 swarm/M120/review/trunc_check7.py M b g a
"""
import hashlib
import sys
import time
from pathlib import Path

ASTRA = Path(__file__).resolve().parents[2] / "M112" / "astra"
assert hashlib.sha256((ASTRA / "verify.py").read_bytes()).hexdigest().startswith("396f5e05")
sys.path.insert(0, str(ASTRA))
import verify  # noqa: E402

m = int(sys.argv[1])
fixed = {"b": sys.argv[2], "g": sys.argv[3], "a": sys.argv[4]}


def run(untruncated):
    original = verify.singular
    captured = []

    def patched(prog):
        if untruncated:
            assert f"int bound={2 * m + 2};" in prog
            prog = prog.replace(f"int bound={2 * m + 2};", "int bound=100000;")
        lines = original(prog)
        captured.append(lines)
        return lines
    verify.singular = patched
    t0 = time.time()
    try:
        groups = verify.equations(m, fixed)
    except RuntimeError as err:
        if str(err) != "Unexpected compatibility equation count" or m <= 6:
            raise
        groups = {i: [] for i in range(2, m + 1)}
        for line in captured[-1]:
            if line.startswith("EQ "):
                _, grp, expr = line.split(" ", 2)
                groups[int(grp)].append(expr)
    finally:
        verify.singular = original
    return groups, time.time() - t0


a, ta = run(False)
b, tb = run(True)
print(f"m = {m}, (b, g, a) = ({sys.argv[2]}, {sys.argv[3]}, {sys.argv[4]}): truncated {ta:.1f} s, untruncated {tb:.1f} s")
print("equations per group", [len(a[i]) for i in sorted(a)], [len(b[i]) for i in sorted(b)])
same = sum(x == y for i in a for x, y in zip(a[i], b.get(i, [])))
total = sum(len(a[i]) for i in a)
print(f"RESULT: {same} of {total} selected coefficients identical with and without truncation"
      + (" (ALL)" if same == total and [len(a[i]) for i in a] == [len(b[i]) for i in b] else ""))
