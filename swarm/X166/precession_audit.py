"""Audit direct angles, estimates and choices at two or more resolutions."""
from __future__ import annotations

import argparse
import sys
import traceback

import numpy as np
from audit import load


def key(c,r):
    return c["key"],r["budget"],r["score"]


def get(files):
    results={}
    for path in files:
        for case in load(path):
            for row in case["rows"]:
                k=key(case,row)
                if k in results:
                    raise ValueError(f"Repeated proposal {k}")
                results[k]=dict(row,grid=case["grid"],ref=case["mesh"]["ref"],
                                edge=case["edge"],fine=case["fine"])
    return results


def stats(data):
    print("grids",sorted(set((r["grid"],r["fine"]) for r in data.values())))
    print("coverage",len(data),"fields",sum(len(r["rings"]) for r in data.values()),"surfaces")
    for label in sorted({k for k,l,m in data}):
        rings=[(row,d) for (k,l,m),row in data.items() if k==label for d in row["rings"]]
        def report(tag,fun):
            vals=np.array([fun(r,d) for r,d in rings])
            if not np.all(np.isfinite(vals)):
                raise ValueError("Nonfinite "+tag)
            print(tag,"range",min(vals),max(vals),"median",np.median(vals))
        print("\n",label)
        for tag in ["root","minroot","maxroot","closest","width","maxwidth","root_err",
                    "diff_slope","rel_driver","rel_slope","D_mismatch","angle_err","Jerr",
                    "weightErr","tail","gap","deriv","parity"]:
            report(tag,lambda r,d:d[tag])
        for tag in ["alt","estimate","angular_grid_estimate"]:
            report(tag+" rel diff from G2",lambda r,d:abs(d[tag]/d["G2"]-1.))
        report("root displacement",lambda r,d:max(abs(d["minroot"]-d["root"]),
                                                     abs(d["maxroot"]-d["root"])))
        for tag in ["G2","G1"]:
            for factor in [2,1]:
                n=sorted(set(r["ref"]//factor for r,d in rings))
                report(f"{tag} Gauss {n} rel err",lambda r,d:abs(d[f'{tag}_{r["ref"]//factor}']/d[tag]-1.))
    ref={}
    for case in load("redesign_eval_fine"):
        tag=case["key"]
        for r in [case["origin"],*case["rows"]]:
            ref[tag,r.get("budget",0.),r.get("score","origin")]=r
    comparisons=[]
    for key,r in data.items():
        if key not in ref:
            continue
        nodes=ref[key]["held"]["rings"]
        for ring in r["rings"]:
            a=next((v for v in nodes if abs(v["s"]-ring["s"])<1.e-8),None)
            if a is None:
                continue
            comparisons.append([abs(ring[j]/a[k]-1.) for j,k in
                                [("D","wide"),("middle","D"),("P","prob"),("E","E")]])
    if comparisons:
        print("max rel changes from original steps in Dwide Dmid P E",np.max(comparisons,axis=0))


def compare(a,b):
    keys=sorted(a.keys()&b.keys())
    if not keys:
        raise ValueError("No matched fields")
    print("matched fields",len(keys))
    for tag in ["G2","G1","estimate","D","middle","P","E","strength"]:
        errs=[]
        agg=[]
        for k in keys:
            r,s=a[k],b[k]
            x=[d["s"] for d in r["rings"]]
            y=[d["s"] for d in s["rings"]]
            for i,j in enumerate(x):
                match=next((idx for idx,t in enumerate(y) if abs(t-j)<1.e-9),None)
                if match is not None:
                    errs.append(abs(r["rings"][i][tag]/s["rings"][match][tag]-1.))
            if len(x)==len(y) and np.allclose(x,y,rtol=1.e-12,atol=1.e-12):
                agg.append(abs(r["scores"][tag]/s["scores"][tag]-1.))
        print(tag,"max rel diff",max(errs),"max aggregate rel diff",max(agg,default=None))


def decisions(data):
    values=["G2","estimate","G1","E","middle","D","strength"]
    for label in sorted({k for k,l,m in data}):
        def col(x):
            return np.array([x["scores"][k] for k in values])
        origin=data.get((label,0.,"origin"))
        base=col(origin) if origin else np.ones(len(values))
        print("\n",label,"origin" if origin else "raw values"," ".join(values))
        print(" ".join(f"{x:.9g}" for x in base))
        for lim in [.5,2.]:
            group={m:v for (k,l,m),v in data.items() if k==label and lim==l}
            if not group:
                continue
            rows=list(group)
            xs=np.array([col(x) for x in group.values()])
            for name,x in zip(rows,xs,strict=True):
                print(f"{lim:3.1f} {name:10}",*(f"{t:.8g}" for t in x/base),"R/G2",
                      f"{x[1]/x[0]:.8g}")
            print("best",lim,dict(zip(values,[rows[j] for j in np.argmin(xs,axis=0)],strict=True)))
            print("selection excess in G2",dict(zip(values,
                  [round(float(t),7) for t in xs[np.argmin(xs,axis=0),0]/min(xs[:,0])-1],strict=True)))
            for p,q in [("response","E"),("joint","E"),("root","joint"),
                        ("capped","joint"),("capped","E"),("capped","response"),
                        ("tip","joint"),("tipcap","joint"),("range","joint")]:
                if p in group and q in group:
                    print(p,"over",q,lim,*(f"{v:.8g}" for v in col(group[p])/col(group[q])))
            if len(group)>1:
                ranks=[]
                for i in range(1,len(values)):
                    a=np.triu_indices(len(xs),1)
                    rev=((xs[a[0],0]-xs[a[1],0])*(xs[a[0],i]-xs[a[1],i])<0)
                    ranks.append(int(rev.sum()))
                print("inversions vs G2 in",len(a[0]),"pairs",dict(zip(values[1:],ranks,strict=True)))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("fine",nargs="+")
    p.add_argument("--base",nargs="+")
    p.add_argument("--restore",action="store_true")
    p.add_argument("--origin")
    p.add_argument("--old",nargs="+")
    args=p.parse_args()
    data=get(args.fine)
    if not args.restore:
        stats(data)
    else:
        # Restored fields do not have the same physical design changes.
        print("Post-restoration comparisons only")
        rings=[v for r in data.values() for v in r["rings"]]
        print("withheld surfaces",len(rings))
        for tag in ("Jerr","weightErr","parity","tail","root_err","D_mismatch"):
            print(tag,"max",max(abs(x[tag]) for x in rings))
        print("squared angle fractional sensitivity to lift",
              max(abs(x["alt"]/x["G2"]-1) for x in rings))
        for label in sorted({k for k,l,m in data}):
            f=lambda d: np.array([r["params"] for k,r in d.items() if k[0]==label])
            orig=get([args.origin])[label,0.,"origin"]
            print(label,"params max abs",np.max(abs(f(data)-orig["params"]),axis=0))
        if args.old:
            old=get(args.old)
            compare(old,data)
    if args.base:
        print("\nRESOLUTION")
        first=get(args.base)
        compare(first,data)
    if args.origin:
        for k,r in get([args.origin]).items():
            if k[1]==0.:
                data[k]=r
    print("\nRESULTS")
    decisions(data)
    print("DONE")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

