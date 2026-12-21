"""Flux surfaces, winding, pressure and exterior signal for shear.md.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/plot_shear.py
"""
import argparse
import time

from plot import (CORE, EXT, GRID, INK, JOIN, ROOT, SOFT, Line2D, Shell,
                  SurfaceSamples, cutaway, digest, header, np, plt, style)
from sheared_example import L, LAST, LEVELS, ShearedExample

INNER = [-L*8/9, -L*5/9, -L*2/9]
OUT = [.0075, .015, LAST]


def profiles(fig, src, last=LAST):
    ref = src.ref
    s0 = np.linspace(ref.start, last, 500)
    p = []
    adv = []
    z = []
    for s in s0:
        y = ref.sol.sol(s)
        raw = ref.raw(s,y)
        _,_,zeta = ref.velocities(s, raw)
        z.append(zeta)
        M = raw[-1]
        Y = ref.pulse(s)[2]
        adv.append(np.sqrt(1+M*M*Y))
        p.append(y[-1])
    flux = np.r_[0.,1+s0/L]
    t = np.r_[1.,1/np.array(adv)]
    pressure = np.r_[0.,p]-p[-1]
    print(f"Pressure drop {pressure[0]:.10g}, maximum transform {t.max():.10g}, "
          f"largest positive pressure increment {max(0.,np.max(np.diff(pressure))):.2e}")
    print(f"Sample extrema of zeta {min(z):.10g}, {max(z):.3e}. "
          "The flat entrance is below floating point precision.", flush=True)
    if pressure[0] > .001:
        rows = ((pressure*1e3, r'$10^3(p-p_{\rm edge})$', (-.21,3.55), [0,1,2,3]),
                (t, r'$|\iota|$', (.991,1.102), [1.,1.03,1.06,1.09]))
    else:
        rows = ((pressure*1e4, r'$10^4(p-p_{\rm edge})$', (-.26,4.72), [0,2,4]),
                (t, r'$|\iota|$', (.997,1.032), [1.,1.01,1.02,1.03]))
    for i, (values, ylabel, yl, yt) in enumerate(rows):
        ax = fig.add_axes([.685,.783-i*.166,.274,.143])
        ax.set_xlim(0,flux[-1])
        tick = 1.25 if flux[-1] >= 1.25 else 1.2
        ax.set_xticks([0.,.25,.5,.75,1,tick])
        ax.set_xticklabels(['0','0.25','0.5','0.75','1',str(tick)])
        ax.set_ylim(*yl)
        ax.set_yticks(yt)
        ax.set_axisbelow(True)
        ax.grid(axis='y',color=GRID,lw=.6)
        ax.axvspan(.75,1.,color=CORE,alpha=.065,lw=0)
        ax.axvspan(1.,flux[-1],color=EXT[0],alpha=.16,lw=0)
        ax.axvline(1.,color=JOIN,lw=1.1,ls=(0,(3,2)))
        ax.plot(flux,values,color=INK,lw=1.7)
        ax.set_ylabel(ylabel,labelpad=5)
        ax.spines[['top','right']].set_visible(False)
        if i:
            ax.set_xlabel(r'Normalized flux label $\psi/\psi_1$',labelpad=3)
        else:
            ax.tick_params(bottom=False,labelbottom=False)


