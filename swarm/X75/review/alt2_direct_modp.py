"""Referee check of X75's alternative-2 certificate without its projection step.

The lane's raw coefficient equations (pole_series.py, confirmed term by term by alt2_rows_compare.py through
relative order 10) with the lane's unit-pivot substitutions (triangular.py: substitutions with constant rational
slopes, an equivalence) are sent directly to msolve mod p, with the guards B != 0 and, in the chart X = 1, either
Z = 0 or Z != 0. This replaces project_pole.py's minors, resultants and gcd by one Groebner basis (a CLAIM mod p,
independent of the projection code).

    swarm/sw run X75 swarm/X75/review/alt2_direct_modp.py [prime]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from jet_ideal import equations  # noqa: E402  (the lane's generator)
from triangular import eliminate  # noqa: E402
from qslib import msolve  # noqa: E402

ROWS = ["C3", "L4_W11", "W", "L4_H03", "L5_H22"]
p = int(sys.argv[1]) if len(sys.argv) > 1 else 65521
out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/tmp")
for order, x, label in [(10, 0, "X=0, beta=1"), (7, 1, "X=1")]:
    e, eq = equations(order, x, ROWS)
    eq = eliminate(e, eq, verbose=False)
    polys = [f for _, f in eq]
    R = e.ring
    names = list(R.names())
    used = sorted({names[i] for f in polys for i, d in enumerate(f.degrees()) if d})
    cases = [("", [])]
    if x == 1:
        g = dict(zip(names, R.gens()))
        cases = [(" Z=0", [g["z0"]]), (" Z!=0", "Zguard")]
    for tag, extra in cases:
        guards = []
        eqs = list(polys)
        if x == 1:
            guards.append(dict(zip(names, R.gens()))["b"])
            if extra == "Zguard":
                guards.append(dict(zip(names, R.gens()))["z0"])
            else:
                eqs += extra
        path = out / f"alt2_direct_x{x}{tag.strip().replace('!', 'n').replace('=', '')}_{p}.ms"
        info = msolve.write_input(str(path), eqs, p, guards=guards)
        run = msolve.run_msolve(info.path, timeout=1200, mode="g2", threads=3)
        ans = run.answer
        verdict = ("NO ANSWER: " + str(ans.reason)) if not ans.ok else ("UNIT" if ans.is_unit else
                                                                        f"not unit, vdim {ans.vdim()}")
        print(label + tag, "variables", info.variables, "equations", len(eqs), "guards", len(guards), "->",
              verdict, run.summary(), flush=True)
