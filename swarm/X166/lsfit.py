"""Test the field-line lower bound on the same archived vacuum fields.

The fast implementation uses the torus to evaluate the derivatives on a
two-dimensional grid. A separate trajectory routine uses only the initial
positions and the field to compute the five-shift least-squares problem.
Run one command at a time, as in lsfit.md.
"""
from __future__ import annotations

import argparse
import json
import sys
import traceback

import trace as tr
import numpy as np
from scipy.fft import ifft2
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

T = 2*np.pi
TIMES = np.array([0., T, 2*T, T/np.sqrt(2), T*(1+1/np.sqrt(2))])


def design(field, record, times, raw=False):
    # Fourier arrays for y and the two columns. Shape [3, times, m, n].
    m = np.arange(-tr.POL,tr.POL+1)
    n = np.arange(-tr.TOR,tr.TOR+1)*field.nfp
    d = record["projection"]
    t = times[:,None,None]
    phase = np.exp(1j*t*(m[:,None]*record["iota"]-n[None,:]))
    first = phase*d["dt"]
    second = phase*d["dp"]+t*d["shear"]*first
    y = phase*(d["Yv"] if raw else d["U"])
    return np.stack([y,first,second])


def on_grid(series, size):
    # Uniform theta, negative phi over a field period.
    m = np.arange(-tr.POL,tr.POL+1)
    n = np.arange(-tr.TOR,tr.TOR+1)
    work = np.zeros(series.shape[:2]+size,dtype=complex)
    work[:,:,m[:,None],n[None,:]] = series
    f = ifft2(work, axes=(-2,-1), norm="forward",workers=4,overwrite_x=True)
    if np.max(np.abs(f.imag))>1e-10*np.max(np.abs(f.real)):
        raise ValueError("Imaginary angular field")
    return f.real.copy()


def evaluate_points(field, series, theta, phi):
    m = np.arange(-tr.POL,tr.POL+1)
    n = np.arange(-tr.TOR,tr.TOR+1)*field.nfp
    e = np.exp(1j*(np.outer(theta,m)[:,:,None]-np.outer(phi,n)[:,None,:]))
    u = series.reshape(3,series.shape[1],-1)@e.reshape(len(theta),-1).T
    return u.real


def least(samples):
    # Orthogonalize the two columns at each grid point, then form the residual.
    y, a, b = samples
    dot = lambda u,v: np.mean(u*v,axis=0)
    aa, bb = dot(a,a), dot(b,b)
    if np.min(aa)<=0 or np.min(bb)<=0:
        raise ValueError("Zero column")
    h = b-a*(dot(a,b)/aa)
    hh = dot(h,h)
    rank = np.min(hh/bb)
    if not np.isfinite(rank) or rank<1e-8:
        raise ValueError(f"Check column rank {rank}")
    res = y-a*(dot(y,a)/aa)-h*(dot(y,h)/hh)
    return np.sqrt(dot(res,res)), rank


def fast(fld, record, fine, also_dense=True):
    size = (48,216) if fine else (32,160)
    def compute(s,raw=False):
        mat = on_grid(design(fld,record,s,raw), size)
        norm = np.sqrt(np.mean(mat[0]**2))
        fit, rank = least(mat)
        return fit, norm, rank
    E=record["E"]
    f, norm, rank = compute(TIMES)
    raw = compute(TIMES,True)[0]
    rms = lambda x: float(np.sqrt(np.mean(x*x)))
    values = dict(five=rms(f), fraction=rms(f)/E, five_rank=rank, E=E,
                  target_invariance=rms(raw-f)/E, series_error=abs(norm/E-1),
                  weight=record["weightErr"], area=record["Jerr"], tail=record["tail"],
                  psi=record["psi"], iota=record["iota"], specErr=record["specErr"])
    d=record["projection"]
    # Slope-free residual and the lower comparison in (14) for this spectral box.
    ht=np.linalg.norm(d["dt"])
    tilt=-np.vdot(d["dt"],d["U"]).real/(ht*ht)
    free=np.linalg.norm(d["U"]+tilt*d["dt"])
    target=(np.arange(-tr.POL,tr.POL+1)[:,None]*fld.helicity ==
            np.arange(-tr.TOR,tr.TOR+1)*fld.nfp)
    values.update(shear=d["shear"], eta=fld.helicity+tilt, free=free, free_fraction=free/E,
                  target_weight=np.linalg.norm(d["dt"][target])/ht)
    if also_dense:
        n = 256 if fine else 128
        t = (np.arange(n)+.5)*(2*T/n)       # midpoint rule for uniform time in [0,4 pi]
        fd, norm, rank = compute(t)
        values.update(dense=rms(fd), dense_fraction=rms(fd)/E, dense_rank=rank,
                      max_series_error=max(values["series_error"],abs(norm/E-1)))
    return values


