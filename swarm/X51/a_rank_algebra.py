# Last updated 2026-11-27 15:28 by X51
"""Test full quadratic rank on the finite regular R=0 projection."""
import argparse
from collections import Counter
from flint import fq_default_ctx, fmpz_mod_poly_ctx, fmpz_mod_ctx, nmod_mpoly_ctx
from a_f2 import geometry,P,LANE
from a_rank_refine import BASIS
from qslib import msolve
from m40_point import rank_K, eval_poly


def main():
    p=argparse.ArgumentParser()
    p.add_argument("normal",type=int,choices=[0,1,2])
    args=p.parse_args()
    a=msolve.read_answer(LANE/"scratch"/BASIS,"g2")
    assert a.ok and not a.is_unit and a.char==P
    r,J,Q,R,labels,v=geometry(P)
    ns=[*a.variables,"iv"]
    orig=msolve.parse_input(",".join(a.variables)+"\n"+str(P)+"\n"+",\n".join(a.basis)+"\n")
    assert orig.report.ok
    ctx=nmod_mpoly_ctx.get(ns,P,"degrevlex")
    given=[ctx.from_dict({m+(0,):c for m,c in f.items()}) for f in orig.polys]
    source=[ctx.gen(ns.index(n)) if n in ns else ctx.constant(0) for n in r.names]
    guard=r.clear(v[args.normal])[0].compose(*source)
    fs=[*given,ctx.gen(len(ns)-1)*guard-1]
    out=LANE/"scratch"/f"FR0_algebra_{args.normal}.ms"
    written=msolve.write_input(out,fs,P,ns)
    print("input",written.sha256,flush=True)
    result=msolve.run_msolve(out,mode="g2",linalg=2,threads=4,timeout=90)
    print(result.summary(),flush=True)
    ans=result.answer
    if not ans.ok or ans.vdim() is None:
        raise SystemExit(3)
    length=ans.vdim()
    print("projected length",length,flush=True)
    if not length:
        return
    run=msolve.run_msolve(out,output_path=out.with_suffix(".solve.out"),
                          mode="solve",param=1,threads=4,timeout=90)
    print(run.summary(),flush=True)
    par=run.answer.parametrization()
    assert par is not None and par.degree==length
    orbits=msolve.galois_orbits(par,check=fs,variables=ns)
    assert sum(o.degree for o in orbits)==par.n_points and all(o.verified for o in orbits)
    print("verified residue points",par.n_points,"orbit degree histogram",dict(Counter(o.degree for o in orbits)),flush=True)
    Rp=fmpz_mod_poly_ctx(fmpz_mod_ctx(P))
    count=Counter()
    for orbit in orbits:
        K=fq_default_ctx(modulus=Rp(list(orbit.factor)))
        vals={name:K(coeff) for name,coeff in orbit.coordinates.items()}
        vals["ih"]=vals["ph"].inverse()
        vals["is"]=vals["ps"].inverse()
        cache={}
        D=[[eval_poly(x,r.names,vals,K,cache) for i,x in enumerate(row) if i!=args.normal]
           for row in J]
        Q0=[eval_poly(x,r.names,vals,K,cache) for x in Q]
        rank=rank_K(D,K)
        augmented=rank_K([row+[q] for row,q in zip(D,Q0)],K)
        count[(rank,augmented)]+=orbit.degree
        if augmented<4:
            print("compatible orbit",orbit.degree,"ranks",rank,augmented,flush=True)
    print("point counts by normal and quadratic rank",dict(count),flush=True)


if __name__=="__main__":
    main()
