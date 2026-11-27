# Last updated 2026-11-27 12:34 by X48
"""Locate the rational K0 charts and exceptional pivots on D=0."""
from functools import reduce
import argparse
import pickle

from qslib import msolve,weights
from i105_exact import FREE,P,Laurent,SCRATCH
from i105_geometry import shape
from i105_order2 import load_normal,normalized_direction
from i105_rank_divisor import curve_charts,strip
from i105_walls import descend_sign


def finite_orbits(ring,branch,label,equations,base):
    jb=ring.names.index("e5_1")
    assert all(not f or not f.degrees()[jb] for f in equations)
    path=SCRATCH/f"i105_K0_curve_{branch}_{label}_finite.ms"
    msolve.write_input(path,equations,P,["ph","e6_4"],guards=[base])
    parsed,_=weights.read_input(path)
    r=msolve.run_msolve(path,timeout=30,threads=4,mode="solve",linalg=2,param=1)
    print("finite",branch,label,r.summary(),flush=True)
    if r.answer.is_unit:
        return []
    assert r.answer.ok and r.answer.dimension==0
    par=r.answer.parametrization()
    assert par
    orbits=msolve.galois_orbits(par,check=parsed.polys,variables=parsed.variables)
    print("geometric points",par.n_points,"orbit degrees",[r.degree for r in orbits],flush=True)
    return [(x.factor,x.coordinates) for x in orbits]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--finite",action="store_true")
    args=parser.parse_args()
    ring=Laurent(FREE,P)
    R,n=normalized_direction()
    R=ring.reduce(R)
    n=list(map(ring.reduce,n))
    *_,cols,_,_,_=load_normal(ring)
    ja,jb,jc=map(ring.names.index,FREE)
    finite={}
    for branch,(factor,on_chart,base) in enumerate(curve_charts(ring,R)):
        t=[on_chart(n[j]) for j in cols]
        common=reduce(lambda a,b:a.gcd(b),t)
        target=[jb,jc][branch]
        den=common.derivative(target)
        assert common.degrees()[target]==1
        ra=on_chart(R.derivative(ja))
        print("branch",branch,"R component",factor,flush=True)
        print("K0 gcd",shape(common),flush=True)
        print("affine pivot factors",[(shape(d),k) for d,k in den.factor()[1]],flush=True)
        print("R_a factors",[(shape(d),k) for d,k in ra.factor()[1]],flush=True)
        print("quotient tangent factors",[[(shape(d),k) for d,k in (v/common).factor()[1]]
                                         for v in t],flush=True)
        if args.finite:
            at=list(ring.ctx.gens())
            at[jb]=ring.zero
            if branch==0:
                finite[branch,"pivot"]=finite_orbits(ring,branch,"pivot",[den,common.compose(*at)],base)
            else:
                finite[branch,"derivative"]=finite_orbits(ring,branch,"derivative",[ra,common],base)
                finite[branch,"extra"]=finite_orbits(ring,branch,"extra",[v/common for v in t],base)
            continue
        guard=ring.v["ph"]*descend_sign(base,ring)
        for label,fs in [("extra",[v/common for v in t]),("pivot",[common,strip(den,base)])]:
            rows=[descend_sign(f,ring) for f in fs]
            path=SCRATCH/f"i105_K0_curve_{branch}_{label}.ms"
            w=msolve.write_input(path,rows,P,["ph",*FREE[1:]],guards=[guard])
            ans=msolve.run_msolve(path,timeout=30,threads=4,mode="g2",linalg=2)
            print(label,w.sha256,ans.summary(),flush=True)
            if ans.answer.ok:
                print("length",ans.answer.vdim(),"leading",ans.answer.leading_monomials()[:16],flush=True)
    if args.finite:
        with (SCRATCH/"i105_k0_curve_finite.pkl").open("wb") as f:
            pickle.dump(finite,f)


if __name__=="__main__":
    main()
