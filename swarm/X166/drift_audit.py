"""Summarize the angular and bounce estimates on all candidate paths."""
import argparse
import sys
import traceback

import numpy as np
from audit import load,relative


METRICS=["E","Ediv","rmsB","trapped","band","scalar","small","wide","action_rms","D","D_action"]


def arr(path,key):
    return np.array([[q[key] for q in z["rings"]] for z in path["rows"]])


def rms(x):
    return np.sqrt(np.mean(x*x,axis=1))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("data",nargs="*",default=["bounce","bounce_fine"])
    args=p.parse_args()
    studies=[load(name) for name in args.data]
    ref=load("decision_fine")
    assert all(len(s)==4 for s in studies)
    table={}
    for b,*trials in zip(ref,*studies,strict=True):
        tag=b["pair"]
        assert all(d["pair"]==tag and d["psi"]==b["psi"] and
                   [q["j"] for q in d["rows"]]==list(range(17)) for d in trials)
        top=trials[-1]
        for d in trials:
            assert np.allclose(arr(d,"t"),np.array([.25,.6,.9])[None,:],atol=1.e-15,rtol=0.)
        D=rms(arr(top,"D"))
        A=rms(arr(top,"action_rms"))
        E=rms(arr(top,"E"))
        obs={k:np.array([q[k] for q in b["rows"]]) for k in ["peak","rms","b_rms"]}
        print("\npath",tag,"best D3",min(D),"runner up fraction",np.sort(D)[1]/min(D)-1.)
        print("D3 reference values",D)
        print("D per-surface minimizers",np.argmin(arr(top,"D"),axis=0))
        sub=rms(arr(top,"contrib"))
        print("D coarse pitch sub-bands minimizers",np.argmin(sub,axis=0))
        print("metric, indices by grid, D/A/E3 ratios, extrema over D, gap, relative change vs last")
        for k in METRICS+list(obs):
            vals=[rms(arr(d,k)) for d in trials] if k in METRICS else [obs[k] for d in trials]
            picks=[int(np.argmin(v)) for v in vals]
            ratios=vals[-1]/D
            selected=[a[picks[-1]]/min(a) for a in [D,A,E]]
            diff=[relative(v,vals[-1]) for v in vals[:-1]]
            gap=np.sort(vals[-1])[1]/np.min(vals[-1])-1
            print(f"{k:12}",picks,*(f"{v:.6g}" for v in [*selected,min(ratios),max(ratios),gap,*diff]))
            table.setdefault(k,[]).append((picks,selected,min(ratios),max(ratios),gap,diff))
    for study in studies:
        print("\ngrid",study[0]["grid"])
        allval=lambda k:np.concatenate([arr(d,k) for d in study])
        for k in ["gap","deriv","guard","off_bound","D","D_diff","action_error","prob_diff","band_diff",
                  "normal","gram_min","gram_max","rank","E_diff","Jerr","specErr","tail","prob","cap_err"]:
            x=allval(k)
            print(k,x.min(),x.max())
        for k in ["trapped","band","scalar","small","wide","band_direct"]:
            x=allval(k)/allval("D")
            print("bounds over D",k,x.min(),x.max(),"below one",np.sum(x<1))
        for k,l in [("scalar","band"),("small","scalar"),("wide","small")]:
            print("max",k,"over",l,(allval(k)/allval(l)).max())
    for study in studies[:-1]:
        print("\nIndividual torus comparisons from",study[0]["grid"])
        for k in METRICS:
            x=np.concatenate([arr(d,k) for d in study])
            y=np.concatenate([arr(d,k) for d in studies[-1]])
            print(k,"max relative",relative(x,y),"maximum abs",np.max(abs(x-y)))
    print("\nSummary of the three-radius selections, or prior peak, rms, b_rms choices.")
    print("metric, picks, max ratio over D, A, E3 best, ratio range to D3, minimum margin, "
          "changes and relative error vs last grid")
    for k,vals in table.items():
        idx,x,lo,hi,gap,delta=map(np.array,zip(*vals,strict=True))
        print(f"{k:12}",idx[:,-1],*(f"{v:.6g}" for v in [*x.max(axis=0),min(lo),max(hi),min(gap)]),
              np.sum(idx[:,:-1]!=idx[:,-1:],axis=0),delta.max(axis=0))
    print("DONE",len(studies),"grids, 68 candidate fields on three tori")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

