# Last updated 2026-11-27 12:28 by X49
"""Binary normal forms on the rational Gamma_V chart."""
from functools import lru_cache, reduce
from math import comb

from flint import nmod_poly, nmod_mpoly_ctx
from qslib import singular, msolve

from edge49 import model, P
from rankone49 import quadratic_system
from pathlib import Path

C = nmod_mpoly_ctx.get(("h","u","v","iv"),P,ordering="degrevlex")
H,U,V,IV = C.gens()
h = nmod_poly([0,1],P)
D = 3*(16*h*h+1)
S = -32*h**3*(h*h+1)
XN = (17*h**3+5*h)*S*D+(24*h*h+3)*S*S
XD = 3*h*D*D
GOOD = h*(h*h+1)*D


@lru_cache(maxsize=None)
def numer(ix,ih,is_,dx,ds):
    return XN**ix*h**ih*S**is_*XD**(dx-ix)*D**(ds-is_)


def retract(poly):
    dx,_,ds = poly.degrees()[:3]
    out = {}
    for (ix,ih,is_,*m), c in poly.terms():
        n = int(c.p)*pow(int(c.q),-1,P)%P
        key = tuple(m)
        out[key] = out.get(key,0) + n*numer(ix,ih,is_,dx,ds)
    out = {m:f for m,f in out.items() if f}
    if not out:
        return {}
    # Strip only confirmed units, including h and 16h²+1 from clearing.
    fac = reduce(lambda a,b:a.gcd(b),out.values())
    while (q:=fac.gcd(GOOD)).degree()>0:
        out = {m:f//q for m,f in out.items()}
        fac //= q
    return out


def eliminate_col(f, normal, j):
    other = [k for k in range(3) if k!=j]
    basis = [tuple(int(a==b) for a in range(3)) for b in range(3)]
    piv,left,right = (normal.get(basis[k],nmod_poly([],P)) for k in (j,*other))
    expo = max(e[j] for e in f)
    out = {}
    for e,p in f.items():
        nj = e[j]
        for k in range(nj+1):
            key = (e[other[0]]+k,e[other[1]]+nj-k)
            term = p*piv**(expo-nj)*(-left)**k*(-right)**(nj-k)*comb(nj,k)
            out[key] = out.get(key,0)+term
    out = {m:f for m,f in out.items() if f}
    if not out:
        return C.constant(0)
    fac = reduce(lambda a,b:a.gcd(b),out.values())
    while (q:=fac.gcd(GOOD*piv)).degree()>0:
        out = {m:f//q for m,f in out.items()}
        fac //= q
    return C.from_dict({(k,i,j,0):int(c) for (i,j),f in out.items()
                        for k,c in enumerate(f.coeffs()) if c})


def into(p):
    return C.from_dict({(j,0,0,0):int(c) for j,c in enumerate(p.coeffs()) if c})


def run(i,j,wall=None, regular=False):
    R,rows,M,_,_=model()
    gs = quadratic_system(R,rows,M,i,j)
    eq = [f for g in gs[:-1] if (f:=retract(g))]
    normal = retract(gs[-1])
    k = tuple(int(c==j) for c in range(3))
    pivot = normal[k]
    fs = [f for eq0 in eq if (f:=eliminate_col(eq0,normal,j))]
    print("Pivot",i,j,"degree",pivot.degree(),"binary forms",[(len(f),f.degrees()) for f in fs], flush=True)
    common = reduce(lambda a,b:a.gcd(b),fs)
    print("Common binary factor", [(str(f)[:500],e) for f,e in common.factor()[1]],flush=True)
    upper = GOOD*pivot
    if regular:
        factors = [f for f,e in common.factor()[1] if f.degrees()[1:] == (0,0,0)]
        fac = nmod_poly([1],P)
        for f in factors:
            coefficients = [0]*(f.degrees()[0]+1)
            for m,c in f.terms():
                coefficients[m[0]]=int(c)
            fac *= nmod_poly(coefficients,P)
        upper *= fac
        fs = [f//reduce(lambda a,b:a*b,factors,C.constant(1)) for f in fs]
        print("Removed common guarded base factors",fac,flush=True)
    else:
        fac = nmod_poly([1],P)
    guard = C.gen(3)*into(upper)-1
    if wall is not None:
        fs += [into(wall)]
    for n in ("u","v"):
        names = ["h","u" if n=="v" else "v","iv"]
        polys = [f.subs({n:1}) for f in fs]+[guard]
        cs = [singular.ring(P,names),singular.ideal(polys,char=P),
              "option(redSB); ideal B=std(I);",
              singular.emit("dim","dim(B)"),singular.emit("size","size(B)"),
              f"ideal E=eliminate(B,{names[1]}*iv);",
              singular.emit("h_projection","string(E[1])"),
              singular.emit("length","vdim(B)"),
              singular.emit("short","string(B[1])")]
        ans = singular.run("\n".join(cs),timeout=45,cores="4-7",max_rss_gb=2.4)
        print(n,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
        if not ans.ok:
            raise SystemExit(3)
        output = Path(f"swarm/X49/scratch/gamma_{i}_{j}_{n}.in")
        ix = [list(C.names()).index(n0) for n0 in names]
        inputs = [{tuple(m[k] for k in ix):int(c) for m,c in f.terms()} for f in polys if f]
        inp = msolve.write_input(output,inputs,P,names,keep_unused=True)
        check = msolve.run_msolve(output,mode="g2",linalg=2,threads=4,timeout=45,max_rss_gb=2.3)
        print("modular F4 control",inp.sha256,check.summary(),flush=True)
        if not check.answer.ok:
            raise SystemExit(3)
        assert check.answer.vdim()==int(ans.values["length"])
    return pivot, fac


if __name__ == "__main__":
    wall, exception = run(7,1,regular=True)
    print("First-pivot wall factors",wall.factor(),flush=True)
    other, _ = run(0,1,wall,regular=True)
    print("Common pivot-wall support",wall.gcd(other),flush=True)