def wave(fig, shells):
    ax = fig.add_axes([.685,.097,.274,.302])
    deg = np.linspace(0,360,721)
    phi = np.deg2rad(deg)
    ax.set_axisbelow(True)
    ax.grid(color=GRID,linewidth=.7)
    ax.axhline(0,color=JOIN,lw=1.1,ls=(0,(3,2)))
    for s, color in zip(OUT, EXT):
        r = shells[s].midplane(phi)
        value = 1000*(r-r[:-1].mean())
        print(f"s={s:.4f} outboard radius [{r.min():.10f}, {r.max():.10f}], "
              f"span {np.ptp(r):.9f}", flush=True)
        ax.plot(deg,value,lw=1.7,color=color,label=rf'$\psi/\psi_1={1+s/L:.2f}$')
    ax.set_xlim(0,360)
    ax.set_xticks(np.arange(0,361,90))
    ax.set_ylim(-1.68,1.68)
    ax.set_yticks([-1.5,-.75,0,.75,1.5])
    ax.set_yticklabels(['−1.5','−0.75','0','0.75','1.5'])
    ax.set_ylabel(r'$10^3(\rho-\langle\rho\rangle_\phi)$',labelpad=4)
    ax.set_xlabel(r'Toroidal angle $\phi$  (degrees)',labelpad=4)
    ax.spines[['top','right']].set_visible(False)
    ax.legend(ncol=3,loc='lower center',fontsize=8.5,bbox_to_anchor=(.50,1.07),
              frameon=False, handlelength=1.1,handletextpad=.32,
              columnspacing=1.05,borderaxespad=.12)


def signals(fig, shells, data, out, pressure=False, join=L, tick=60):
    """Use physical outboard crossing angle for both measurements."""
    from scipy.interpolate import CubicSpline
    degree = np.linspace(0,360,1441)
    phi = np.deg2rad(degree)
    axes = [fig.add_axes([.685,.254-i*.166,.274,.14]) for i in range(2)]
    for s, color in zip(out, EXT):
        leaf = data.leaf(s)
        # Find the point on each closed line at outboard height zero.
        n = len(leaf.alpha)
        d = np.arange(-3,4)
        spline = CubicSpline(d,np.asarray(leaf.X[:,d],float),axis=1)
        ids = np.arange(n)
        q = np.zeros(n)
        for _ in range(4):
            q -= spline(q)[ids,ids,2]/spline(q,1)[ids,ids,2]
        x,y,z = spline(q)[ids,ids].T
        angle = leaf.alpha+np.arctan2(y,x)
        angle = np.r_[angle,angle[0]+data.src.a_range]
        if np.max(np.abs(z)) > 1e-10 or np.min(np.diff(angle)) <= 0.:
            raise ValueError("Surface does not have a regular outboard section")
        r = shells[s].midplane(phi)
        W = leaf.b**4*(np.sum(leaf.T**2,axis=-1)**2).mean(axis=-1)
        W = CubicSpline(angle,np.r_[W,W[0]],bc_type='periodic')(phi)
        print(f"s={s:.8f} radius span {np.ptp(r):.9f}, "
              f"line average span {np.ptp(W):.9f}, mean {W[:-1].mean():.9f}")
        for ax, values in zip(axes, (r,W)):
            ax.plot(degree,1000*(values-values[:-1].mean()),lw=1.45,color=color,
                    label=rf'$\psi/\psi_1={1+s/join:.3f}$')
    for i, ax in enumerate(axes):
        ax.set_axisbelow(True)
        ax.grid(color=GRID,linewidth=.7)
        ax.axhline(0,color=JOIN,lw=.8,ls=(0,(3,2)))
        ax.set_xlim(0,360)
        ax.set_xticks(np.arange(0,361,tick))
        ax.spines[['top','right']].set_visible(False)
        if i:
            lim = 3.28 if pressure else 1.78
            ax.set_ylim(-lim,lim)
            ax.set_yticks([-3,0,3] if pressure else [-1.5,0,1.5])
            ax.set_ylabel(r'$10^3\Delta\mathcal{W}$',labelpad=6)
            ax.set_xlabel(r'Outboard crossing angle $\phi$  (degrees)',labelpad=3)
        else:
            lim = 1.89 if pressure else 1.09
            ax.set_ylim(-lim,lim)
            ax.set_yticks([-1.5,0,1.5] if pressure else [-1,0,1])
            ax.set_ylabel(r'$10^3\Delta\rho$',labelpad=6)
            ax.tick_params(bottom=False,labelbottom=False)
            ax.legend(ncol=3,loc='lower center',fontsize=8.5,bbox_to_anchor=(.50,1.08),
                      frameon=False, handlelength=1., handletextpad=.3,
                      columnspacing=1.,borderaxespad=.12)
    return axes


