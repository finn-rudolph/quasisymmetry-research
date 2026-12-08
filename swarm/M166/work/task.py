"""M166 census task: one constant vector kappa from a stratum (planted point or explicit family), the local test at
the planted point (rank of J; Lyapunov-Schmidt orders for rank 5; the two quadrics for rank 4) and the 15 coordinate
pair cuts of Z(kappa) mod p.  Writes the transcript to $TASK_OUT (or stdout); exit 3 if a cut did not finish.
Usage: python swarm/M166/work/task.py STRATUM SEED P
Strata: polar_a polar_b2 fixrank4 killrank4 fixq0 (planted, see the scripts of the same names),
        ff (free fall: h's 0, omF 4, lFF -4, mFFF 8, omG a, lFG -2a, mFFG 6a, lGG b, mFGG -4b, mGGG g; a, b, g random),
        gk (g = k = 0: omF = 4, lFG = -2 omG, the rest random), gksym (g = k = 0 and symmetric), rand (all random)."""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import m166lib as L  # noqa: E402

stratum, seed, p = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lines = []


def log(s):
    lines.append(s)
    print(s, flush=True)


SCRIPTS = {"polar_a": ["polar.py", "a"], "polar_b2": ["polar.py", "b2"], "fixrank4": ["fixrank4.py"],
           "killrank4": ["fixrank4.py"], "fixq0": ["fixq0.py"]}
P = None
if stratum in SCRIPTS:
    env = dict(os.environ)
    if stratum == "killrank4":
        env["KILLING"] = "1"
    cmd = [sys.executable, os.path.join(HERE, SCRIPTS[stratum][0])] + SCRIPTS[stratum][1:] + [str(seed), str(p), "0"]
    pr = subprocess.run(cmd, capture_output=True, text=True, env=env)
    for s in pr.stdout.splitlines():
        log("  | " + s)
    if pr.returncode != 0:
        log("planting failed: rc %d; %s" % (pr.returncode, pr.stderr[-2000:]))
        sys.exit(3)
    kap = P = None
    for s in pr.stdout.splitlines():
        if s.startswith("KAPPA ") and kap is None:
            kap = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in s.split()[1:]}
        elif s.startswith("P ") and P is None:
            P = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in s.split()[1:]}
    if kap is None:
        log("no point planted"); sys.exit(3)
else:
    rnd = random.Random(seed * 1013 + 7)
    r = lambda: rnd.randrange(1, p)
    kap = {k: r() for k in L.CONST}
    if stratum == "ff":
        a, b, g = r(), r(), r()
        kap = {k: 0 for k in L.CONST}
        kap.update(dl=r(), omF=4, lFF=p - 4, mFFF=8, omG=a, lFG=(-2 * a) % p, mFFG=6 * a % p, lGG=b,
                   mFGG=(-4 * b) % p, mGGG=g)
    elif stratum == "gk":
        kap["omF"] = 4; kap["lFG"] = (-2 * kap["omG"]) % p
    elif stratum == "gksym":
        kap["omF"] = 4
        for k in ("omG", "lFG", "mFFG", "mGGG"):
            kap[k] = 0
    elif stratum != "rand":
        raise SystemExit("unknown stratum " + stratum)
log("STRATUM %s seed %d p %d" % (stratum, seed, p))
log("KAPPA " + " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
if P is not None:
    log("P " + " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
    out = L.local_test(kap, P, p)
    log("LOCAL rank J = %d" % out["rank"])
    if out["rank"] == 5:
        o, seq = L.ls_test(kap, P, p, kmax=6, seed=seed)
        log("LOCAL Lyapunov-Schmidt: first nonzero order %s (l.e_j, j = 2.. : %s) -> %s" % (
            o, seq, "dim_P Z = 1" if isinstance(o, int) else "INCONCLUSIVE to order 6"))
    elif out["rank"] == 4:
        c2 = L.corank2_test(kap, P, p)
        log("LOCAL two quadrics on the 3-dim kernel: common factor %s -> %s" % (
            c2["common_factor"], "dim_P Z = 1" if c2["dim1"] else "INCONCLUSIVE"))
res = L.all_pairs(kap, p, seed=seed, tag="task_%s_%d_%d" % (stratum, seed, p), log=log)
bad = [k for k, v in res.items() if v != "UNIT"]
log("SUMMARY %s seed %d p %d: %s" % (stratum, seed, p, "all 15 cuts UNIT" if not bad else
                                     "not unit/unfinished: %s" % ["%s%s:%s" % (k[0], k[1], res[k]) for k in bad]))
txt = "\n".join(lines) + "\n"
if os.environ.get("TASK_OUT"):
    with open(os.environ["TASK_OUT"], "w") as fh:
        fh.write(txt)
if any(v == "UNFINISHED" for v in res.values()):
    sys.exit(3)
