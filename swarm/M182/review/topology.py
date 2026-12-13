"""Uniform sign tests by a separate Taylor-cell calculation. Numerical, no rounding enclosure."""
from fields import (np, pi, brentq, load, qs, surfaces, spectrum, names, random_vectors)

def trace(r,A,u,q,n=4096):
    y = r.lo + q*r.depth
    def val(t,d=0):
        return (np.exp(1j*(t*r.nu+u*r.k))@(A*(1j*r.nu)**d)).real - (0 if d else y)
    t = np.linspace(-pi,pi,n+1)
    f = np.concatenate([(np.exp(1j*np.outer(z,r.nu))@(A*np.exp(1j*u*r.k))).real-y
                        for z in np.array_split(t,40)])
    rr = [brentq(val,t[i],t[i+1]) for i in np.where(f[:-1]*f[1:]<0)[0]]
    assert len(rr)>=4
    mids = [-pi]+list((np.array(rr[:-1])+rr[1:])/2)+[pi]
    x0 = t[np.argmin(np.where(abs(t)<pi/2,f,np.inf))]
    i = np.searchsorted(rr,x0)
    assert 0<i<len(rr) and val(x0)<0
    midpoint = .5*(rr[i-1]+rr[i])
    print("  roots",np.round(rr,9),"slopes",np.round([val(x,1) for x in rr],7),
          "signs",["%.5g"%val(x) for x in mids],"moving cell margin",round(pi-max(abs(np.array(rr)-midpoint)),6))

def four(r):
    # Independent existence test in the moving cell as well. Construct
    # all 128 lines by FFT in u. Re-evaluate strictly alternating samples.
    nt,nl = 2048,128
    t = np.linspace(-pi,pi,nt+1)
    j = np.arange(min(r.j),max(r.j)+1)
    a = np.zeros((max(r.m)+1,len(j)),complex)
    np.add.at(a,(r.m,r.j-min(j)),r.A)
    z = (np.exp(1j*np.outer(t,np.arange(len(a))))@a)*np.exp(1j*np.outer(t,j*r.P/r.w))
    out = np.zeros((len(t),nl),complex)
    for h,k in enumerate(j):
        out[:,k%nl] += z[:,h]
    b = np.fft.ifft(out,axis=1,norm="forward").real
    z = np.argmin(np.where(abs(t[:,None])<pi/2,b,np.inf),axis=0)
    for q in np.r_[.5+.35*np.polynomial.legendre.leggauss(32)[0],np.arange(.151,.85,.002)]:
        f = b-r.lo-q*r.depth
        crossing = f[:-1]*f[1:]<0
        for l in np.where(crossing.sum(axis=0)>=4)[0]:
            rt = np.where(crossing[:,l])[0]
            i = np.searchsorted(rt,z[l])
            if not 0<i<len(rt) or f[z[l],l]>=0:
                continue
            center = .5*(t[rt[i-1]]+t[rt[i]])
            # Need a second sublevel component before/after main pair
            # and alternating signs, safely interior to the moving cell.
            for k in (i-3,i-1):
                if k<0 or k+4>len(rt) or f[rt[k],l]<0:
                    continue
                if np.max(abs(t[rt[k:k+4]]-center))>pi-.03:
                    continue
                ids = [rt[k],rt[k]+1,rt[k+1]+1,rt[k+2]+1,rt[k+3]+1]
                u = 2*pi*l/(nl*r.P)
                v = (np.exp(1j*np.outer(t[ids],r.nu))@(r.A*np.exp(1j*u*r.k))).real-r.lo-q*r.depth
                if min(v*np.array([1,-1,1,-1,1]))>1e-9:
                    return "four crossings u=%.14f q=%.14f i=%s margin=%.2g"%(u,q,ids_as_str(ids),min(abs(v)))
    raise RuntimeError("no four-root witness")

def ids_as_str(ids):
    return ','.join(map(str,ids))

