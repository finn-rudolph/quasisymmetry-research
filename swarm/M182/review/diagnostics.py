"""Additional referee checks. All transfer statistics below are post hoc."""
from time import perf_counter
from statistics import median
from scipy.io import netcdf_file
from scipy.stats import spearmanr
from fields import np, load, pub, names, surfaces, random_vectors
from decisions import response
from topology import status
import metrics  # solely for timing the submitted implementation

def info():
    for name in ["LSP53","QAasym"]:
        with netcdf_file(next(pub.glob(names[name]+"*.nc")),mmap=False) as f:
            v = f.variables
            assert v['ixm_b'].data[1]==0 and v['ixn_b'].data[1]==3
            print(name,"edge flux",v['phi_b'].data[-1],"first s",
                  (v['jlist'].data[0]-1.5)/(int(v['ns_b'].data)-1),
                  "Rcos Zsin Zcos at (0,3)",[float(v[k].data[0,1]) for k in ('rmnc_b','zmns_b','zmnc_b')])
    with netcdf_file(next(pub.glob(names["LS54"]+"*.nc")),mmap=False) as f:
        v=f.variables
        print("LS54 nominal A (R00=1,B0=2)",np.sqrt(2*np.pi/abs(v["phi"].data[-1])),
              "innermost B00 in VMEC",v["bmnc"].data[1,0],"VMEC aspect",float(v["aspect"].data))
    for name in ["QHb5","LS54","HSX"]:
        d = [x for x in load("survey") if x["config"]==name]
        print(name,"base median seconds per three pieces",median(x["base"]["seconds"] for x in d),
              "survey median R evaluation ms",1e3*median(x["score"]["seconds_eval"] for x in d if x["score"]["ok"]))
        t = load("t3_"+name)
        print("T3 rejected per field",[3-sum(x["metrics"]["guards"]) for x in [t["start"]]+t["steps"]])
        r = list(surfaces(name))[1]
        rows = [[int(m),int(n),float(a.real),float(-a.imag)] for m,n,a in zip(r.m,r.n,r.A)]
        def timing(f,reps,scale=1):
            tic=perf_counter()
            for _ in range(reps):
                f()
            return (perf_counter()-tic)*scale/reps
        build = lambda:metrics.Score(rows,r.N+r.w,r.N)
        sc = build()
        print("center timing build sec",timing(build,3),
              "value ms",timing(sc.value,300,1000),"Q1+E ms",timing(lambda:metrics.qs_norms(rows,r.N,r.P),100,1000))

def audits():
    r = list(surfaces("HSX"))[1]
    print("HSX .5 off x1.001",status(r,r.A*np.where(r.k!=0,1.001,1.0)))
    for name in ["NCSX","LSP53","QAasym"]:
        # Explore if removing only m=0 ripple resolves the issue on this set
        for r in surfaces(name):
            ripple = (r.m==0)&(r.k!=0)
            a = r.A*(~ripple)
            print(name,r.s,"max m0 ripple",(abs(r.A[ripple])).max(),"removed",status(r,a))
    for name in ["QHb5","LS54"]:
        rs = list(surfaces(name))
        V,d,Z,Y = random_vectors(name,rs)
        def flips(x):
            return float(np.sum(d[x < -1]))
        print(name,"negative multipliers (share of training power) T2 max",max(map(flips,Z)),
              "T3", [round(flips(V@step["y"]),7) for step in load("t3_"+name)["steps"]])
        # Correlation for squared response of sign flips. Only i<j in a common |k| block.
        def vec(r):
            return np.concatenate([(W.T@W)[np.triu_indices(len(ids),k=1)]
                                   for ids,W in response(r,blocks_only=True)])
        a = np.stack([vec(r) for r in rs])
        u = a[:3].mean(axis=0)
        def pearson(v):
            return u@v/np.linalg.norm(u)/np.linalg.norm(v)
        print("population Pearson R^2",name, "all H",pearson(a[3:].mean(axis=0)),
              "no outer",pearson(a[3:6].mean(axis=0)),"by s",np.round([pearson(v) for v in a[3:]],6))
        p = load("explore_e1_"+name)["pools"]
        for mask in [[3,4,5,6],[3,4,5],[4,5],[3],[4],[5],[6]]:
            coeff = []
            for pool in p:
                obs = [sum(rec["raw"][k]["pieces"][1]["D2"] for k in mask) for rec in pool["cands"]]
                pred = [rec["metrics"]["R"] for rec in pool["cands"]]
                coeff.append(spearmanr(pred,obs)[0])
            print("E1 sample median Spearman vs direct",mask,round(np.median(coeff),5))
        t3 = load("t3_"+name)
        e2 = load("explore_e2_"+name)["steps"]
        print("E2 submitted budgets",[x["budget"] for x in e2])
        for i,rec in enumerate(e2):
            others = t3["steps"][4*i:4*i+2]
            print("E2",rec["rho"],"H_excl excess vs best",
                  rec["direct"]["H_excl"]/min(x["direct"]["H_excl"] for x in others)-1)
        for sol in ["t2_","explore_e1_"]:
            ps = load(sol+name)["pools"]
            for role in ["T","H"]:
                excess = []
                for p in ps:
                    ix = np.argmin([x["metrics"]["R"] for x in p["cands"]])
                    y = [x["direct"][role+"_design"] for x in p["cands"]]
                    excess.append(y[ix]/min(y)-1)
                print(name,sol,role,"R regrets",np.round(excess,7))

if __name__=="__main__":
    info()
    audits()
