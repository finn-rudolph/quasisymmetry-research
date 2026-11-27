# Last updated 2026-11-27 13:01 by X48
"""Verify and factor the finite support of the full K0QF pencil test."""
from qslib import msolve
from i105_exact import P,SCRATCH


def main():
    log=(SCRATCH/"i105_K0Q_algebra_full.txt").read_text().splitlines()
    assert log[log.index("full compatibility length")+1]=="16"
    rows=log[log.index("BEGIN COMPATIBLE BASIS")+1:log.index("END COMPATIBLE BASIS")]
    variables=("hh","zg0","ph","ps","e3_1","e5_1")
    path=SCRATCH/"i105_K0Q_centres.ms"
    w=msolve.write_input(path,rows,P,variables)
    parsed=msolve.parse_input(path.read_text())
    print("input sha256",w.sha256,flush=True)
    result=msolve.run_msolve(path,timeout=45,threads=4,linalg=2,mode="solve",param=1)
    print(result.summary(),flush=True)
    assert result.answer.ok and result.answer.dimension==0
    p=result.answer.parametrization()
    assert p
    orbits=msolve.galois_orbits(p,check=parsed.polys,variables=parsed.variables)
    print("geometric points",p.n_points,"parametrization degree",p.degree,flush=True)
    for o in orbits:
        print("orbit",o.degree,"factor",o.factor,"coordinates",o.coordinates,flush=True)


if __name__=="__main__":
    main()
