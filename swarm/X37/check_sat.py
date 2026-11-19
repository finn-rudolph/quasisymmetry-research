# Last updated 2026-11-18 21:51 by X37
"""Verify that -S reads the last generator as a saturating polynomial at both large primes."""
from pathlib import Path
from qslib.msolve import write_input, run_msolve, parse_polynomial

runs = Path(__file__).resolve().parent/"runs"
for p in (1073741827,2147483629):
    for kind, generators in (("unit",["x","y","x"]),("proper",["x*y","x"])):
        f = runs / f"toy_{kind}_{p}.ms"
        write_input(f,generators,p,["x","y"])
        run = run_msolve(f,timeout=15,mode="g2",threads=4,linalg=2,max_pairs=2000,extra_args=["-S"])
        if kind=="unit":
            assert run.answer.is_unit
        else:
            assert run.answer.ok and run.answer.status=="basis" and len(run.answer.basis)==1
            coefs = parse_polynomial(run.answer.basis[0],run.answer.variables)
            exp = tuple(int(n=="y") for n in run.answer.variables)
            assert {m for m,c in coefs.items() if int(c)%p} == {exp}, coefs
        print(p,kind,run.answer.basis)
