"""Draw the numerical four-period example from both sides of the join.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot.py
Use --fresh to also regenerate the spectral approximation.
"""
import argparse
import os
import time

from example import L, LAST, ROOT, SCRATCH, LEVELS, Example, digest
os.environ.setdefault("MPLCONFIGDIR", str(SCRATCH/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from leaves import SurfaceSamples
from render import Shell, cutaway


INK = '#163044'
SOFT = '#516775'
GRID = '#dfe6ea'
CORE = '#007f82'
JOIN = '#3e536e'
EXT = ['#eaa465','#de7830','#aa391d']
INNER = [-L*8/9, -L*5/9, -L*2/9]
OUT = [.006, .014, LAST]


def style():
    plt.rcParams.update({
        'font.family':'DejaVu Sans', 'font.size':10, 'axes.titlesize':11,
        'axes.labelsize':10.2, 'axes.labelcolor':INK, 'axes.titlecolor':INK,
        'axes.edgecolor':'#9dafbb', 'axes.linewidth':.62,
        'xtick.color':SOFT, 'ytick.color':SOFT,
        'xtick.labelsize':9, 'ytick.labelsize':9,
        'xtick.major.size':3,'ytick.major.size':3,
        'xtick.major.width':.6,'ytick.major.width':.6,
        'mathtext.fontset':'dejavusans', 'text.color':INK,
        'pdf.fonttype':42, 'svg.fonttype':'none',
        'lines.solid_capstyle':'round',
        'savefig.facecolor':'white', 'figure.facecolor':'white'
    })


def header(fig,x,y,letter,text):
    fig.text(x,y,letter,fontsize=12,weight='bold',color=INK,va='baseline')
    fig.text(x+.023,y,text,fontsize=12,weight='normal',color=INK,va='baseline')


def draw(level, fresh, dpi, output):
    start = time.monotonic()
    style()
    src = Example(level, force=fresh)
    data = SurfaceSamples(src, 48)
    labels = INNER+[0.]+OUT
    shells = {s:Shell(data,s) for s in labels}
    del data
    print(f"Sampled {len(labels)} flux tori. Rendering at true scale.", flush=True)
    view = cutaway(shells[LAST],shells[0.],shells[INNER[1]],width=2200 if dpi>120 else 1400)
    fig = plt.figure(figsize=(11.8,7.65))
    header(fig,.048,.946,'a','Nested flux surfaces')
    header(fig,.563,.946,'b','Outboard midplane displacement')
    image_ax = fig.add_axes([.022,.515,.515,.414])
    image_ax.imshow(view,interpolation='lanczos')
    image_ax.set_axis_off()
    fig.text(.28,.50,'White curves follow individual field lines.',fontsize=9.4,
             ha='center',color=SOFT)
    waves = fig.add_axes([.61,.579,.352,.30])
    degrees = np.linspace(0,360,361)
    phi = np.deg2rad(degrees)
    waves.set_axisbelow(True)
    waves.grid(color=GRID,linewidth=.7)
    waves.axhline(0,color=JOIN,lw=1.2,dashes=(3,2))
    handles = []
    for s, color in zip(OUT, EXT):
        r = shells[s].midplane(phi)
        value = 1000*(r-r[:-1].mean())
        print(f"s={s:.4f} outboard radius [{r.min():.10f}, {r.max():.10f}], "
              f"span {np.ptp(r):.9f}", flush=True)
        wave, = waves.plot(degrees,value,lw=1.7,color=color)
        handles.append(wave)
    waves.set_xlim(0,360)
    waves.set_ylim(-3.85,3.85)
    waves.set_xticks(np.arange(0,361,90))
    waves.set_yticks([-3,0,3])
    waves.set_ylabel(r'$10^3(\rho-\langle\rho\rangle_\phi)$',labelpad=4)
    waves.set_xlabel(r'Toroidal angle $\phi$  (degrees)',labelpad=4)
    waves.spines[['top','right']].set_visible(False)
    waves.legend(handles, [r'$s=0.006$',r'$0.014$',r'$0.020$'], ncol=3,loc='lower center',
                 fontsize=9, bbox_to_anchor=(.50,1.005),frameon=False, handlelength=1.5,
                 handletextpad=.45,columnspacing=1.45,borderaxespad=.2)
    header(fig,.048,.449,'c','Meridian sections')
    leg = [Line2D([],[],color=CORE,lw=1.6), Line2D([],[],color=JOIN,lw=1.9),
           Line2D([],[],color=EXT[-1],lw=1.6),Line2D([],[],color=INK,ms=5,marker='o',ls='none')]
    fig.legend(leg,['Rotational core','Join','Exterior','Magnetic axis'],
               bbox_to_anchor=(.947,.446),loc='center right',ncol=4,frameon=False,
               handlelength=1.75,handletextpad=.6,columnspacing=1.65,fontsize=9.7)
    for i,angle in enumerate([0,22.5,45]):
        ax = fig.add_axes([.087+.307*i,.083,.235,.304])
        ax.set_aspect('equal',adjustable='box')
        ax.set_xlim(.565,1.435)
        ax.set_ylim(-.435,.435)
        ax.set_axisbelow(True)
        ax.grid(color=GRID,lw=.5)
        for s in labels:
            section = shells[s].section(np.array([np.deg2rad(angle)]))[:,0]
            rr = np.vstack((section,section[0]))
            if s<0:
                color,lw = CORE,1.12
            elif s==0:
                color,lw = JOIN,1.65
            else:
                color,lw = EXT[OUT.index(s)],1.0
            ax.plot(*rr.T,color=color,linewidth=lw)
        ax.plot(1,0,'o',color=INK,ms=3.9)
        ax.text(.50,1.055,rf'$\phi={angle:g}^\circ$',transform=ax.transAxes,
                color=INK,fontsize=10,ha='center',va='center')
        ax.set_xticks([.6,.8,1,1.2,1.4])
        ax.set_yticks([-.4,-.2,0,.2,.4])
        ax.set_xlabel(r'$\rho$',labelpad=.2)
        ax.set_ylabel(r'$z$',rotation=0,labelpad=7)
    path = ROOT/(output+'.png')
    fig.savefig(path,dpi=dpi)
    print("Figure",path.name, digest(path))
    if dpi>120:
        pdf = ROOT/(output+'.pdf')
        fig.savefig(pdf,dpi=300,metadata={'CreationDate':None,'ModDate':None})
        print("Vector labels and sections",pdf.name,digest(pdf))
    plt.close(fig)
    print(f"Completed in {time.monotonic()-start:.1f} s")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--level',default='stable',choices=LEVELS)
    parser.add_argument('--fresh',action='store_true')
    parser.add_argument('--dpi',type=int,default=200)
    parser.add_argument('--output',default='surfaces')
    args = parser.parse_args()
    draw(args.level,args.fresh,args.dpi,args.output)
