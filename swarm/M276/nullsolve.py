"""M276. Does the complex null conic carry a first pair through the six P5 rows?

Run from the repository root:  swarm/sw run M276 swarm/M276/nullsolve.py
Equations: the coefficients (by power of k) of the six rows on the ansatz of nullconic.py, over Q(j), j^2 = -1.
Unknown constants: n, ni (n*ni = 1), the 15 profiles, al, al3, ga, ga3; z with z*al = 1 forces al != 0.
Stages: P4 (Q2, C32, Q3), then + C43, + C42, + Q4.  For every stage Singular's std basis is computed and its
dimension is printed (-1 means the unit ideal: no solution with al != 0).
Nothing is written to disk.
"""
import sys

sys.path.insert(0, "swarm/M276")
sys.path.insert(0, ".")
import nullconic as N  # noqa: E402
from qslib import singular as S  # noqa: E402

unknown = ["n", "ni"] + N.profiles + N.amps
variables = unknown + ["z"]


def text(f):
    """Singular text of a polynomial of the target ring that is free of k, ki (j is the parameter)."""
    names = N.tnames
    out = []
    for mon, co in zip(f.monoms(), f.coeffs()):
        assert mon[names.index("k")] == 0 and mon[names.index("ki")] == 0
        vs = "*".join(s if e == 1 else "%s^%d" % (s, e) for s, e in zip(names, mon) if e)
        c = "(%d/%d)" % (co.p, co.q)
        out.append(c + ("*" + vs if vs else ""))
    return "+".join(out) if out else "0"


eqs = {}
for s in ("Q2", "C32", "Q3", "C43", "C42", "Q4"):
    f = N.tred(N.rows[s].compose(*N.images))
    eqs[s] = [g for g in N.by_power(f).values() if g != 0]
    print("row", s, "equations", len(eqs[s]))

script = "ring r = (0,j), (%s), dp; minpoly = j^2+1; short = 0;\n" % ",".join(variables)
script += "ideal I0 = n*ni-1, z*al-1;\n"
stages = [("P4", ["Q2", "C32", "Q3"]), ("P4+C43", ["C43"]), ("P4+C43+C42", ["C42"]), ("P5", ["Q4"])]
prev = "I0"
for i, (label, rs) in enumerate(stages):
    gens = [text(g) for s in rs for g in eqs[s]]
    script += "ideal A%d = %s;\n" % (i, ",\n".join(gens))
    script += "ideal G%d = std(%s + A%d);\n" % (i, prev, i)
    script += S.emit("dim%d" % i, "dim(G%d)" % i)
    script += S.emit("size%d" % i, "size(G%d)" % i)
    script += S.emit("basis%d" % i, "G%d" % i)
    prev = "G%d" % i

r = S.run(script, timeout=780, max_rss_gb=1.5, cores="12-15")
print("singular ok:", r.ok, "| reason:", r.reason, "| seconds: %.1f" % r.seconds, "| peak rss kB:", r.peak_rss_kb)
vals = r.values if r.ok else r.raw_values
for i, (label, rs) in enumerate(stages):
    for key in ("dim%d" % i, "size%d" % i):
        if key in vals:
            print("STAGE", label, key, "=", vals[key])
    key = "basis%d" % i
    if key in vals:
        b = vals[key]
        print("STAGE", label, "basis (%d characters):" % len(b))
        print(b if len(b) < 6000 else b[:6000] + " ...[cut]")
