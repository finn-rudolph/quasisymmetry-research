"""True-scale sections, field lines and flux profiles for offset.md.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot_offset.py
"""
import argparse
import time
from scipy.interpolate import CubicSpline
from plot import (CORE, EXT, GRID, INK, JOIN, ROOT, SOFT, Line2D, Shell,
                  SurfaceSamples, cutaway, digest, header, np, plt, style)
from plot_shear import signals
from render import cartesian
from offset_example import L, LAST, LEVELS, OffsetExample

INNER = [-L*8/9, -L*5/9, -L*2/9]
OUT = [.06*L, .11*L, LAST]


class Core(Shell):
    """Use physical azimuth to follow the true core field through one toroidal turn.

    The auxiliary Kepler azimuth advances by 2 pi per meridian turn, while
    the true advance is smaller by the factor I/I_K. The seam lies in the
    removed sector, centered at the camera azimuth of -64 degrees.
    """
    def __init__(self, data, s):
        super().__init__(data,s)
        assert s <= data.src.ref.start
        self.iota = data.src.ref.transform_core(s)

    def line(self,k):
        points = self.X[0]
        x,y,z = points.T
        angle = np.unwrap(np.arctan2(y,x))
        meridian = np.stack((np.hypot(x,y),z),axis=-1)
        shape = CubicSpline(np.r_[angle,angle[0]+2*np.pi],
                            np.vstack((meridian,meridian[0])),bc_type='periodic')
        phi = np.deg2rad(-64.)+np.linspace(0,2*np.pi,6*len(x),endpoint=False)
        alpha = self.period*k/len(self.alpha)
        return cartesian(shape((phi-alpha)*self.iota),phi)


def profiles(fig, src):
    ref = src.ref
    inner = np.linspace(-L,ref.start,260,endpoint=False)
    s = np.linspace(ref.start,LAST,560)
    p = []
    adv = []
    z = []
    for r in s:
        y = ref.sol.sol(r)
        raw = ref.raw(r,y)
        _,_,zeta = ref.velocities(r,raw)
        z.append(zeta)
        M = raw[-1]
        Y = ref.pulse(r)[2]
        adv.append(np.sqrt(1+M*M*Y))
        p.append(y[-1])
    flux = 1+np.r_[inner,s]/L
    t = np.r_[ref.transform_core(inner),1/np.array(adv)]
    pressure = np.r_[np.zeros_like(inner),p]-p[-1]
    print(f"Pressure drop {pressure[0]:.10g}, axis transform {t[0]:.10g}, "
          f"peak transform {t.max():.10g}, at flux {flux[np.argmax(t)]:.6g}, "
          f"largest positive pressure increment {max(0.,np.max(np.diff(pressure))):.2e}")
    print(f"Sample extrema of zeta {min(z):.10g}, {max(z):.3e}. "
          "The flat entrance is below floating point precision.", flush=True)
    rows = ((pressure*1e3, r'$10^3(p-p_{\rm edge})$', (-.26,4.52), [0,1,2,3,4]),
            (t, r'$|\iota|$', (.998,1.022), [1.,1.005,1.010,1.015,1.020]))
    for i, (values, ylabel, yl, yt) in enumerate(rows):
        ax = fig.add_axes([.685,.783-i*.166,.274,.143])
        ax.set_xlim(0,flux[-1])
        ax.set_xticks([0.,.25,.5,.75,1,1.15])
        ax.set_xticklabels(['0','0.25','0.5','0.75','1','1.15'])
        ax.set_ylim(*yl)
        ax.set_yticks(yt)
        ax.set_axisbelow(True)
        ax.grid(axis='y',color=GRID,lw=.6)
        ax.axvspan(1+ref.start/L,1.,color=CORE,alpha=.085,lw=0)
        ax.axvspan(1.,flux[-1],color=EXT[0],alpha=.16,lw=0)
        ax.axvline(1.,color=JOIN,lw=1.1,ls=(0,(3,2)))
        ax.plot(flux,values,color=INK,lw=1.7)
        ax.set_ylabel(ylabel,labelpad=5)
        ax.spines[['top','right']].set_visible(False)
        if i:
            ax.set_xlabel(r'Normalized flux label $\psi/\psi_1$',labelpad=3)
        else:
            ax.tick_params(bottom=False,labelbottom=False)


