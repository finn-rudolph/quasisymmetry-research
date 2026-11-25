"""Referee of M91 (swarm/M91/REVIEW.md, verdict 7): msolve -S (F4SAT) on K44's toys, master (the default build) and
0.11.0 (/usr/bin/msolve), at the 31-bit primes and at 65521.  Run from the repository root:
    swarm/sw run M91 swarm/M91/review/k44_master.py            (a few seconds; output review/k44_master.txt)"""
import os
import tempfile

from qslib import msolve as M

D = tempfile.mkdtemp(prefix="m91_k44_")
CASES = {"(xy; x)": ("x,y", ["x*y", "x"]), "(x^2-x, y; x)": ("x,y", ["x^2-x", "y", "x"]),
         "(xy-x, xz-2x; x)": ("x,y,z", ["x*y-x", "x*z-2*x", "x"])}
for p in (1073741827, 2147483629, 65521):
    for i, (name, (v, pol)) in enumerate(CASES.items()):
        path = os.path.join(D, "s%d_%d.ms" % (i, p))
        with open(path, "w") as fh:
            fh.write(v + "\n%d\n" % p + ",\n".join(pol) + "\n")
        for exe in (None, "/usr/bin/msolve"):
            r = M.run_msolve(path, path + ".%s.out" % ("m" if exe is None else "r"), timeout=20, mode="g2",
                             extra_args=["-S"], lint=False, executable=exe)
            a = r.answer
            print("p=%d %-18s %-10s rc=%s %s" % (p, name, r.version, r.returncode,
                                                 list(a.basis) if a.ok else "NO ANSWER (%s)" % a.reason))
