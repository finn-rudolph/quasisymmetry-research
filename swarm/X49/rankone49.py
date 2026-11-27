# Last updated 2026-11-27 12:18 by X49
"""Rank-one charts for the bounded g1-edge."""
import argparse
from functools import reduce
from pathlib import Path

from flint import fmpq_mpoly_ctx
from qslib import singular

from edge49 import model, strip, integrals, P


def geometry(R, M, V, multipliers):
    x,h,s = R.gens()
    d = 3*s*(16*h*h+1)+32*h**3*(h*h+1)
    a = 17*h**3*s+24*h*h*s*s-3*x*h+5*h*s+3*s*s
    assert V[0]/a == R.constant(-1)*17/53248 and V[2]/d == R.constant(-1)*17/26624
    acoef = (h*V[1].derivative("x"))/a.derivative("x")
    quot = h*V[1] - acoef*a
    assert not divmod(quot,d)[1]
    print("h*Vw coefficients in (a,d)",acoef,quot/d)
    print("Gamma_V equations", a, d)
    all_linear = [strip(v) for r in M for v in r if v]
    # Find a small cover by individual normal pivots.
    pivots = sorted(((len(v),i,j,strip(v)) for i,r in enumerate(M) for j,v in enumerate(r) if v),
                    key=lambda p: p[0])
    for label, cs in (("V", V), ("multipliers", multipliers)):
        code = [singular.ring(P,["x","h","s","iv"]), singular.ideal(cs,char=P),
                "ideal J=I,iv*h*s-1; option(redSB); ideal B=std(J);",
                singular.emit("dimension","dim(B)"),singular.emit("length","vdim(B)"),
                singular.emit("basis","string(B)"),
                singular.ideal(all_linear, char=P, name="L"),"ideal Z=std(B,L);",
                singular.emit("rank_zero","string(Z)")]
        for k, (_,i,j,v) in enumerate(pivots[:6]):
            code += [singular.ideal([v],char=P,name=f"L{k}"), f"ideal T{k}=std(B,L{k});",
                     singular.emit(f"p{i}_{j}",f"dim(T{k})"), singular.emit(f"l{i}_{j}",f"vdim(T{k})")]
        answer = singular.run("\n".join(code), cores="4-7", timeout=55, max_rss_gb=2.4)
        print(label, answer.summary(), answer.values if answer.ok else answer.reason,flush=True)
        if not answer.ok:
            raise SystemExit(3)
    code = [singular.ring(0,["x","s","iv","h"],order="lp"),singular.ideal(multipliers),
            "ideal J=I,iv*h*s-1; option(redSB); ideal B=std(J);",
            singular.emit("basis","string(B)"),singular.emit("length","vdim(B)")]
    answer = singular.run("\n".join(code), cores="4-7", timeout=55, max_rss_gb=2.4)
    print("multiplier locus over Q", answer.summary(), answer.values if answer.ok else answer.reason,flush=True)
    if not answer.ok:
        raise SystemExit(3)


def quadratic_system(R, rows, M, i, j):
    """Exact equations cancelling the moving first-order row module."""
    base = ("x","h","s")
    C = fmpq_mpoly_ctx.get(base+("Z","W","G"),ordering="degrevlex")
    zero = R.constant(0)
    k,l = (u for u in range(3) if u != j)
    raw_pairs = [(M[i][j]*r[k]-r[j]*M[i][k],M[i][j]*r[l]-r[j]*M[i][l]) for r in M]
    pair = min((a for a in raw_pairs if any(a)),key=lambda a:sum(map(len,a)))
    divisor = reduce(lambda a,b:a.gcd(b),pair)
    u = tuple(a/divisor for a in pair)
    q = next(e for e in range(2) if u[e])
    lam = [a[q]/u[q] for a in raw_pairs]
    assert all(a[e]==b*u[e] for a,b in zip(raw_pairs,lam) for e in range(2))
    integrals(lam+list(u))
    # Keep rows whose order was at least two, and all pair syzygies for the others.
    lower = {n: r for n,r in enumerate(rows) if r and min(map(sum,r)) >= 2}
    syz = {}
    active = [n for n,r in enumerate(M) if any(r) and n != i]
    for a in active:
        for b in [None]+[b for b in active if b>a]:
            if b is None:
                if lam[a]:
                    continue
                coeff = {a:M[i][j], i:-M[a][j]}
            else:
                if not (lam[a] or lam[b]):
                    continue
                coeff = {a:lam[b]*M[i][j], b:-lam[a]*M[i][j], i:lam[a]*M[b][j]-lam[b]*M[a][j]}
            common = reduce(lambda a,b:a.gcd(b),coeff.values())
            coeff = {n:c/common for n,c in coeff.items()}
            integrals(list(coeff.values()))
            assert all(not sum((c*M[n][v] for n,c in coeff.items()),zero) for v in range(3))
            f = {}
            degrees = {m for n in coeff for m in rows[n] if 2<=sum(m)<=3}
            for m in degrees:
                v = sum((c*rows[n].get(m,zero) for n,c in coeff.items()),zero)
                if v:
                    f[m] = v
            if f:
                syz[a,b] = f
    def low(f):
        d = min(map(sum,f))
        return sum((C.from_dict({tuple(x)+m:b for x,b in p.terms()})
                    for m,p in f.items() if sum(m)==d),C.constant(0))
    equations = [low(f) for f in list(lower.values())+list(syz.values())]
    print("Chart",i,j,"quadratic rows",list(syz),"leading degrees",
          sorted(set(max(sum(m[3:]) for m in p.monoms()) for p in equations)),flush=True)
    normal = C.constant(0)
    for j0,v in enumerate(M[i]):
        extra = tuple(int(j0==e) for e in range(3))
        normal += C.from_dict({tuple(a)+extra:b for a,b in v.terms()})
    return equations+[normal]


def test(R, rows, M, loc, i, j, check_wall=True):
    print("Pivot index", i,j, "term count",len(strip(M[i][j])),flush=True)
    F = quadratic_system(R, rows, M, i,j)
    for normal in ("Z","W","G") if not check_wall else ("wall","Z","W","G"):
        guard = strip(M[i][j])
        if normal == "wall":
            names = ["x","h","s","iv"]
            code = [singular.ring(P,names),singular.ideal(loc+[guard],char=P),
                    "ideal J=I,iv*h*s-1; ideal B=std(J);",
                    singular.emit("dim","dim(B)"),singular.emit("length","vdim(B)")]
        else:
            names = ["x","h","s","iv","jp"] + [n for n in ("Z","W","G") if n!=normal]
            code = [singular.ring(P,names),singular.ideal(loc,char=P),
                    singular.ideal([guard],char=P,name="Pivot"),
                    f"ideal A=I,iv*h*s-1,jp*Pivot[1]-1;",
                    singular.ideal([f.subs({normal:1}) for f in F],char=P,name="Q"),
                    "ideal B=std(A,Q);",singular.emit("dim","dim(B)"),
                    singular.emit("length","vdim(B)"),singular.emit("short","string(B[1])")]
        ans = singular.run("\n".join(code),cores="4-7",timeout=80,max_rss_gb=2.5)
        print(normal,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
        if not ans.ok:
            raise SystemExit(3)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("target",choices=("geometry","V","mult"))
    p.add_argument("--row",type=int,default=7)
    p.add_argument("--col",type=int,default=1)
    a=p.parse_args()
    R,rows,M,V,mul=model()
    if a.target=="geometry":
        geometry(R,M,V,mul)
    else:
        test(R,rows,M,V if a.target=="V" else mul,a.row,a.col)