def trajectories(field, R0, Z0):
    """Return D (not divided by ||v||), column conditioning and potential error.

    No torus geometry or transform is used after choosing starting positions.
    Use geometric longitude as the ODE variable. A root solve recovers the
    required shifts in the vacuum potential divided by G along each line.
    """
    one,zero = np.ones_like(R0), np.zeros_like(R0)
    y0 = np.stack([R0,Z0,one,zero,zero,one]).ravel()
    sol = solve_ivp(field.rate,(0,2*T+.35),y0,method="DOP853",dense_output=True,
                    rtol=field.tol,atol=.02*field.tol)
    if not sol.success:
        raise ValueError(sol.message)
    shift = field.evaluate(0.,R0,Z0)[0]/field.G
    mat = np.empty((3,len(TIMES),len(R0)))
    err = 0.
    for j in range(len(R0)):
        def state(phi):
            r,z,a,b,c,d = sol.sol(phi).reshape(6,-1)[:,j]
            B = field.evaluate(phi,np.array([r]),np.array([z]))[:,0]
            return r,a,b,c,d,B
        for i,s in enumerate(TIMES):
            def defect(phi):
                return phi+state(phi)[-1][0]/field.G-shift[j]-s
            phi = 0. if s==0 else brentq(defect,0.,sol.t[-1],xtol=4e-15,rtol=1.0e-15)
            err = max(err,abs(defect(phi)))
            R,a,b,c,d,B = state(phi)
            _,x,y,w,xr,yr,wr,xz,yz,wz = B
            b2 = x*x+y*y+w*w
            # Derivatives of v with respect to R,Z,geometric longitude.
            fac = -b2**(-1.5)
            vR = fac*(x*xr+y*yr+w*wr)
            vZ = fac*(x*xz+y*yz+w*wz)
            vp = fac*(x*(y+R*yr)-y*(x+R*(xr+wz))+w*R*yz)
            Yv = field.G*(x*vR+y*vp/R+w*vZ)/b2
            # Vary the initial position in the potential section. Differentiate
            # at fixed final potential, removing the longitudinal shift.
            r1, z1 = vR-Yv*x/field.G, vZ-Yv*w/field.G
            mat[:,i,j] = Yv, r1*a+z1*c, r1*b+z1*d
    y=mat[0]
    X=mat[1:].transpose(2,1,0)
    # A second solver for this small collection of local minima.
    fit = np.array([np.linalg.norm(y[:,i]-a@np.linalg.lstsq(a,y[:,i],rcond=None)[0])/np.sqrt(len(TIMES))
                    for i,a in enumerate(X)])
    cond = np.max(np.linalg.cond(X))
    if not np.all(np.isfinite(fit)) or cond>1.e6:
        raise ValueError("Unresolved direct fit")
    return fit, cond, err, shift


def test_direct(field, record, pair):
    theta,_,r,z,*_ = field.space(16)
    p = pair[0]
    R0, Z0 = r@p, z@p
    physical,cond,err,phi = trajectories(field,R0,Z0)
    physical /= record["projection"]["scale"]
    s = design(field,record,TIMES)
    angle = least(evaluate_points(field,s,theta+p[-1]*phi,phi))[0]
    return dict(physical=physical.tolist(), torus=angle.tolist(), cond=cond,
                phi_error=err, max_error_over_E=max(abs(angle-physical))/record["E"],
                rms_error_over_E=np.sqrt(np.mean((angle-physical)**2))/record["E"])


def controls(kernel,args):
    results=[]
    for case in args.cases:
        block=dict(case=case,grid=[])
        for fine in [False,True]:
            field=tr.Field(case,kernel,fine)
            block["sha256"]=field.digest
            edge=field.solve(launch=field.edge)
            rows=[]
            for x in args.x:
                pair = edge if x==1 else field.solve(flux=edge[1]*x**2,prev=edge)
                record=field.analyze(*pair,projections=True,winding=True)
                out=fast(field,record,fine)
                out.update(x=x,second_E=record["second_E"], wrong_fraction=out["five"]/record["second_E"])
                if x==1. and case in args.direct:
                    out["comparison"]=test_direct(field,record,pair)
                print(case, "fine" if fine else "base",
                      "x={x:.3g} E={E:.5g} five/E={fraction:.6f} dense/E={dense_fraction:.6f} "
                      "wrong={wrong_fraction:.3g} shift error/E={target_invariance:.2g}".format(**out),
                      "direct max/E=%.3g"%out["comparison"]["max_error_over_E"] if "comparison" in out else "",
                      flush=True)
                rows.append(out)
            block["grid"].append(rows)
        results.append(block)
    return results


def scores(kernel,args):
    from decision import PAIRS, paths, mixture
    audit = json.loads((tr.HERE/"decision_fine.json").read_text())
    results=[]
    for tag in PAIRS:
        d = next(b for b in audit if b["pair"]==tag)
        block=dict(pair=tag,grid=[])
        for fine in [False,True]:
            left,right,edge=paths(tag,kernel,fine)
            launch = np.sqrt(left.edge*right.edge) if tag!="D" else .25
            rows=[]
            for q in d["rows"]:
                alpha = q["alpha"]
                field=mixture(left,right,alpha)
                ref=field.solve(launch=launch)
                pair=field.solve(flux=edge,prev=ref)
                record=field.analyze(*pair,projections=True)
                out=fast(field,record,fine,also_dense=True)
                out.update(alpha=alpha, other_E=q["scores"]["edge"], peak=q["peak"])
                print(tag, "fine" if fine else "base",
                      "alpha={alpha:.5g} E={E:.6g} D5={five:.6g} D5/E={fraction:.6f} "
                      "Dd/E={dense_fraction:.6f}".format(**out),
                      flush=True)
                rows.append(out)
            block["grid"].append(rows)
        results.append(block)
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--cases",nargs="+",default=list(tr.CASES))
    p.add_argument("--direct",nargs="+",default=["QA0","B2","QH0","QW"])
    p.add_argument("--x",type=float,nargs="+",default=[.12,.5,1.])
    p.add_argument("--paths",action="store_true")
    p.add_argument("--out",default="lsfit.json")
    args=p.parse_args()
    path=tr.HERE/args.out
    if path.parent!=tr.HERE or path.suffix!=".json":
        raise ValueError("Use a JSON output in the lane")
    kernel=tr.library()
    test=scores if args.paths else controls
    results=test(kernel,args)
    path.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"paired groups",test.__name__)


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