def status(r,A,low=.15,high=.85,n=512):
    # Taylor expansion around box centers for normalized b and its line derivative.
    # t = theta-N*phi shifted to the true projected min, z=P*phi.
    # Use the sum of absolute second-order remainders in each wave.
    # On unresolved cells evaluate 4 child centers by dense summation.
    m,j,nu = r.m,r.j,r.nu
    lo,hi = r.lo+r.depth*low,r.lo+r.depth*high
    assert 1-sum(abs(A[m!=0]))-sum(abs(A[(m==0)&(j!=0)]))>0
    h = pi/n
    def grid(a):
        return spectrum(m,j,a,(n,n))
    b = grid(A)
    # t=0,pi cuts using nearest sample plus global first derivative.
    cut = min(lo-max(b[0]), min(b[n//2])-hi)-h*(abs(A)@abs(j))
    if cut<=0:
        return 'cut?'
    b = b.ravel()
    coeff = np.stack([A,A*1j*nu,A*1j*m,A*1j*j,-A*nu*m,-A*nu*j],axis=1)
    d,bx,bz,dx,dz = [grid(a).ravel() for a in coeff.T[1:]]
    xy = np.arange(n)*2*h
    t = np.repeat((xy+pi)%(2*pi)-pi,n)
    z = np.tile(xy,n)
    major = .5*abs(A)*(abs(m)+abs(j))**2
    for stage in range(16):
        if stage:
            parts = []
            for s in range(0,len(t),256):
                a = slice(s,s+256)
                parts.append((np.exp(1j*(np.outer(t[a],m)+np.outer(z[a],j)))@coeff).real)
            b,d,bx,bz,dx,dz = np.vstack(parts).T
        eb = h*(abs(bx)+abs(bz))+h*h*sum(major)+1e-13
        ed = h*(abs(dx)+abs(dz))+h*h*(major@abs(nu))+1e-12
        sd = d*np.sign(t)
        bad = (b>lo+1e-10)&(b<hi-1e-10)&(sd < -1e-10)
        if np.any(bad):
            i = np.flatnonzero(bad)[0]
            return 'split(t=%.7f,z=%.7f,q=%.8f,slope=%.4g)'%(t[i],z[i],(b[i]-r.lo)/r.depth,sd[i])
        possible = (b+eb>=lo)&(b-eb<=hi)
        ambiguous = possible&((sd<=ed)|(abs(t)<=h)|(abs(t)>=pi-h))
        if not ambiguous.any():
            return 'simple(%d)'%stage
        h /= 2
        t = np.repeat(t[ambiguous],4)+np.tile([-h,-h,h,h],sum(ambiguous))
        z = np.repeat(z[ambiguous],4)+np.tile([-h,h,-h,h],sum(ambiguous))
        t = (t+pi)%(2*pi)-pi
    return 'unknown'

def survey():
    rows = load("survey")
    ok = []
    for name in names:
        for r in surfaces(name,info=True):
            sv, = [v for v in rows if v["config"]==name and v["s"]==r.s]
            base = sv["base"]
            q,e,sh = qs(r,r.A)
            assert abs(r.w-sv["w"])<1e-12
            assert abs(r.depth-(base["bmax_s"]-base["bmin_s"]))<1e-12
            assert np.allclose((q,e,sh),[sv["qs"][k] for k in ("Q1","E","Sh")],rtol=2e-9,atol=1e-14)
            if r.err is not None:
                assert r.err<1e-4
            grid = [sv[g]["pieces"][1]["nonsimple"] for g in ("base","refined")]
            ans = four(r) if any(grid) else status(r,r.A)
            print("%.6f"%r.s,"roundtrip %.3g jac %.4g"%(r.err,r.jac) if r.err is not None else "",
                  "grid",grid,"chi %.7f"%(e/abs(r.w)/r.depth), ans)
            if ans.startswith('simple'):
                ok.append(sv)
            if name=="HSX" and (abs(r.s-.2)<.01 or abs(r.s-.65)<.01):
                trace(r,r.A,*witness(r))
    for r in surfaces("HSX",56,32):
        print("HSX 56 32",r.s,status(r,r.A))
        if abs(r.s-.2)<.01 or abs(r.s-.65)<.01:
            trace(r,r.A,*witness(r))
    print("simple",len(ok))
    for types in [("F",),("F2",),("F","F2")]:
        items = [v for v in ok if v["set"] in types]
        for g in ["base","refined"]:
            b = np.sqrt([v[g]["pieces"][1]["D2"] for v in items])
            lin = np.sqrt([v["score"]["D2lin"] for v in items])
            print(types,g,len(b),"ratio",min(lin/b),max(lin/b),"med",np.median(abs(lin/b-1)))
            E,Q,S = [np.array([v["qs"][k] for v in items]) for k in ("E","Q1","Sh")]
            w = abs(np.array([v["w"] for v in items]))
            i,j = np.triu_indices(len(b),1)
            tol = 2*abs(np.sqrt([v["refined"]["pieces"][1]["D2"]/v["base"]["pieces"][1]["D2"] for v in items])-1)
            keep = abs(b[i]/b[j]-1)>np.maximum(tol[i],tol[j])
            print("pairs",sum(keep),"R Q E Q/w E/w Sh",
                  [int(sum(keep&((a[i]-a[j])*(b[i]-b[j])>0))) for a in (lin,Q,E,Q/w,E/w,S)])
            same = np.array([items[a]['config']==items[c]['config'] for a,c in zip(i,j)])
            print("cross",sum(keep&~same),[int(sum(keep&~same&((a[i]-a[j])*(b[i]-b[j])>0))) for a in (lin,Q,E,Q/w,E/w,S)])

def witness(r):
    return (.5849028642797771,.16242955310462154) if r.s<.4 else (1.286959748564636,.16232625804324652)

def hsx():
    rs = list(surfaces("HSX"))
    V,wt,Z,_ = random_vectors('HSX',rs)
    t3,t2 = load('t3_HSX'),load('t2_HSX')
    for i,r in enumerate(rs):
        print("HSX",r.s,"start",status(r,r.A))
        for step in t3["steps"]:
            a = r.A*(1+V@step["y"])
            print(" ",step["rho"],step["objective"],status(r,a))
        for p,pool in enumerate(t2["pools"]):
            # Find one exclusion per surface per pool
            for c in range(12):
                a = r.A*(1+Z[12*p+c])
                s = status(r,a)
                if s.startswith("split"):
                    print(" T2 pool",p,"c",c,s)
                    break
            else:
                print(" T2 pool",p,"no witness")
    for grid in ('base','refined','conv'):
        res = [t3["start"]]+t3["steps"] if grid=='base' else list(load("recheck_HSX_"+grid)["t3"].values())
        for i in [1,4]:
            assert all(v['raw'][i]['s']==rs[i].s for v in res)
            d = np.sqrt([v['raw'][i]['pieces'][1]['D2'] for v in res])
            print("ratios",grid,rs[i].s,np.round(d/d[0],6))

if __name__=="__main__":
    survey()
    hsx()
