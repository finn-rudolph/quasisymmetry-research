"""Independent numerical audit of both decidable families, from VMEC input to pool choices."""
from fields import np,pi,brentq,load,qs,spectrum,surfaces,random_vectors
from bounce import drift,quickguard
from topology import status
from scipy.special import roots_legendre
from scipy.stats import spearmanr

def response(r,low=.15,high=.85,blocks_only=False):
    # Even projection. Use real cosines of the line frequencies and sum by |k|.
    m,k = r.m,r.k
    assert max(abs(r.A.imag))<1.e-13
    a = r.A.real
    on = k==0
    def B(t):
        return np.cos(np.multiply.outer(t,m[on]))@a[on]
    inv = np.mean(B(np.linspace(-pi,pi,1024,endpoint=False))**-2)
    x,dq = roots_legendre(80)
    y = r.lo+r.depth*(low+(high-low)*(x+1)/2)
    dy = r.depth*(high-low)*dq/2
    root = np.array([brentq(lambda t:B(t)-h,0,pi,xtol=1.e-15) for h in y])
    # integrate half of the symmetric interval t = a*(1-x^2), x=0..1
    x,w = roots_legendre(112)
    x = (x+1)/2
    t = np.outer(root,1-x*x)
    b = B(t)
    time = 2*np.outer(root,w*x)/(b*np.sqrt(1-b/y[:,None]))
    T = time.sum(axis=1)
    inner = time*(1/b-.5/y[:,None])
    scale = np.sqrt(dy/(8*pi*inv*r.w**2*T*y**2))
    # only the cos part survives the even integral
    W = np.empty((len(y),len(m)))
    for j in range(0,len(m),128):
        sl = slice(j,j+128)
        W[:,sl] = np.einsum("ij,ijk->ik",inner,np.cos(t[:,:,None]*r.nu[sl]))
    W *= (a*abs(k))[None,:]*scale[:,None]
    blocks = [(ids,W[:,ids]) for i in np.unique(abs(k)) if i for ids in [np.where(abs(k)==i)[0]]]
    if blocks_only:
        return blocks
    def residual(f):
        return np.vstack([w@f[i] for i,w in blocks])
    return residual

def energy(r,V):
    m,n = r.m,-r.n//r.P
    def grid(c):
        return spectrum(m,n,c,(192,144)).ravel()
    b = grid(r.A)
    z = 1/(b*b*np.linalg.norm(1/b))
    return np.stack([z*grid(1j*r.k*r.A*v) for v in V.T],axis=1)

def matrices(rs,V,d):
    F = np.column_stack((np.ones(len(V)),V))
    H = {"Q1":F.T@(d[:,None]*F),"E":0,"R":0,"wide":0}
    response_fns = [response(r) for r in rs]
    for r,fn in zip(rs,response_fns):
        for name,a in [('R',fn(F)),('wide',response(r,.05,.95)(F)),('E',energy(r,F))]:
            H[name] += a.T@a
    H = {k:v/v[0,0] for k,v in H.items()}
    H["joint"] = (H["R"]+H["E"])/2
    return H,response_fns

def solve(M,H,rho):
    def trial(z):
        return np.linalg.solve(H[1:,1:]+z*M,-H[1:,0])
    def con(z):
        v = trial(z)
        return v@M@v-rho*rho
    assert con(0)>0 and con(100)<0
    return trial(brentq(con,0,100,xtol=2.e-15))

keys = ["T_design","H_design","H_wide","H_excl","T_wide","T_excl"]
def aggr(d):
    a,b = np.mean(d[:3]**2,axis=0),np.mean(d[3:]**2,axis=0)
    return np.sqrt(np.array([a[1],b[1],sum(b),b[0]+b[2],sum(a),a[0]+a[2]]))

