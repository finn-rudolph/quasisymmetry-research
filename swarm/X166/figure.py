"""Plot the two central comparisons using the tracked numeric records."""
import json
import os
from pathlib import Path
import sys
import tempfile
import traceback

import numpy as np
from numpy.polynomial import Polynomial

HERE = Path(__file__).resolve().parent


def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator

    qa=json.loads((HERE/"pilot.json").read_text())
    f=next(d["fine"] for d in qa if d["case"]=="QW")
    p=json.loads((HERE/"decision_fine.json").read_text())
    rows=next(d["rows"] for d in p if d["pair"]=="B")
    if not len(rows)==17:
        raise ValueError("Expected completed selection test")
    dark,blue,red,grey="#1A2D3F","#006B82","#B74317","#546270"
    plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":"#B2C0C9",
                        "text.color":dark,"axes.labelcolor":dark,"xtick.color":grey,"ytick.color":grey,
                        "axes.spines.top":False,"axes.spines.right":False,
                        "lines.linewidth":2.0,"axes.titleweight":"bold","axes.titlesize":12.5,
                        "axes.labelsize":10.5,"axes.titlecolor":dark,"xtick.labelsize":9.5,
                        "ytick.labelsize":9.5,"legend.fontsize":9.0,"legend.frameon":False})
    fig,(a,b)=plt.subplots(1,2,figsize=(11.3,4.45))
    fig.subplots_adjust(left=.073,bottom=.22,right=.966,top=.875,wspace=.3)
    for ax in (a,b):
        ax.grid(axis="y",color="#E2E9EB",lw=.8)
        ax.set_axisbelow(True)
        ax.set_xlim(-.02,1.02)
        ax.tick_params(length=3)
        ax.set_xticks([0,.25,.5,.75,1],["0","0.25","0.5","0.75","1"])
    x=np.array(f["x"])
    use=x<=1.
    y=np.array(f["E"])*1e6
    train=np.isin(x,np.sqrt((np.polynomial.legendre.leggauss(3)[0]+1.)/2.))
    assert sum(train)==3
    t=np.linspace(0.,1.,401)
    powers=t[:,None]**np.arange(6)
    fit=1e6*np.sqrt(np.sum((powers@np.array(f["weighted_gram"]))*powers,axis=1))
    comp=np.maximum(0.,Polynomial.fit(x[train]**2,y[train],2)(t**2))
    a.set_title("QW   |   Predicting the edge rise",loc="left",pad=12)
    a.plot(t,fit,color=blue,label="Disk fit")
    a.plot(t,comp,color=red,ls=(0,(3,2)),label="Scalar fit")
    a.scatter(x[train],y[train],color=dark,s=34,zorder=5,label="Three inputs",marker="D")
    a.scatter(x[use & ~train],y[use & ~train],facecolor="white",edgecolor=dark,s=32,linewidth=1.4,
              zorder=4,label="Held out")
    a.set_ylabel(r"Two-term RMS $E$  ($10^{-6}$)")
    a.set_ylim(0,3.5)
    a.set_xlabel(r"Flux radius  $x = \sqrt{\psi/\psi_c}$",labelpad=5)
    a.legend(loc="upper left",ncol=2,borderaxespad=.5,columnspacing=1)
    a.yaxis.set_major_locator(MultipleLocator(.5))
    b.set_title("Path B   |   Two different best designs",loc="left",pad=12)
    for key,lab,color,m in [("peak","Sampled peak",blue,"o"),("rms","Flux RMS",red,"s")]:
        z=np.array([r["alpha"] for r in rows])
        r=np.array([r[key] for r in rows])
        h=np.argmin(r)
        r/=r[h]
        b.plot(z,r,lw=1.65,ms=3.8,color=color,label=lab,marker=m)
        b.scatter(z[h],1.,color=color,marker=m,s=52,zorder=5)
        b.text(z[h],.924,f"{h}/16",color=color,ha="center",va="top",weight="bold",fontsize=9.2)
    b.legend(loc="upper right")
    b.set_ylim(.78,2.57)
    b.set_yticks([1,1.25,1.5,1.75,2,2.25,2.5])
    b.set_ylabel("Score divided by its grid minimum")
    b.set_xlabel(r"Source mixture  $\alpha$  (W15 to W075)",labelpad=5)
    fig.text(.073,.030,"Vacuum source fields   /   Numerical tests at fixed flux   /   No transport model",
             color=grey,fontsize=9.2)
    fig.savefig(HERE/"selection.png",dpi=160,facecolor="white")
    plt.close(fig)
    print("DONE numerical figure selection.png")


if __name__=="__main__":
    try:
        with tempfile.TemporaryDirectory(dir=HERE) as cfg:
            os.environ["MPLCONFIGDIR"]=cfg
            draw()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