def draw(level, fresh, dpi, output):
    start = time.monotonic()
    style()
    src = OffsetExample(level, force=fresh)
    data = SurfaceSamples(src, 48)
    labels = INNER+[0.]+OUT
    shells = {s:(Core if s<0 else Shell)(data,s) for s in labels}
    print(f"Sampled {len(labels)} flux tori. Rendering at true scale.", flush=True)
    view = cutaway(shells[LAST],shells[0.],shells[INNER[1]],width=2220 if dpi>120 else 1400)
    fig = plt.figure(figsize=(12.7,8.35))
    header(fig,.041,.952,'a','Nested flux surfaces')
    header(fig,.595,.952,'b','Pressure and rotational transform')
    ax = fig.add_axes([.027,.570,.524,.376])
    ax.imshow(view,interpolation='lanczos')
    ax.set_axis_off()
    fig.text(.29,.550,'White curves follow individual field lines.',fontsize=9.4,
             ha='center',color=SOFT)
    profiles(fig,src)
    header(fig,.041,.485,'c','Meridian sections')
    header(fig,.595,.485,'d','Outboard radius and line average of '+r'$|B|^4$')
    axes = signals(fig,shells,data,OUT,pressure=True,join=L,tick=90)
    for axis, step in zip(axes,(2.,5.)):
        peak = max(np.abs(line.get_ydata()).max() for line in axis.lines[:3])
        v = max(step*1.1,peak*1.15)
        axis.set_ylim(-v,v)
        axis.set_yticks([-step,0,step])
        print(f"Peak plotted deviation {peak:.6g}, plot limit {v:.6g}")
    leg = [Line2D([],[],color=CORE,lw=1.6), Line2D([],[],color=JOIN,lw=1.9),
           Line2D([],[],color=EXT[-1],lw=1.6),Line2D([],[],color=INK,ms=5,marker='o',ls='none')]
    fig.legend(leg,['Rotational core','Join','Exterior','Magnetic axis'],
               bbox_to_anchor=(.297,.433),loc='center',ncol=4,frameon=False,
               handlelength=1.5,handletextpad=.5,columnspacing=1.45,fontsize=9.4)
    for i,angle in enumerate([0,90/src.periods,180/src.periods]):
        ax = fig.add_axes([.070+.172*i,.072,.155,.299])
        ax.set_aspect('equal',adjustable='box')
        ax.set_xlim(.43,1.57)
        ax.set_ylim(-.57,.57)
        ax.set_axisbelow(True)
        ax.grid(color=GRID,lw=.5)
        for s in labels:
            section = shells[s].section(np.array([np.deg2rad(angle)]))[:,0]
            rr = np.vstack((section,section[0]))
            if s<0:
                color,lw = CORE,1.04
            elif s==0:
                color,lw = JOIN,1.35
            else:
                color,lw = EXT[OUT.index(s)],.86
            ax.plot(*rr.T,color=color,linewidth=lw)
        ax.plot(1,0,'o',color=INK,ms=3.6)
        ax.text(.50,1.068,rf'$\phi={angle:g}^\circ$',transform=ax.transAxes,
                color=INK,fontsize=9.7,ha='center',va='center')
        ax.set_xticks([.5,.75,1,1.25,1.5])
        ax.set_xticklabels(['0.5','0.75','1','1.25','1.5'])
        ax.set_yticks([-.5,-.25,0,.25,.5])
        ax.set_yticklabels(['−0.5','−0.25','0','0.25','0.5'])
        ax.set_xlabel(r'$\rho$',labelpad=.2)
        if i==0:
            ax.set_ylabel(r'$z$',rotation=0,labelpad=8)
        else:
            ax.tick_params(labelleft=False)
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
    parser.add_argument('--level',default='compare',choices=LEVELS)
    parser.add_argument('--fresh',action='store_true')
    parser.add_argument('--dpi',type=int,default=200)
    parser.add_argument('--output',default='offset_surfaces')
    args = parser.parse_args()
    draw(args.level,args.fresh,args.dpi,args.output)

