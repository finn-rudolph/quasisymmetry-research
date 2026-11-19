# Last updated 2026-11-18 21:57 by X37
"""Compare F4SAT with known unit and proper saturations; print discrepancies."""
from pathlib import Path
from qslib.msolve import write_input, run_msolve, parse_polynomial

runs = Path(__file__).resolve().parent/"runs"
examples = [
    ("lineardup", ["x","y"], "x", "unit"),
    ("nondup", ["x^2","y"], "x", "unit"),
    ("proper", ["x*y"], "x", "y"),
    ("two", ["x^2-x","y"], "x", "point"),
]
for p in (1073741827,2147483629):
    for label, eqs, guard, expected in examples:
        f = runs / f"toy_{label}_{p}.ms"
        write_input(f,eqs+[guard],p,["x","y"])
        run = run_msolve(f,timeout=15,mode="g2",threads=4,linalg=2,max_pairs=2000,extra_args=["-S"])
        basis = run.answer.basis
        polys = [parse_polynomial(poly,run.answer.variables) for poly in basis]
        terms = [{m:int(c)%p for m,c in poly.items() if int(c)%p} for poly in polys]
        if expected == "unit":
            ok = run.answer.ok and run.answer.is_unit
        elif expected == "y":
            ok = terms == [{(0,1):1}]
        else:
            ok = {(0,1):1} in terms and {(1,0):1,(0,0):p-1} in terms and len(terms)==2
        print(p, label, expected, run.returncode, run.answer.status, basis, "OK" if ok else "MISMATCH", flush=True)
