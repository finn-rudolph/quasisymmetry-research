"""M276. How the constants that are new at P5 enter the three P5 rows (exact; rows from X162/cartesian.py).

Run from the repository root:  swarm/sw run M276 swarm/M276/p5profiles.py
New at P5: the quartic strength profiles e40 e31 e22 e13 e04 and pp2 (I4 is already in C32).
For each P5 row and each such constant the terms that contain it are printed.
Also printed: the same for the cubic-pair-free combinations
    Ea = D C43 - n C42          (the row derivative D is taken from cartesian.py)
of the rows, if cartesian.py exposes its derivation; otherwise only the rows.
Nothing is written to disk.
"""
import sys

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

R = C.ring
rows = C.raw(top=4, plateau=True)
new = "e40 e31 e22 e13 e04 pp2 I4".split()
for s in ("C43", "C42", "Q4"):
    f = rows[s]
    for v in new:
        i = C.names.index(v)
        part = {m: co for m, co in zip(f.monoms(), f.coeffs()) if m[i]}
        txt = str(R.from_dict(part)) if part else "0"
        print("row", s, "terms with", v, "(%d):" % len(part), txt if len(txt) < 1500 else txt[:1500] + " ...")
    print()
print("derivation available in cartesian.py:", [n for n in dir(C) if n in ("D", "Dl", "deriv", "ddl", "dl")])
