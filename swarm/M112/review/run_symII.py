"""M112: rerun the experiment's Singular rank bound for (ii-a) (symII.sing) fail-closed.

symII.sing (sha256 2b27c7cd..., copied from /home/d92/Code/astra-AX/.symII.sing) eliminates 813 pivots of the
(ii-a) matrix A_O over Q(p, g) and checks that every remaining row is zero; compare_symII.py showed that its matrix is
the A_O of the experiment's final generic.py (2396 x 1394, equal up to one global factor). In Singular batch mode a
top-level ERROR does not stop the script (the next line still runs), so the script's own final message proves nothing
by itself: this runs it through qslib.singular.run, which fails on any '?' line, and drops the script's final `quit;`
so that the runner's end marker is reached. Exit 0 only for a clean run that printed the final message.

Usage (repository root on PYTHONPATH): python3 swarm/M112/review/run_symII.py swarm/M112/review/symII.sing [timeout_s]
"""
import hashlib
import sys
from pathlib import Path

from qslib import singular

SHA = "2b27c7cd3f0082d06b01f53c3215c953dc8a155e7afaa325d29f8e88f6b29665"
LAST = '"exact symbolic rank bound verified";quit;'


def main():
    path = Path(sys.argv[1])
    timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 7200
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA:
        print("input sha256 differs from the compared file")
        sys.exit(3)
    text = data.decode().rstrip()
    if not text.endswith(LAST):
        print("unexpected last line")
        sys.exit(3)
    text = text[: -len(LAST)] + '"exact symbolic rank bound verified";'
    r = singular.run(text, timeout=timeout)
    print(r.summary())
    done = r.ok and "exact symbolic rank bound verified" in r.output
    print("RESULT", "rank bound 813 verified (clean run)" if done else f"NOT verified: {r.reason}")
    sys.exit(0 if done else 3)


if __name__ == "__main__":
    main()
