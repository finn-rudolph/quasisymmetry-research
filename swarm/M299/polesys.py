"""M299. The Laurent conditions at a pole of w as a polynomial system; unit-ideal test with msolve.

usage: polesys.py NA PRIME [vac] [timeout]
Unknowns: i (i^2=-1), A, Ei=1/(A^2-1), n, ni, I2, b20 b11 b02 pp, c30 c21 c12 c03 I4 j2, a0..aNA.
Equations: all Laurent coefficients of Q2, C32, Q3 that the truncation knows.
'vac': add pp = I2 = I4 = 0.
"""
import sys, time, os
sys.argv_saved = list(sys.argv)
NA = int(sys.argv[1])
PRIME = int(sys.argv[2])
VAC = "vac" in sys.argv[3:]
TMO = next((int(x) for x in sys.argv[3:] if x.isdigit()), 600)
sys.argv = [sys.argv[0], str(NA)]
sys.path.insert(0, "swarm/M299")
import pole as PL
from qslib import msolve

out = PL.main()
cr, g = PL.cr, PL.g
Ei, n, ni = PL.Ei, PL.n, PL.ni
iEi, ini = PL.CN.index("Ei"), PL.CN.index("ni")


def clean(f):
    f = PL.cred(f)
    # clear ni
    while f.degrees()[ini] > 0:
        f = PL.cred(f * n)
    # divide by powers of (A^2-1) where exact
    for _ in range(12):
        h = PL.cred(f * Ei)
        if h.degrees()[iEi] == 0 and f.degrees()[iEi] == 0:
            f = h
        else:
            break
    return f


eqs, labels = [], []
for nm in ("Q2", "C32", "Q3"):
    ser = out[nm]
    for j, x in enumerate(ser.cf):
        if x == 0:
            continue
        f = clean(x)
        eqs.append(f)
        labels.append(f"{nm}[l^{ser.val+j}]")
        dg = dict(zip(PL.CN, f.degrees()))
        print(f"  {labels[-1]:12s} terms {len(f):6d}  total degree {int(f.total_degree()):3d}  top a: "
              f"{max([int(v[1:]) for v, d in dg.items() if v[0]=='a' and v[1:].isdigit() and d > 0], default=-1)}")
rel = [g["i"] ** 2 + 1, (g["A"] ** 2 - 1) * Ei - 1, n * ni - 1]
extra = [g["pp"], g["I2"], g["I4"]] if VAC else []
polys = eqs + rel + extra
os.makedirs("scratch/M299", exist_ok=True)
tag = f"pole_NA{NA}_p{PRIME}" + ("_vac" if VAC else "")
path = f"scratch/M299/{tag}.ms"
# variable order: a's first (highest first), then constants
order = [f"a{j}" for j in range(NA, -1, -1)] + ["c30", "c21", "c12", "c03", "I4", "j2", "b20", "b11", "b02", "pp",
                                               "I2", "n", "ni", "A", "Ei", "i"]
info = msolve.write_input(path, polys, PRIME, variables=order)
print("input", path, "sha256", info.sha256, "n_polys", info.n_polys, "dropped", info.dropped_variables, flush=True)
t = time.time()
run = msolve.run_msolve(path, timeout=TMO, mode="g2", threads=2, linalg=44, max_rss_gb=2.5, executable="/usr/bin/msolve")
print(run.summary())
ans = run.answer
if not ans.ok:
    print("NO ANSWER:", ans.reason)
    sys.exit(3)
if ans.is_unit:
    print(f"RESULT {tag}: unit ideal [1]  (no formal pole solution mod {PRIME})")
else:
    print(f"RESULT {tag}: NOT unit; basis size {len(ans.basis)}; vdim {ans.vdim()}")
    lm = ans.leading_monomials()
    print("leading monomials:", lm[:60])
    with open(f"scratch/M299/{tag}.basis.txt", "w") as fh:
        for b in ans.basis:
            fh.write(str(b) + "\n")
