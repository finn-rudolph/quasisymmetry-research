# Last updated 2026-11-27 13:12 by X48
"""Verify and factor the finite support of the full K0QF pencil test."""
from flint import fmpz_mod_poly_ctx,fq_default_ctx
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
        field=fq_default_ctx(modulus=fmpz_mod_poly_ctx(P)(list(o.factor)))
        h,S,A,t=[field(o.coordinates[n]) for n in ("hh","ps","e3_1","e5_1")]
        B=570186000*S**3+1897878000*S*S+2727332040*S+1451502720
        C=136078380*S**3+439558308*S*S+604578258*S+276260373
        assert h*h==-1 and A==2*S-4*S*S
        assert 90*S**4+319*S**3+494*S*S+318*S+72==0
        assert 581479216*t*t-B*t+C==0
        assert S*(S+2)*t!=0
        assert 360*S**3+957*S*S+988*S+318!=0
        assert 1162958432*t-B!=0
    print("exact section equations, unit guards and simple roots verified at all orbits",flush=True)


if __name__=="__main__":
    main()