def draw(level, fresh, dpi, output, quartic=False, pressure=False):
    start = time.monotonic()
    style()
    if pressure:
        from pressure_example import PressureExample, LAST as last
        src = PressureExample(level, force=fresh)
        out = [.120*L,.180*L,last]
    elif quartic:
        from quartic_example import QuarticExample, LAST as last
        src = QuarticExample(level, force=fresh)
        out = [.120*L,.180*L,last]
    else:
        src = ShearedExample(level, force=fresh)
        last, out = LAST, OUT
    data = SurfaceSamples(src, 48)
    labels = INNER+[0.]+out
    shells = {s:Shell(data,s) for s in labels}
    print(f"Sampled {len(labels)} flux tori. Rendering at true scale.", flush=True)
    view = cutaway(shells[last],shells[0.],shells[INNER[1]],width=2220 if dpi>120 else 1400)
    fig = plt.figure(figsize=(12.7,8.35))
    header(fig,.041,.952,'a','Nested flux surfaces')
    header(fig,.595,.952,'b','Pressure and rotational transform')
    ax = fig.add_axes([.027,.570,.524,.376])
    ax.imshow(view,interpolation='lanczos')
    ax.set_axis_off()
    fig.text(.29,.550,'White curves follow individual field lines.',fontsize=9.4,
             ha='center',color=SOFT)
    profiles(fig,src,last)
    header(fig,.041,.485,'c','Meridian sections')
    if quartic or pressure:
        header(fig,.595,.485,'d','Outboard radius and line average of '+r'$|B|^4$')
        signals(fig,shells,data,out,pressure)
    else:
        header(fig,.595,.485,'d','Outboard midplane displacement')
        wave(fig,shells)
    leg = [Line2D([],[],color=CORE,lw=1.6), Line2D([],[],color=JOIN,lw=1.9),
           Line2D([],[],color=EXT[-1],lw=1.6),Line2D([],[],color=INK,ms=5,marker='o',ls='none')]
    fig.legend(leg,['Rotational core','Join','Exterior','Magnetic axis'],
               bbox_to_anchor=(.295,.448),loc='center',ncol=4,frameon=False,
               handlelength=1.5,handletextpad=.5,columnspacing=1.45,fontsize=9.4)
    for i,angle in enumerate([0,90/src.periods,180/src.periods]):
        ax = fig.add_axes([.079+.165*i,.076,.146,.309])
        ax.set_aspect('equal',adjustable='box')
        ax.set_xlim(.56,1.44)
        ax.set_ylim(-.615,.615)
        ax.set_axisbelow(True)
        ax.grid(color=GRID,lw=.5)
        for s in labels:
            section = shells[s].section(np.array([np.deg2rad(angle)]))[:,0]
            rr = np.vstack((section,section[0]))
            if s<0:
                color,lw = CORE,1.04
            elif s==0:
                color,lw = JOIN,1.45
            else:
                color,lw = EXT[out.index(s)],.92
            ax.plot(*rr.T,color=color,linewidth=lw)
        ax.plot(1,0,'o',color=INK,ms=3.6)
        ax.text(.50,1.056,rf'$\phi={angle:g}^\circ$',transform=ax.transAxes,
                color=INK,fontsize=9.7,ha='center',va='center')
        ax.set_xticks([.6,.8,1,1.2,1.4])
        ax.set_yticks([-.6,-.4,-.2,0,.2,.4,.6])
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
    parser.add_argument('--level',default='stable',choices=LEVELS)
    parser.add_argument('--fresh',action='store_true')
    parser.add_argument('--dpi',type=int,default=200)
    parser.add_argument('--output')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--quartic',action='store_true',help="use the single-series example")
    group.add_argument('--pressure',action='store_true',help="use the stronger pressure pulse")
    args = parser.parse_args()
    name = 'quartic_surfaces' if args.quartic else 'shear_surfaces'
    if args.pressure:
        if args.level == 'trial':
            parser.error("Choose stable or compare with --pressure")
        name = 'pressure_surfaces'
    draw(args.level,args.fresh,args.dpi,args.output or name,args.quartic,args.pressure)
