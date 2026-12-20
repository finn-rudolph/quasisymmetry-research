"""M299. Which sub-systems of the Laurent conditions at a pole are already contradictory?

usage: polesub.py NA PRIME
Runs msolve (unit-ideal test, -l 44) on several subsets of the coefficient equations.
"""
import sys, time, os
NA, PRIME = int(sys.argv[1]), int(sys.argv[2])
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
    while f.degrees()[ini] > 0:
        f = PL.cred(f * n)
    for _ in range(12):
        h = PL.cred(f * Ei)
        if h.degrees()[iEi] == 0 and f.degrees()[iEi] == 0:
            f = h
        else:
            break
    return f


E = {}
for nm in ("Q2", "C32", "Q3"):
    ser = out[nm]
    for j, x in enumerate(ser.cf):
        if x != 0:
            E[(nm, ser.val + j)] = clean(x)
rel = [g["i"] ** 2 + 1, (g["A"] ** 2 - 1) * Ei - 1, n * ni - 1]
order = [f"a{j}" for j in range(NA, -1, -1)] + ["c30", "c21", "c12", "c03", "I4", "j2", "b20", "b11", "b02", "pp",
                                               "I2", "n", "ni", "A", "Ei", "i"]


def test(name, keys, extra=(), tmo=300):
    polys = [E[k] for k in keys if k in E] + rel + list(extra)
    path = f"scratch/M299/sub_{name}_p{PRIME}.ms"
    info = msolve.write_input(path, polys, PRIME, variables=order)
    run = msolve.run_msolve(path, timeout=tmo, mode="g2", threads=2, linalg=44, max_rss_gb=2.5,
                            executable="/usr/bin/msolve")
    ans = run.answer
    if not ans.ok:
        print(f"{name:28s} NO ANSWER ({ans.reason}); {run.seconds:.1f} s", flush=True)
        return None
    if ans.is_unit:
        print(f"{name:28s} UNIT [1]   ({len(polys)-3} eqs; {run.seconds:.1f} s; sha {info.sha256[:12]})", flush=True)
        return True
    print(f"{name:28s} not unit: basis {len(ans.basis)}, vdim {ans.vdim()}  ({len(polys)-3} eqs; {run.seconds:.1f} s)",
          flush=True)
    return False


Q2all = [("Q2", j) for j in range(-2, NA - 2)]
cfree = [("C32", j) for j in (-6, -5, -4, -3)] + [("Q3", j) for j in (-7, -6, -5, -4, -3)]
test("Q2 only", Q2all)
test("c-free, C32 only", Q2all + [("C32", j) for j in (-6, -5, -4, -3)])
test("c-free, Q3 only", Q2all + [("Q3", j) for j in (-7, -6, -5, -4, -3)])
test("c-free, both", Q2all + cfree)
test("Q2 + all C32", Q2all + [k for k in E if k[0] == "C32"])
test("Q2 + all Q3", Q2all + [k for k in E if k[0] == "Q3"])
test("all", list(E))
vac = [g["pp"], g["I2"], g["I4"]]
test("vacuum: c-free both", Q2all + cfree, extra=vac)
test("vacuum: Q2 + all C32", Q2all + [k for k in E if k[0] == "C32"], extra=vac)
test("vacuum: Q2 + all Q3", Q2all + [k for k in E if k[0] == "Q3"], extra=vac)