def check(name):
    rs = list(surfaces(name))
    V,d,Z,Y = random_vectors(name,rs)
    H,fn = matrices(rs[:3],V,d)
    M = V.T@(d[:,None]*V)
    t3 = load("t3_"+name)
    e2 = load("explore_e2_"+name)
    t2,e1 = [load(f+"_"+name)["pools"] for f in ("t2","explore_e1")]
    ref = load("recheck_"+name+"_refined")
    xs = [np.zeros(len(V))]
    records = [t3["start"]]+t3["steps"]+e2["steps"]
    print(name,"M condition",np.linalg.cond(M))
    for tag,rec in zip(["Q1","E","R","joint"]*2+["wide"]*2,records[1:]):
        rho = rec["rho"]
        y = solve(M,H[tag],rho)
        xs.append(V@y)
        assert abs(np.sqrt(xs[-1]**2@d)-rho)<1e-12
        if "y" in rec:
            err = np.linalg.norm(V@(y-rec["y"])*np.sqrt(d))
            assert err<2.e-6
            print("TR",tag,rho,"weighted step diff %.2g"%err,"lane budget",rec["budget"])
    f = 1+np.vstack((xs,Z,Y))
    for ps in [t2,e1]:
        for p in ps:
            records.extend(p["cands"])
    assert len(f)==len(records)==107
    print("T2 budget deviation",np.max(abs(np.sqrt(Z**2@d)-.5)),
          "E1 budget range",np.sqrt(Y**2@d).min(),np.sqrt(Y**2@d).max())
    quad = np.sqrt(np.mean([np.sum(fun(f.T)**2,axis=0) for fun in fn],axis=0))
    old = np.array([[rec["metrics"][m] for rec in records] for m in ["R","Q1","E"]])
    q,e,_ = np.sqrt(np.mean(np.array([[qs(r,r.A*v) for v in f] for r in rs[:3]])**2,axis=0)).T
    new = np.array([quad,q,e])
    print("max rel metric diff R,Q1,E",np.max(abs(new/old-1),axis=1))
    assert np.max(abs(new/old-1))<1e-6
    print("rejected guard training tuples per start+T3,E2,T2,E1",
          [sum(not g for rec in recs for g in rec['metrics']['guards']) for recs in
           (records[:9],records[9:11],records[11:59],records[59:])])
    print("initial direct design checks and Dlin/Db")
    base = [row for row in load("survey") if row["config"]==name]
    d2 = np.zeros((len(f),7,3))
    for i,r in enumerate(rs):
        guard = quickguard(r)
        extra = 0
        for h,v in enumerate(f):
            a = r.A*v
            if not guard(a):
                extra += 1
                assert status(r,a,.05,.95,256).startswith('simple'),(r.s,h)
            d2[h,i],prob = drift(r,a)
            if h==0:
                lin = np.linalg.norm((fn[i] if i<3 else response(r))(v[:,None]))
                print(" s",r.s,"D",d2[h,i,1],"prob",prob[1],"ratio",lin/d2[h,i,1],
                      "lin rel diff",lin/np.sqrt(base[i]["score"]["D2lin"])-1)
        print("  wide continuum guards",len(f)-extra,"simple by 1d,",extra,"by 2d")
    oldraw = np.sqrt([[[p["D2"] for p in surf["pieces"]] for surf in rec["raw"]] for rec in records])
    dec = np.array([aggr(ds) for ds in d2])
    lane = np.array([[rec["direct"][k] for k in keys] for rec in records])
    assert np.max(np.abs(np.array([aggr(ds) for ds in oldraw])/lane-1))<1e-12
    print("max rel drift diff vs base piecewise",np.max(abs(d2/oldraw-1),axis=(0,1)),
          "aggregates",keys,np.max(abs(dec/lane-1),axis=0))
    assert np.max(abs(dec/lane-1))<.002
    rref = [ref["t3"]["start"]]+[ref["t3"][str(s["rho"])+":"+s["objective"]] for s in records[1:9]]
    refvals = np.array([[rr["direct"][k] for k in keys] for rr in rref])
    for i in (1,5):
        pick = next(k for k in range(i,i+4) if records[k]["objective"]=="R")
        baseline = i+np.argmin(dec[i:i+2,1])
        tol = 2*max(abs(refvals[[pick,baseline],1]/lane[[pick,baseline],1]-1))
        assert abs(dec[pick,1]/dec[baseline,1]-1)>tol
        assert (dec[pick,1]<dec[baseline,1])==(name=="LS54")
        assert dec[pick,2]<1.1*min(dec[i:i+2,2])
    for ii,rr in ref["t2"].items():
        assert set(rr["direct"])==set(rref[0]["direct"])
    print("T3 max rel drift diff vs refined",np.max(abs(dec[:9]/refvals-1),axis=0))
    print("T3 lane base to refined",np.max(abs(refvals/lane[:9]-1),axis=0))
    print("T2 pool0 max rel drift diff vs refined",np.max([abs(dec[11+int(h)]/np.array(
        [rr["direct"][k] for k in keys])-1) for h,rr in ref["t2"].items()],axis=0))
    np.set_printoptions(precision=7,suppress=True)
    print("T3 and E2 step ratios",keys)
    for i,rec in enumerate(records[1:11],1):
        print(rec["rho"],rec["objective"],dec[i]/dec[0],"H design by radius",d2[i,3:,1]/d2[0,3:,1])
    print("T2/E1 comparison (regrets in percent, R Q E random, E1 skips Q)")
    allregs = []
    for a,tag,idx in [(11,"T2",[0,1,2]),(59,"E1",[0,2])]:
        regs,sp,spread = [],[],[]
        for p in range(4):
            sel = slice(a+12*p,a+12*(p+1))
            pred = new[idx,sel]
            picks = np.argmin(pred,axis=1)
            assert (picks==np.argmin(old[idx,sel],axis=1)).all()
            obs = dec[sel,:4]
            reg = 100*(obs/obs.min(axis=0)-1)
            regs.append(np.vstack([reg[picks],reg.mean(axis=0)]))
            spread.append(np.max(reg,axis=0))
            sp.append([[spearmanr(x,y)[0] for x in pred] for y in obs.T])
            print(tag,p,"pick",picks,"H design regret",regs[-1][:,1],"H ranks",np.array(sp[-1][1]))
            if tag=="T2":
                assert (np.argmin(obs,axis=0)==np.argmin(lane[sel,:4],axis=0)).all()
                for i in range(4):
                    # Preserve ties of identical picks. Verify the protocol
                    # margin for each distinct comparison against the better pick.
                    j,k = picks[0],picks[1:][obs[picks[1:],i].argmin()]
                    if j!=k:
                        tol = 2*max(abs(obs[[j,k],i]/lane[sel,i][[j,k]]-1))
                        assert abs(obs[j,i]/obs[k,i]-1)>tol
        print(tag,"medians" if tag=="T2" else "means", (np.median if tag=="T2" else np.mean)(regs,axis=0).T)
        print(tag,"median Spearman",np.median(sp,axis=0),"med spread",np.median(spread,axis=0))
        if tag=="T2":
            allregs = regs
    np.set_printoptions(suppress=False)
    return allregs

if __name__=="__main__":
    regs = np.array(check("QHb5")+check("LS54"))
    delta = regs[:,0]-np.min(regs[:,1:3],axis=1)
    print("combined median T2",np.median(regs,axis=0).T,"max",np.max(regs,axis=0).T)
    print("wins ties losses",np.sum(delta<0,axis=0),np.sum(delta==0,axis=0),np.sum(delta>0,axis=0))
    print("DONE")
