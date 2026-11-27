# Last updated 2026-11-27 12:26 by X49
"""Earlier level probes for the raw (h,s) corner."""
from itertools import combinations
from flint import fmpq
from qslib import singular

from raw49 import load_raw,P


def level(name):
    return int(name[1]) if name.startswith("k") else 0


def rowlevel(names,r):
    return max((level(n) for n,d in zip(names,r.degrees()) if d),default=0)


def stage4(g, rows):
    ns = list(g)
    w,u = "k4v4","k4v0"
    block = [i for i,r in enumerate(rows) if rowlevel(ns,r)==4]
    ix = [(i,[rows[i].derivative(w),rows[i].derivative(u)/g["s"]]) for i in block]
    for z in (0,fmpq(1,8)):
        res = [(i,[c.subs({"h":0,"s":0,"k3v3":z}) for c in r]) for i,r in ix]
        good = [(i,j,a*d-b*c) for (i,(a,b)),(j,(c,d)) in combinations(res,2) if a*d-b*c]
        print("level 4, z =",z,"short minors",good[:4],flush=True)
    print("level-4 columns absent", [j for j in ("k4v1","k4v2") if not any(rows[i].derivative(j) for i in block)])


def first_pole(ctx, g, rows, lev, depth):
    # h=s*h; k_lev v0=u/s (represented by the original k_lev v0 symbol).
    names = list(g)
    ih,is_,iu = (names.index(n) for n in ("h","s",f"k{lev}v0"))
    F = []
    for r in rows:
        if rowlevel(names,r)>depth:
            continue
        valuation = min(m[ih]+m[is_]-m[iu] for m in r.monoms())
        d = {}
        for m,c in r.terms():
            if m[ih]+m[is_]-m[iu] != valuation:
                continue
            e = list(m)
            e[is_] = 0
            d[tuple(e)] = c
        F.append(ctx.from_dict(d))
    ns = [n for n in names if n!="s" and level(n)<=depth]+["ig"]
    sc = [singular.ring(P,ns),singular.ideal(F,char=P),
          f"ideal J=I,ig*g1*k{lev}v0-1; option(redSB); ideal B=std(J);",
          singular.emit("dimension","dim(B)"),singular.emit("size","size(B)"),
          singular.emit("u","string(eliminate(B,h))")]
    ans = singular.run("\n".join(sc[:-1]),timeout=30,cores="4-7",max_rss_gb=2.4)
    print("first pole level",lev,"depth",depth,"rows",len(F),"guard u*g1",
          ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)


def block_ranks(ctx, g, rows):
    from symbol49 import pivot_block
    names = list(g)
    for lev in range(4,8):
        cols = [n for n in names if level(n)==lev]
        B = []
        for r in rows:
            if rowlevel(names,r)!=lev:
                continue
            d = [r.derivative(n) for n in cols]
            assert all(not f.derivative(n) for n in cols for f in d)
            d[0] /= g["s"]
            B.append(d)
        for z in (0,fmpq(1,8)):
            M = [[d.subs({"h":0,"s":0,"k3v3":z}) for d in r] for r in B]
            active = {n for c,n in enumerate(cols) if any(r[c] for r in M)}
            free, reduced, pivots = pivot_block(M,cols,g)
            zero = [n for j,n in enumerate(free) if not any(r[j] for r in reduced)]
            print("level",lev,"z",z,"active",[n for n in cols if n in active],
                  "unit pivots",pivots,"remaining",free,"residue zero cols",zero,flush=True)


if __name__ == "__main__":
    C,G,F=load_raw()
    stage4(G,F)
    block_ranks(C,G,F)
    for depth in (4,5):
        first_pole(C,G,F,4,depth)
