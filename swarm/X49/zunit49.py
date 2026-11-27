# Last updated 2026-11-27 12:22 by X49
"""Restore the omitted affine x equations to the z-unit g=0 face."""
import argparse
from flint import fmpq_mpoly_ctx
from qslib import msolve, singular

from edge49 import CORE,P
from edgeforms import build


def main():
    p = argparse.ArgumentParser()
    p.add_argument("answer")
    p.add_argument("--h", type=int)
    p.add_argument("--projection",action="store_true")
    p.add_argument("--f4", action="store_true")
    p.add_argument("--timeout",type=int,default=160)
    a = p.parse_args()
    G = msolve.read_answer(a.answer,mode="g2")
    assert G.ok and G.char==P and list(G.variables)==["Y","z","h","s","iv"]
    projected = []
    for f in G.basis:
        terms = msolve.parse_polynomial(f,G.variables)
        assert all(not(y%4 or z%2 or iv%4) for y,z,h,s,iv in terms)
        projected.append({(y//4,z//2,h,s,iv//4):c for (y,z,h,s,iv),c in terms.items()})
    print("Contracted Kummer basis length",len(projected),flush=True)
    variables = ("x","Y","z","h","s","iv")
    C = fmpq_mpoly_ctx.get(variables,ordering="degrevlex")
    _,C0,rows = build(CORE)
    w_index = 2
    scale = rows[7].subs({"g":0}).derivative("w").derivative("w")/2
    assert scale == 3*C0.gen(3)**4*C0.gen(4), scale
    eq = []
    for r in rows:
        f = r.subs({"g":0})
        d = f.degrees()[w_index]
        poly = {}
        for (x,z,w,h,s,g),coefficient in f.terms():
            assert not g
            m = (x,w,z,h+4*(d-w),s+d-w,0)
            poly[m] = coefficient*3**(d-w)
        eq.append(C.from_dict(poly))
    base = [C.from_dict({(0,)+m:int(c) for m,c in f.items()}) for f in projected]
    iv = C.gen(5)
    base.append(iv*C.gen(2)*C.gen(3)*C.gen(4)-1)
    if a.h is not None:
        base = [f.subs({"h":a.h}) for f in base]
        eq = [f.subs({"h":a.h}) for f in eq]
        variables = tuple(n for n in variables if n != "h")
    if a.f4:
        from pathlib import Path
        indices = [list(C.names()).index(n) for n in variables]
        weights = dict(zip(C.names(), (4,4,2,1,1,4)))
        polys = [{tuple(m[k]*weights[n] for k,n in zip(indices,variables)):int(c.p)*pow(int(c.q),-1,P)%P
                  for m,c in f.terms()} for f in base+eq if f]
        name = Path("swarm/X49/scratch/ZUNIT-full.ms")
        info = msolve.write_input(name,polys,P,variables,keep_unused=True)
        ans = msolve.run_msolve(name,mode="g2",linalg=2,threads=4,timeout=a.timeout,max_rss_gb=2.6,max_pairs=300)
        print("ZUNIT-full",info.sha256,ans.summary(),flush=True)
        if not ans.answer.ok:
            raise SystemExit(3)
        if ans.answer.is_unit:
            return
        print("nonunit basis count",len(ans.answer.basis),flush=True)
        return
    cs = [singular.ring(P,variables),singular.ideal(base,char=P,name="Pj"),
          "option(redSB); ideal B=std(Pj);", singular.emit("baseDim","dim(B)"),
          singular.emit("baseSize","size(B)")]
    if a.projection:
        cs += ["ideal J=eliminate(B,Y*z*iv); ideal K=std(J);",
               singular.emit("projection","string(K)")]
    else:
        cs += [singular.ideal(eq,char=P), "ideal R=reduce(I,B);",
               singular.emit("rowLengths","size(R)"),
               "ideal J=std(B,R);",singular.emit("dimension","dim(J)"),
               singular.emit("length","vdim(J)"),singular.emit("size","size(J)"),
               singular.emit("unit","reduce(1,J)==0")]
    ans = singular.run("\n".join(cs),timeout=a.timeout,cores="4-7",max_rss_gb=2.5)
    print(ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)


if __name__ == "__main__":
    main()
