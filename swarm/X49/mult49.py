# Last updated 2026-11-27 12:22 by X49
"""Finite normal rank-one fibre for the cross-product multiplier locus."""
from functools import lru_cache

from flint import nmod_poly, nmod_mpoly_ctx
from qslib import singular, msolve

from edge49 import model,P
from rankone49 import quadratic_system

h = nmod_poly([0,1],P)
H = (10752*h**8-3040*h**6-1952*h**4-331*h**2-21)*pow(10752,-1,P)
X = (31456*h**7-6736*h**5-5765*h**3-1323*h)*pow(720,-1,P)
S = (2688*h**7-928*h**5-460*h**3-84*h)*pow(45,-1,P)


@lru_cache(maxsize=None)
def evaluate(a,b,c):
    return (pow(X,a,H)*pow(h,b,H)*pow(S,c,H))%H


def run():
    R,rows,M,V,mults = model()
    C = nmod_mpoly_ctx.get(("h","Z","W","G"),P,ordering="degrevlex")
    def convert(f):
        coeffs = {}
        for (a,b,c,*m),q in f.terms():
            val = int(q.p)*pow(int(q.q),-1,P)%P
            m = tuple(m) or (0,0,0)
            coeffs[m] = (coeffs.get(m,0)+val*evaluate(a,b,c))%H
        return C.from_dict({(j,)+m:int(c) for m,f in coeffs.items()
                            for j,c in enumerate(f.coeffs()) if c})
    assert all(not convert(f) for f in mults)
    assert H.gcd(H.derivative()).degree()==0
    print("residue degree-eight ring; factors",H.factor(),flush=True)
    F = [k for f in quadratic_system(R,rows,M,0,1) if (k:=convert(f))]
    print("active forms",len(F),flush=True)
    equation = C.from_dict({(j,0,0,0):int(c) for j,c in enumerate(H.coeffs()) if c})
    for n in ("Z","W","G"):
        names = tuple(k for k in C.names() if k!=n)
        eqs = [f.subs({n:1}) for f in F]+[equation]
        sc = [singular.ring(P,names),singular.ideal(eqs,char=P),
              "option(redSB); ideal B=std(I);",
              singular.emit("dim","dim(B)"),singular.emit("size","size(B)"),
              singular.emit("length","vdim(B)"),
              singular.emit("projection",f"string(eliminate(B,{'*'.join(names[1:])}))")]
        ans = singular.run("\n".join(sc),timeout=30,cores="4-7",max_rss_gb=2.5)
        print(n,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
        if not ans.ok:
            raise SystemExit(3)
        if ans.values["dim"] == "-1":
            k = list(C.names()).index(n)
            inputs = [{m[:k]+m[k+1:]:int(c) for m,c in f.terms()} for f in eqs if f]
            path = f"swarm/X49/scratch/mult_{n}.ms"
            data = msolve.write_input(path,inputs,P,names,keep_unused=True)
            ans = msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=30,max_rss_gb=2.3)
            print("modular F4 control",data.sha256,ans.summary(),flush=True)
            if not ans.answer.ok or not ans.answer.is_unit:
                raise SystemExit(3)


if __name__ == "__main__":
    run()
