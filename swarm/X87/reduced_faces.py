"""Use the level-three trace equation before taking faces of level four.

Take R=p+J*t large and q=p-J*t small, with p=P/nu,t=T/nu.
F=qR. Q2 has constant separant in the dimensionless second derivative of F.
The signed convention is x=s+J/k^2 with x=-sigma.
"""
import argparse
import json
from functools import cache

import sympy as sp
from flint import fmpq

from boozer import AxisRing, Geometry, PROFILES, Sources
from euler_rows import SCRATCH

DORDER = 6


def derive():
    r = AxisRing(["ki","ni","Ri","J","k","nu","s","F0","F1","F2"]
                 +[f"R{n}" for n in range(DORDER+1)])
    g = r.g
    k,ki,n,ni,J,s,G,G1,G2,R,Ri = (g[t] for t in ("k","ki","nu","ni","J","s","F0","F1","F2","R0","Ri"))
    r.k,r.ki,r.nu,r.ni = k,ki,n,ni
    r.rules = [k*ki-1,n*ni-1,R*Ri-1,J**2+1]
    r.last_jets.append(f"R{DORDER}")
    q = G*Ri
    x = s+J*ki**2
    ell = (R+q)/2-x
    r.sigma = -x
    r.tau = r.red(g["I2"]+n*(J*(q-R)/2-ki**2))
    r.derivatives.update(k=n*k*ell,ki=-n*ki*ell,s=n*(1+s**2+2*J*ki**2*q),
                         F0=n*G1,F1=n*G2,Ri=-n*Ri**2*g["R1"])
    r.derivatives.update({f"R{j}":n*g[f"R{j+1}"] for j in range(DORDER)})
    field = Geometry(r,Sources(r))
    field.first()
    Q = field.level(2)["Q2"]
    lead = Q.derivative(r.idx["F2"])
    assert lead == fmpq(4,3)*n**4,lead
    rest = r.red(Q-lead*G2)
    assert rest.degrees()[r.idx["F2"]] <= 0
    r.derivatives["F1"] = r.red(-fmpq(3,4)*ni**3*rest)
    field = Geometry(r,Sources(r))
    assert field.level(2)["Q2"] == 0
    rows = field.level(3)
    rows["Xi"] = r.red(rows["Q3"]+2*x*r.D(rows["C32"]))
    rows["W"] = r.red(rows["Xi"]-2*n*s*R*rows["C32"])
    rows["Wp"] = r.red(rows["W"]-2*n*s*q*rows["C32"])
    assert rows["C32"].derivative(r.idx["R3"]) == r.red(J*Ri*n**5*G)
    multiplier = r.red(-J*R*ni**5*rows["Xi"].derivative(r.idx["R3"]))
    rows["H"] = r.red(G*rows["Xi"]-multiplier*rows["C32"])
    assert rows["H"].derivative(r.idx["R3"]) == 0
    print("Q2 separant",lead,"terms after solving",len(r.derivatives["F1"]),flush=True)
    for name,p in rows.items():
        print(name,len(p),"terms, highest R jet",max(j for j in range(DORDER+1) if p.degrees()[r.idx[f"R{j}"]]>0),flush=True)
        assert p.degrees()[r.idx["F2"]] <= 0
    return r,{"Q2":Q,**rows}


def store_rows(cut=False):
    r,rows = derive()
    sums = {}
    # Keys store (k power, s power, R power, F power, l power); the latter counts each dot.
    # Each remaining term stores its R/F jet pattern and its coefficient in the scalar profiles.
    for nm,p in rows.items():
        if cut:
            sub = [r.g[s] if s != "b11" else -r.g["J"]*r.g["I2"]**2/3 for s in r.names]
            p = r.red(p.compose(*sub))
        blocks = {}
        for m,val in p.to_dict().items():
            rshape = tuple(int(m[r.idx[f"R{j}"]]) for j in range(1,DORDER+1))
            fshape = (int(m[r.idx["F1"]]),int(m[r.idx["F2"]]))
            height = (m[r.idx["k"]]-m[r.idx["ki"]],m[r.idx["s"]],
                      m[r.idx["R0"]]-m[r.idx["Ri"]]+sum(rshape),m[r.idx["F0"]]+sum(fshape),
                      sum((j+1)*v for j,v in enumerate(rshape))+fshape[0]+2*fshape[1])
            coeff = [str(val)]
            for sym in ["nu","ni","J"]+PROFILES:
                d = m[r.idx[sym]]
                if d:
                    coeff.append(sym if d==1 else f"{sym}**{d}")
            key = " ".join(map(str,height))
            blocks.setdefault(key,[]).append([rshape,fshape,"*".join(coeff)])
        sums[nm] = blocks
    path = SCRATCH/("reduced_3_cut.json" if cut else "reduced_3.json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(sums,sort_keys=True,separators=(",",":")))
    print("reduced weights written",path.stat().st_size,flush=True)


@cache
def data(cut=False):
    src = json.loads((SCRATCH/("reduced_3_cut.json" if cut else "reduced_3.json")).read_text())
    return {nm:{tuple(map(int,key.split())):p for key,p in blocks.items()} for nm,blocks in src.items()}


def reduced_face(nm,side,weights,exps,amps,absent=(),cut=False):
    """Weights choose the face, symbolic exponents and amplitudes evaluate its nominal coefficient."""
    C = data(cut)[nm]
    C = {w:ls for w,ls in C.items() if not any(w[j+1] for j in absent)}
    if not C:
        return (),sp.S.Zero
    def measure(w):
        return w[0]+sum(t*h for t,h in zip(weights,w[1:]))
    bound = (min if side=="zero" else max)(map(measure,C))
    top = [w for w in C if measure(w)==bound]
    _,t,v,b = exps
    Rjet = [sp.prod(t+j*b for j in range(n+1)) for n in range(DORDER)]
    Fjet = [v,v*(v+b)]
    total = 0
    for w in top:
        pref = sp.prod(y**d for y,d in zip(amps,w[1:]))
        for rs,fs,cs in C[w]:
            coeff = sp.sympify(cs,locals={"ni":1/sp.Symbol("nu")})
            total += pref*coeff*sp.prod(y**j for y,j in zip(Rjet,rs))*sp.prod(y**j for y,j in zip(Fjet,fs))
    return tuple(sorted(top)),sp.factor(total)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cut",action="store_true")
    opts=parser.parse_args()
    store_rows(opts.cut)
