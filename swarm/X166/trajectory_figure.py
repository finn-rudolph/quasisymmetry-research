"""Draw only the completed trajectory measurements, with no fits."""
from __future__ import annotations
import os
from pathlib import Path
import sys
import tempfile
import traceback

import numpy as np
from audit import load

HERE=Path(__file__).resolve().parent
INK,SLATE,TEAL,CLAY,GOLD="#142c3e","#486474","#007570","#ba411e","#956300"
LINES={"joint":("Joint baseline",SLATE,"s",(0,(3,1.6))),
       "tip":("32-bounce tip",CLAY,"o","-"),
       "tipcap":("Capped tip",GOLD,"^",(0,(1,1.2))),
       "range":("Capped range",TEAL,"D","-")}


def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator,MultipleLocator
    from matplotlib.lines import Line2D
    plt.rcParams.update({"font.family":"DejaVu Sans","text.color":INK,"axes.edgecolor":"#A3B8C1",
                         "axes.labelcolor":INK,"xtick.color":SLATE,"ytick.color":SLATE,
                         "axes.spines.top":False,"axes.spines.right":False,"axes.titlesize":13,
                         "axes.titleweight":"bold","axes.titlecolor":INK,"axes.labelsize":10.2,
                         "xtick.labelsize":9.5,"ytick.labelsize":9.5,"legend.fontsize":10.1})
    fig,panel=plt.subplots(2,2,figsize=(10.6,7.1))
    fig.subplots_adjust(left=.089,bottom=.125,right=.968,top=.837,wspace=.212,hspace=.35)
    fig.text(.089,.949,"The choice of bounce count changes the ranking",size=16,weight="bold")
    proxies=[Line2D([],[],color=c,marker=m,ls=ls,lw=1.9,ms=5.2,label=l) for l,c,m,ls in LINES.values()]
    fig.legend(handles=proxies,loc="upper left",bbox_to_anchor=(.08,.924),ncol=4,
               columnspacing=2.,frameon=False,borderaxespad=0.)
    for j,case in enumerate(load("orbit_fine")):
        a,b=panel[:,j]
        a.set_title(case["key"],loc="left",pad=5.)
        for ax in (a,b):
            ax.grid(axis="y",lw=.8,color="#DDE6E8")
            ax.set_axisbelow(True)
            ax.tick_params(length=3)
        curves={row["score"]:row["tracks"][0] for row in case["rows"]}
        def series(key,tag):
            return np.array([item[tag] for item in curves[key]["results"]])
        counts=series("joint","k")
        if not np.array_equal(counts,[1,4,8,16,32]) or not case["fine"]:
            raise ValueError("Unexpected horizon or resolution")
        norm=series("joint","all_tip")
        for name,(label,color,m,ls) in LINES.items():
            t=curves[name]
            if t["start_s"]!=.5 or t["factor"]!=1 or t["turns"]!=32 or t["npitch"]!=96:
                raise ValueError("Wrong trajectory data")
            a.plot(counts,series(name,"all_tip")/norm,ls=ls,marker=m,color=color,ms=5.1,lw=1.9)
            q=np.array(t["q"])
            h=np.array(t["results"][-1]["all_by_q"])
            if abs(np.sqrt(np.mean(h*h))/series(name,"all_tip")[-1]-1.)>1.e-10:
                raise ValueError("Inconsistent averages")
            # Omit capped tip on this dense panel for legibility.
            if name!="tipcap":
                b.plot(q,h*1.e3,color=color,lw=1.7,ls=ls)
        a.set_xscale("log",base=2)
        a.set_xticks(counts,[str(v) for v in counts])
        a.set_ylim(.57,1.64)
        a.yaxis.set_major_locator(MultipleLocator(.2))
        a.set_xlabel("Full bounces included")
        b.set_xlim(.09,.91)
        b.set_xticks([.10,.30,.50,.70,.90])
        b.set_xlabel("Fractional turning strength")
        b.set_ylim(bottom=0.)
        b.yaxis.set_major_locator(MaxNLocator(nbins=6))
        if j==0:
            a.set_ylabel("All-tip RMS / joint RMS")
            b.set_ylabel(r"32-bounce RMS in $s$  ($10^{-3}$)")
        print(case["key"],"ratios",[(key,np.round(series(key,"all_tip")/norm,4).tolist())
                                    for key in LINES])
    fig.text(.089,.036,"Vacuum orbit model   /   Launch at s = 0.50   /   Lower is better   /   "
                        "Bottom row shows three choices and uses separate vertical scales.",
             color=SLATE,size=9.0)
    fig.savefig(HERE/"trajectories.png",facecolor="white",dpi=165)
    plt.close(fig)
    print("DONE")


if __name__=="__main__":
    try:
        with tempfile.TemporaryDirectory(dir=HERE) as cfg:
            os.environ["MPLCONFIGDIR"]=cfg
            draw()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
