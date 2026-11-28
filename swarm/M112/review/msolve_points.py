"""M112: msolve cross-check of the experiment's point systems mod two primes (CLAIM-level corroboration).

The reduced polynomials of PROOF.md Sec. 4 (the experiment's verify.point_polynomials, copy in swarm/M112/astra/)
at (b, g, a) = (1, 1, 1) for (i) and (1, 1, 0) for (ii-a). (i): the ideal must be the unit ideal. (ii-a): with the
Rabinowitsch target r2 (resp. t2j1) the ideal must be the unit ideal (r2, t2j1 vanish at every solution, which is
what (ii-a) asserts about jets). msolve master, -l 44 (a unit answer is sound), primes 65521 and 65519.

Usage: swarm/sw run M112 swarm/M112/review/msolve_points.py OUTDIR
"""
import sys
from pathlib import Path

import sympy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "astra"))
import verify  # noqa: E402  (the experiment's code, copy)

from qslib import msolve  # noqa: E402


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    ok = True
    for case, targets in (("i", [None]), ("ii-a", ["r2", "t2j1"])):
        polys, variables = verify.point_polynomials(case)
        syms = sympy.symbols(variables)
        exprs = [sympy.sympify(p.replace("^", "**"), locals=dict(zip(variables, syms))) for p in polys]
        for target in targets:
            for p in (65521, 65519):
                path = out / f"point_{case}_{target or 'unit'}_{p}.ms"
                opts = {} if target is None else {"target": syms[variables.index(target)]}
                info = msolve.write_input(path, exprs, p, variables=list(variables), **opts)
                r = msolve.run_msolve(path, timeout=1800, mode="g2", linalg=44, threads=2, cores="12-15")
                unit = r.answer.is_unit if r.answer.ok else None
                ok &= unit is True
                print(f"point {case}, target {target or '(none)'}, p = {p}: {len(exprs)} polynomials, input sha256 "
                      f"{info.sha256[:16]}; {r.summary()}; unit ideal: {unit}", flush=True)
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
