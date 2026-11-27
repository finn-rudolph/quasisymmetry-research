# Last updated 2026-11-27 09:29 by X48
"""Test Sigma over the finite EC9 algebra of a parameter line."""
import argparse
from functools import lru_cache

from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx
from qslib import msolve, weights

from i104_solve import CORE, eliminate, equations
from i105_exact import P, SCRATCH


def input_line(line, target):
    ring, rows, p0, kap, z, ec9 = equations()
    eqs, z = eliminate(ring, [*ec9, *rows.values()], p0, kap, z)
    h0,h1,s0,s1 = line
    h,s = ring.v["ph"],ring.v["ps"]
    args = list(ring.ctx.gens())
    args[:2] = [h0+h1*h, s0+s1*h]
    ec = [f.compose(*args) for f in eqs[:len(ec9)] if f]
    cr = [(n,f.compose(*args)) for n,f in zip(rows, eqs[len(ec9):]) if f]
    guards = [(h*s).compose(*args), kap.compose(*args)]
    forbidden = {"e3_1","e4_2","ps","ih","is"}
    for f in ec + guards:
        if f:
            assert not any(d > 0 and n in forbidden for n,d in zip(ring.names, f.degrees()))
    w = msolve.write_input(target, ec, P, ["e3_2","e3_3","e4_4","ph"], guards=guards)
    return ring.names, cr, z.compose(*args), w.sha256


def orbit_residue(orbit, names, pols, zbar):
    if orbit.coordinates is None:
        raise RuntimeError("EC9 parameterization denominator vanishes")
    mod = fmpz_mod_poly_ctx(P)(list(orbit.factor))
    field = fq_default_ctx(modulus=mod)
    polys = fq_default_poly_ctx(field)
    i = names.index("e4_2")
    point = {n:field(f) for n,f in orbit.coordinates.items()}

    @lru_cache(maxsize=None)
    def power(j, d):
        return point[names[j]]**d

    def ev(f):
        coeff = [field(0) for _ in range(f.degrees()[i]+1)]
        for m, a in f.to_dict().items():
            t = field(int(a))
            for j,e in enumerate(m):
                if j != i and e:
                    t *= power(j,e)
            coeff[m[i]] += t
        return polys(coeff)

    gcd = polys.zero()
    used = []
    for n,f in pols:
        q = ev(f)
        gcd = gcd.gcd(q)
        used.append(n)
        if gcd.degree() == 0:
            return 0, used
    z = ev(zbar)
    if not gcd:
        return (None if z else 0), used
    while gcd.degree() > 0:
        common = gcd.gcd(z)
        if common.degree() == 0:
            break
        gcd, r = divmod(gcd, common)
        assert not r
    return gcd.degree(), used


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--line", nargs=4, type=int, default=[3,5,7,11])
    ap.add_argument("--timeout", type=int, default=120)
    args=ap.parse_args()
    name="_".join(map(str,args.line))
    path=SCRATCH/f"i104_finite_{name}.ms"
    names, rows, zbar, sha = input_line(args.line,path)
    print("EC9 input sha",sha,flush=True)
    results = [msolve.run_msolve(path,output_path=path.with_suffix(f".{mode}.out"),
              mode=mode,timeout=args.timeout,linalg=2,threads=4,param=int(mode=="solve"))
              for mode in ("g1","solve")]
    for r in results:
        print(r.summary(),flush=True)
    if any(not r.answer.ok for r in results):
        raise SystemExit(3)
    if results[0].answer.is_unit and results[1].answer.is_unit:
        print("Empty EC9 base",flush=True)
        return
    length = results[0].answer.vdim()
    par = results[1].answer.parametrization()
    if length is None or par is None or par.degree != length or par.n_points != length:
        print("No complete reduced EC9 parametrization",length,par is not None,flush=True)
        raise SystemExit(3)
    parsed,_ = weights.read_input(path)
    orbits = msolve.galois_orbits(par,check=parsed.polys,variables=parsed.variables)
    assert sum(o.degree for o in orbits) == length and all(o.verified for o in orbits)
    # Compute the gcd of Sigma in the free e4_2 variable over each residue field.
    rows.sort(key=lambda t: 0 if t[0] in {"F1","F2","F3","F4"} else 1)
    print("verified EC9 length",length,"orbit degrees",[o.degree for o in orbits],flush=True)
    count=0
    for orbit in orbits:
        m, used = orbit_residue(orbit,names,rows,zbar)
        print("orbit",orbit.degree,"guarded gcd degree",m,"rows used",used,flush=True)
        if m is None:
            print("Positive-dimensional fibre",flush=True)
            return
        count += orbit.degree*m
    print("finite algebra Sigma residue count with gcd multiplicities",count,flush=True)


if __name__ == "__main__":
    main()
