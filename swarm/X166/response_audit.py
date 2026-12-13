"""Decision test for response (7) and cheaper approximations, on finished paths."""
from __future__ import annotations

import argparse
import sys
import traceback

import numpy as np

from audit import load,relative
from drift_audit import arr,rms


BASELINE=["rmsB","E","Ediv","band","wide","action_rms"]
DIAG=["first","half","half_scaled","diag","leading","frozen","lin"]


def summary(args):
    paths=load(args.response)
    bounce=[load(name) for name in args.direct]
    assert len(paths)==4 and all(len(q)==4 for q in bounce)
    grid=paths[0]["grid"]
    print("response",args.response,grid,"vs",args.direct,
          [q[0]["grid"] for q in bounce])
    tables={}
    for path,*trials in zip(paths,*bounce,strict=True):
        tag=path["pair"]
        assert path["anchor"]==0 and path["grid"]==grid
        for d in [path,*trials]:
            assert d["pair"]==tag and d["psi"]==path["psi"] and d["band"]==path["band"]
            assert [v["j"] for v in d["rows"]]==list(range(17))
            assert np.array_equal(arr(d,"t"),arr(path,"t"))
        ref=trials[-1]
        D=arr(ref,"D")
        D3=rms(D)
        E3=rms(arr(ref,"E"))
        best=np.argmin(D3)
        print("\nPath",tag,"band",path["band"],"best D3",best,D3[best],
              "runner-up excess",np.sort(D3)[1]/D3[best]-1.)
        print("E3 minimum",min(E3),"at",np.argmin(E3))
        print("D3",D3)
        print("E3",E3)
        print("rmsB normalization check",relative(arr(path,"rmsB"),arr(ref,"rmsB")))
        print("lin/D3",rms(arr(path,"lin"))/D3)
        print("matched grid, direct-vs-response max relative discrepancies, D and D3")
        for trial in trials:
            point=trial["grid"][-1:-3:-1]
            idx=grid.index(point)
            lin=arr(path,"trials")[:,:,idx]
            print(point,relative(lin,arr(trial,"D")),relative(rms(lin),rms(arr(trial,"D"))))
        print("model, pick, excess D3, excess E3, margin, pair inversions (/136), "
              "per-ring misses (/3), worst per-ring excess, max relative diff D,D3")
        for key in ["D"]+BASELINE+DIAG+[f"lin{q}" for q,_ in grid]+[
                    "ends_"+k for k in path["linear"]]:
            if key.startswith("ends_"):
                v=path["linear"][key[5:]]
                j=v["j"]
                extras=[np.nan]*6
                print(f"{key:18}",j,D3[j]/D3[best]-1,E3[j]/min(E3)-1,"alpha",v["alpha"])
            else:
                if key in DIAG:
                    X=arr(path,key)
                elif key.startswith("lin"):
                    idx=[q for q,_ in grid].index(int(key[3:]))
                    X=arr(path,"trials")[:,:,idx]
                else:
                    X=arr(ref,key)
                X3=rms(X)
                j=np.argmin(X3)
                miss=np.count_nonzero(X.argmin(axis=0)!=D.argmin(axis=0))
                cost=np.max(D[X.argmin(axis=0),np.arange(D.shape[1])]/D.min(axis=0))-1
                pairs=np.count_nonzero((X3[:,None]-X3)*(D3[:,None]-D3)<0)//2
                extras=[np.sort(X3)[1]/X3[j]-1,pairs,miss,cost,relative(X,D),relative(X3,D3)]
                print(f"{key:18}",j,*(f"{x:.9g}" for x in [D3[j]/D3[best]-1,E3[j]/min(E3)-1,*extras]))
            tables.setdefault(key,[]).append([j,D3[j]/D3[best]-1,E3[j]/min(E3)-1,*extras])
    print("\nCombined, min margin in score and totals for pair/per-ring counts, other errors maxima")
    for key,rows in tables.items():
        x=np.array(rows)
        print(f"{key:18}",x[:,0].astype(int),
              *(f"{v:.9g}" for v in [*x[:,1:3].max(axis=0),x[:,3].min(),
                                      *x[:,4:6].sum(axis=0),*x[:,6:].max(axis=0)]))
    for key in ["prob","leading_probability","frozen","diag","leading","lin"]:
        y="prob_direct" if key in ["prob","leading_probability"] else "D"
        val=np.vstack([arr(d,key) for d in paths])/np.vstack([arr(d,y) for d in bounce[-1]])
        print("range of ratios",key,"over",y,val.min(),val.max(),
              "absolute fractional diff quantiles",np.quantile(abs(val-1),[.5,.9,.99,1]))
    for i,point in enumerate(grid[:-1]):
        vals=np.vstack([arr(d,"trials") for d in paths])
        print("lin quadrature changes",point,"vs final",relative(vals[:,:,i],vals[:,:,-1]),
              relative(rms(vals[:,:,i]),rms(vals[:,:,-1])))
    print("DONE 68 candidates, 204 tori on",len(bounce),"direct grids")


if __name__=="__main__":
    try:
        p=argparse.ArgumentParser()
        p.add_argument("direct",nargs="*",default=["bounce","bounce_fine","bounce_check"])
        p.add_argument("--response",default="response")
        summary(p.parse_args())
    except Exception:
        traceback.print_exc()
        sys.exit(3)
