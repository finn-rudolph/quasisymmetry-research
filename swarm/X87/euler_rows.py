"""Supports and Puiseux leading coefficients from the direct, undivided rows.

With E=k d/dk, D_s=nu*l*E. In the eliminated chart x=-sigma and l=k'/nu k
are free. In the spin chart z=(tau-I2)/nu is free, x is differentiated by
Riccati. For a bounded leading-face calculation Euler jets are taken before
any specialization, so identically vanishing nominal coefficients are kept.
"""
import argparse
import json
from pathlib import Path

from flint import fmpq_mpoly_ctx

from boozer import AxisRing, Geometry, PROFILES, Sources

SCRATCH = Path(__file__).with_name("scratch")


def euler_ring(chart,mmax,complex_frame=False):
    top = 3*mmax + 2
    shifted = chart.startswith("shift-")
    eliminated = chart.endswith("eliminated")
    names = ["ki","ni","k","nu"]+(["J"] if shifted or complex_frame else [])
    families = ["x","l"] if eliminated else ["l","z"]
    jets = {s:[f"{s}{j}" for j in range(top+1)] for s in families}
    if not eliminated:
        names += ["x0"]
    for terms in jets.values():
        names += terms
    r = AxisRing(names)
    r.last_jets += [terms[-1] for terms in jets.values()]
    k,ki,n,ni = (r.g[s] for s in ("k","ki","nu","ni"))
    r.k,r.ki,r.nu,r.ni = k,ki,n,ni
    x,l,I2 = (r.g[s] for s in ("x0","l0","I2"))
    r.sigma = -x
    r.rules = [k*ki-1,n*ni-1]
    r.derivatives.update(k=n*l*k,ki=-n*l*ki)
    for terms in jets.values():
        r.derivatives.update({s:n*l*r.g[t] for s,t in zip(terms,terms[1:])})
    if complex_frame and not shifted:
        r.rules.append(r.g["J"]**2+1)
    if shifted:
        J = r.g["J"]
        r.rules.append(J**2+1)
        r.sigma = -(x+J*ki**2)
        if eliminated:
            q = -J*k*k*(l*r.g["x1"]-1-x*x)/2
        else:
            q = r.g["z0"]
            r.derivatives["x0"] = n*(1+x*x+2*J*ki**2*q)
        r.tau = r.red(I2+n*J*(q-l-x))
    elif eliminated:
        r.tau = r.red(I2+n*k**2*(l*r.g["x1"]-1-x**2-ki**4)/2)
    else:
        z = r.g["z0"]
        r.tau = I2+n*z
        r.derivatives["x0"] = n*(1+x*x+ki**4+2*z*ki**2)
    return r,jets


def collect_rows(r,jets,rows,label):
    pars = ["nu","ni"]+(["J"] if "J" in r.idx else [])+PROFILES
    names = ["a","b","c"]+pars
    co = fmpq_mpoly_ctx.get(names)
    ix = {nm:i for i,nm in enumerate(names)}
    # The exponents of jet families record the prefactor X^dx L^dl Z^dz.
    # Each additional Euler derivative merely multiplies the leading coefficient by a,b,c.
    summaries = {s:[(r.idx[nm],j) for j,nm in enumerate(jets.get(s,[s+"0"])) if nm in r.idx]
                 for s in ("x","l","z")}
    out = {}
    for group in rows:
        for nm,p in group.items():
            groups = {}
            for mon,value in p.to_dict().items():
                weight = [mon[r.idx["k"]]-mon[r.idx["ki"]]]
                cp = [0]*len(names)
                for var,ex in zip(("x","l","z"),("a","b","c")):
                    js = summaries[var]
                    weight.append(sum(mon[j] for j,o in js))
                    cp[ix[ex]] = sum(mon[j]*o for j,o in js)
                for par in pars:
                    cp[ix[par]] = mon[r.idx[par]]
                blk = groups.setdefault(tuple(weight),{})
                key = tuple(cp)
                blk[key] = blk.get(key,0)+value
            out[nm] = {" ".join(map(str,w)):str(co.from_dict(v)) for w,v in groups.items()}
            print(label,nm,"raw terms",len(p),"nominal support points",len(groups),flush=True)
    path = SCRATCH/(label+".json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out,sort_keys=True,separators=(",",":")))
    print("scratch output",path.name,path.stat().st_size,"bytes",flush=True)


def build(chart,mmax):
    r,jets = euler_ring(chart,mmax)
    field = Geometry(r,Sources(r))
    field.first()
    collect_rows(r,jets,(field.level(m) for m in range(2,mmax+1)),f"{chart}_{mmax}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chart",choices=["eliminated","spin","shift-eliminated","shift-spin"])
    parser.add_argument("order",type=int)
    args = parser.parse_args()
    build(args.chart,args.order)
